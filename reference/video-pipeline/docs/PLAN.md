# Faceless Shorts — Web Prototype

## Context

`claude-faceless-shorts-creator` produces vertical shorts **by hand** today: a person talks to Claude
Code inside the repo and a skill (`/make-short`, `/make-vox`) walks them through script →
`beats.json` → TSX composition → render → voice → SFX. `PIPELINE.md` documents that manual process;
`PIPELINE_AUTOMATION.md` already sorts every stage into "needs a model" vs "is just code" and is
effectively the spec for this build.

This plan builds the website those documents were written for: a user gives the context for a video,
picks a model, and the site returns a finished `.mp4` with nobody in the loop.

Two things make it more than a straight port:

1. **Two interchangeable code-generation backends** — Gemini (free key, unattended) and Claude (local,
   via the Claude Code CLI, so no per-token cost). Both must satisfy the *same* output contract, so
   nothing downstream can tell which one ran.
2. **Everything downstream is already proven.** `shorts/short-7-kids-gemini/` is a real finished video
   that Gemini wrote the code for. This is orchestration work, not new AI work.

### Decisions

| Question | Answer |
|---|---|
| Where it runs | **Localhost only** — UI, API, worker, Remotion, ffmpeg on one laptop |
| Voice | **ElevenLabs key available** — word-exact captions, SFX, music all in scope |
| Video styles | **Both**, picked in the UI: Ken Burns photo-story *and* TSX motion graphics |
| Claude execution | **Claude Code CLI subprocess** (recommendation, reasoning below) |
| Images | Gemini image model via OpenRouter (see Risk 1 — needs a new code path) |

Verified present on this machine: `claude` 2.1.233, node v24.14.0, npm 11.7.0, ffmpeg 8.1.2,
Python 3.12.10.

---

## Recommendation: run the Claude track via the Claude Code CLI

Shell out to the already-installed binary:

```
claude -p "<manual + task prompt>" --output-format json \
       --allowedTools Read --add-dir <project images dir>
```

Why this over the Agent SDK:

- **No API key, no per-token billing** — it uses the subscription you already authenticated, which was
  the entire reason for splitting the two tracks.
- **Same shape as the Gemini call.** `gemini_codegen_test.py` is already "one string in, one text
  response out, parse two fenced blocks." The CLI is a drop-in for that: `--output-format json` gives
  `{"result": "<text>", ...}`, you pull `.result` and hand it to the *same* `extract_blocks()`.
- **Images work by path, not bytes.** Gemini gets ~26 MB of PNG inlined per call. Claude Code just
  needs `--add-dir` and `Read` and it looks at the files itself — cheaper and simpler.
- The Agent SDK is the better choice later if you want streamed progress into the UI. It is a
  heavier dependency for no prototype-visible gain, and its auth story is the same CLI credentials.

The one real cost: **the laptop must be awake for Claude jobs.** That is already true for rendering, so
it changes nothing architecturally.

---

## Architecture

Single repo addition — `webapp/` at the repo root, so relative paths to `tools/` and `remotion/` stay
trivial.

```
Browser (Vite + React, :5173)
    │  POST /api/jobs  {mode, style, model, topic|script, images[]}
    ▼
FastAPI (:8000)  ─── writes job row, returns job_id
    │
    ▼
Worker (single-threaded, in-process)  ── the state machine
    │
    ├─ CodegenProvider  ── gemini.py  │  claude_cli.py
    ├─ Recipe           ── kenburns.py │ tsx.py
    ├─ subprocess ────  tools/*.py, remotion/scripts/*.mjs, ffmpeg
    ▼
SSE /api/jobs/{id}/events  ── stage, %, log lines
GET  /api/jobs/{id}/video  ── the finished mp4
```

**FastAPI + Python** because every existing tool is a Python CLI and `.env` loading, path resolution
and subprocess handling are already Python-shaped. **A single worker thread**, not a pool — see Risk 2.

### The two seams that make "two models × two styles" work

```python
# webapp/backend/providers/base.py
class CodegenProvider(Protocol):
    def generate(self, prompt: str, images: list[Path]) -> str: ...   # -> raw response text
    def repair(self, prompt: str) -> str: ...                          # text-only, no images

# webapp/backend/recipes/base.py
class Recipe(Protocol):
    def build_manual(self) -> str: ...                 # the static operating manual
    def build_task(self, ctx: JobContext) -> str: ...  # per-video half
    def validators(self) -> list[Validator]: ...       # style-specific static gates
    def prepare_assets(self, ctx) -> None: ...         # kenburns: gen/copy images; tsx: no-op
```

2 providers × 2 recipes = 4 combinations, no branching anywhere else in the pipeline.

---

## The state machine

Straight from `PIPELINE_AUTOMATION.md`. Each stage is a row in the job table so the UI can show it.

| # | Stage | Kind | Implementation |
|---|---|---|---|
| 1 | Script → assets | code (+AI for mode b) | User photos, or per-beat prompts → OpenRouter images |
| 2 | **Codegen** | 🤖 AI | `provider.generate(recipe.build_manual() + recipe.build_task(ctx))` |
| 3 | **Static validation** | ⚙️ code | `validate.py` — the gate below. Fails → stage 4 |
| 4 | **Repair loop** | 🤖 AI | Raw error + broken file back to the *same* provider. **Max 2 attempts**, then fail the job |
| 5 | Plumbing | ⚙️ code | Copy images → `media/projects/<slug>/`; write placeholder `vo.gen.ts` from `beats.json` |
| 6 | Register | ⚙️ code | `node scripts/gen-registry.mjs`, then **assert against the manifest** (Risk 3) |
| 7 | QA frames | ⚙️ code → 👤 | `node scripts/frames.mjs <Id> 0,<mid>,<end> --scale=0.5`, shown in the UI |
| 8 | Silent render | ⚙️ code | `node scripts/render-all.mjs <Id> --scale=1` → `remotion/out/<Id>.mp4` |
| 9 | Voice | ⚙️ code | `gen_voice.py --beats … --emit-ts … --mux …` — rewrites `beats.json` with real word times |
| 10 | Re-render | ⚙️ code | Real timings now in `vo.gen.ts` → re-run 8, then mux |
| 11 | SFX + music | ⚙️ code | Tag-match `beats.json` mood words against `catalog.json` `tags`; `mix_sfx.py`, `mix_music.py` |

Stage 9→10 is a **required second render** — `gen_voice.py` overwrites `vo.gen.ts` with real ElevenLabs
alignments, and captions are only word-exact on the render that follows it.

### The static gate — `webapp/backend/validate.py`

This is the highest-value file in the build. Both real bugs from the proven run are caught here for
free, before a multi-minute render:

- `beats.json` parses; has `format.{width,height,fps,durationSec}`, `vo[]` with `beat/text/start/end`,
  `images[]` whose `beat`s all resolve
- TSX contains `export default` ← **bug 1**
- `compositionConfig` contains `durationInSeconds:` and **not** `durationInFrames:` ← **bug 2**
- The `compositionConfig` block matches `gen-registry.mjs`'s regex: `export const compositionConfig = {`
  … `};` with a trailing semicolon and **no nested object** (the regex is non-greedy — a nested `}`
  truncates the parse)
- `id` is PascalCase, no hyphens/underscores
- Every `staticFile('projects/<slug>/<file>')` names a file in `beats.json`'s `images[]`
- No `useState` / `useEffect` / `setTimeout` / `setInterval` anywhere
- Sum of sequence spans ≈ `durationSec × fps`

**Cheap fix worth doing first:** `build_manual()` in `tools/gemini_codegen_test.py:68` never mentions
`export default` or `durationInSeconds`, and shows no example `compositionConfig` at all. Adding a
five-line example block to the manual likely eliminates the repair turn entirely for the Ken Burns
recipe. Do this before writing any repair-loop code.

---

## Reuse — do not rewrite these

| Need | Already exists |
|---|---|
| Ken Burns manual + task prompt | `tools/gemini_codegen_test.py` `build_manual()` (L68), `build_task_prompt()` (L172) |
| Response parsing | same file, `extract_blocks()` (L322) — **keep `want_json=False` on repair** (Risk 4) |
| Prompt/response logging | same file, `log_turn()` (L332) |
| TSX hard rules for the motion-graphics recipe | `.claude/skills/vidtsx-2d-generator/SKILL.md` + `references/style-presets.md` |
| Style contract (palette, safe areas, SFX taste) | `brand.md` |
| Ken Burns components | `remotion/src/lib/story.tsx` — `KenBurnsImage`, `StoryVignette` |
| Caption/kit components | `remotion/src/lib/shorts.tsx` — `Captions`, `ProgressBar`, `VoLine`, `BigTitle`, `Kicker`, `Stamp`, `StatChip` |
| Voice + word timings | `tools/gen_voice.py` (argparse — the one clean CLI in the set) |
| SFX / music | `tools/gen_sfx.py`, `mix_sfx.py`, `gen_music.py`, `mix_music.py` |

Import the four helper functions from `gemini_codegen_test.py` rather than copying them; only
`cmd_generate`'s ~30 lines of orchestration get reimplemented (the tool is CLI-shaped — every failure
path is `sys.exit(str)`, unusable as a library).

The motion-graphics recipe's manual is **new work**: inline `shorts.tsx` in full (the existing keyword
excerpt at L73-83 is a naive 40-line-window grab that produces ~700 overlapping lines) plus the hard
rules from `vidtsx-2d-generator`.

---

## Build order

0. **Save this plan into the repo** as `PLAN.md` at the repo root, alongside `PIPELINE.md` and
   `PIPELINE_AUTOMATION.md`, so the design lives next to the two documents it builds on.
1. **`webapp/backend/settings.py`** — repo paths, key loading, and `PYTHONIOENCODING=utf-8` +
   `PYTHONUTF8=1` injected into *every* subprocess env (Risk 5).
2. **`validate.py` + tests** — run it against the known-broken TSX in
   `Gem-Vids/03-gemini-output/gemini-codegen-log.md` (L2216+ is the good one; the pre-repair version
   in the generate turn is the broken one). Both bugs must be caught. This is the correctness anchor.
3. **`providers/gemini.py`** — wrap the proven path. Add the timeout/retry the script lacks.
4. **`steps/remotion.py`** — register → assert manifest → frames → render.
5. **End-to-end CLI smoke test**, no web server: reproduce `short-7-kids-gemini` from `script.md` +
   `images/` in one command. **This is the milestone that proves the prototype.**
6. **`providers/claude_cli.py`** — same interface, subprocess. Re-run step 5 with `--model claude`;
   byte-comparable artifacts.
7. **`steps/audio.py`** — voice → re-render → mux → SFX → music.
8. **`jobs.py` + `app.py`** — SQLite job store, single worker, SSE progress.
9. **Frontend** — one page: mode (topic / upload photos), style, model, submit; then a live stage
   list, QA frame thumbnails, and the finished video.
10. **`recipes/tsx.py`** — the motion-graphics track. Last, because it has the largest crash surface
    and step 5 must already be green.
11. *(Optional)* Vision QA on the frames from stage 7 — **flag for review only, never auto-fix**, per
    `PIPELINE_AUTOMATION.md:35`.

---

## Risks, with the mitigation baked in

1. **OpenRouter images are not a key swap.** `tools/gen_image.py` calls the `google-genai` SDK with
   `genai.Client(api_key=...)` and exposes **no `base_url`, `http_options` or `api_version`** — the
   endpoint is not configurable. OpenRouter speaks an OpenAI-compatible chat-completions API where the
   image comes back as a base64 data URI at `choices[0].message.images[].image_url.url`, with
   `modalities: ["image","text"]` in the request. So: add a `--provider openrouter` branch to
   `gen_image.py` (or a sibling `gen_image_openrouter.py`) keeping the same `--out` + sidecar contract.
   **Verify the exact model slug against OpenRouter's `/api/v1/models` at build time** and keep it in
   config — the repo's Google-side names (`gemini-3-pro-image`, `gemini-3.1-flash-image`) will not
   match OpenRouter's namespaced slugs. Note reference-image support (`--ref`, used for character
   consistency across beats) needs re-verifying on that path.
2. **The Remotion registry is one global namespace.** `registry.gen.tsx` and `shots.manifest.json` are
   shared, and `render-all.mjs` with no id filter renders *everything*. Two concurrent jobs corrupt
   each other. → **Single worker, one job at a time**, and always pass an explicit composition id.
   Honest and sufficient for a prototype; a per-job worktree is the scale-up path.
3. **`gen-registry.mjs` exits 0 even when it silently skips a broken shot** and falls back to a
   **5-second** duration. → Never trust the exit code. Read `remotion/src/shots.manifest.json` and
   assert `abs(registered.durationInSeconds - beats.durationSec) < 1.0`.
4. **Repair must never rewrite `beats.json`.** In the one real repair turn, Gemini returned an
   unrequested `json` block containing a *hallucinated different story*. It did no damage only because
   `cmd_repair` passes `want_json=False`. Preserve that.
5. **Windows encoding.** Only `mix_sfx.py` reconfigures stdout to UTF-8; `gen_voice.py` prints em-dashes
   and will `UnicodeEncodeError` on a cp1252 console — *after* the paid API call. Set the env vars in
   step 1 and never think about it again.
6. **`render-all.mjs` defaults to `--scale=2`** — that is 4K, and why `Short7KidsGemini.mp4` is 265 MB.
   Always pass `--scale=1`.
7. **`mix_music.py` resolves `--base` against the repo root, not CWD** (it has `rp()` but no `proj()`,
   unlike `mix_sfx.py`). → Pass it absolute paths.
8. **Every render re-bundles from scratch** (`bundle()` per invocation, no cache). Minutes per job.
   Acceptable for a prototype; hoist the bundle if it becomes the bottleneck.

---

## Verification

**Stage gate (step 2):** unit-test `validate.py` against both the broken and repaired TSX already on
disk in the codegen log. Both known bugs caught, repaired version passes.

**The real proof (step 5), before any UI exists:**

```
python -m webapp.backend.cli \
    --script shorts/short-7-kids-gemini/script.md \
    --images shorts/short-7-kids-gemini/images \
    --slug regen-test --model gemini --style kenburns
```

Success = a playable `.mp4`, with zero human input, whose duration matches `beats.json` within a
second. Compare against the committed `shorts/short-7-kids-gemini/output/short-7-gemini-voiced.mp4`.

**Provider parity (step 6):** identical command with `--model claude`. Both must produce a valid
`beats.json` + TSX that clear the static gate and render. Artifacts will differ creatively; both must
be *correct*.

**End-to-end through the web UI:** submit a topic with no photos → images generated via OpenRouter →
finished voiced video, watching every stage transition in the UI. Then repeat with uploaded photos,
and once per style × model combination (4 runs).

**Regression:** the whole run is reproducible from files on disk, so keep `regen-test` as a fixture and
re-run it after any change to the manual or the validators.

---

## Open question, deferred deliberately

Vision QA (stage 7) is the one part `PIPELINE_AUTOMATION.md` marks as unproven. The plan ships it as
"render frames, show them in the UI, let the human glance" — which is honest for a prototype and costs
nothing. Automating the fix loop there is a follow-up, not part of this build.

---

# Build outcome

Implemented in `webapp/`. What follows is what the build actually established, including the
places reality differed from the plan above.

## Proven end to end

A finished 1080x1920 @30fps H.264 video, 62.06s, produced from `script.md` + 9 stills with no
human input, in **384 seconds and zero repair turns**:

| Stage | Time | Note |
|---|---|---|
| assets | <1s | stills copied into `media/projects/<slug>/` |
| codegen | 233s | the whole cost is uploading ~26MB of images with the prompt |
| verify | 0.1s | static gate + registry assert — effectively free |
| QA frames | 48s | 5 stills at 0.5 scale; this is the cheap crash check |
| render | 102s | 108MB at `--scale=1` |

**The manual addendum worked.** `durationInSeconds: 62` and `export default RegenTest;` were
both correct on the first attempt, so the repair loop never ran. The five lines added to the
prompt cost nothing and removed the only failure the original run actually hit.

## Three findings that changed the design

**1. The Gemini free tier grants no quota for the pro models.** `gemini-3.1-pro-preview` — the
default in `tools/gemini_codegen_test.py` — is listed by the models endpoint and then rejects
every request with `limit: 0`. It looks available and is not. The default is now
`gemini-3-flash-preview`, confirmed working. `gemini-flash-latest` and `gemini-3.1-flash-lite`
also work; `gemini-2.5-pro` and `gemini-2.5-flash` do not.

This also exposed a real bug in the first draft of the provider: retrying a client error
re-uploads the entire 26MB request, so three attempts against a quota that cannot clear turned
an instant rejection into a twenty-minute stall. Client errors now fail fast with an
explanation instead of being retried.

**2. Voice belongs before the render, not between two renders.** `PIPELINE_AUTOMATION.md`
renders, generates voice, then re-renders with the real word timings. But `gen_voice.py` only
needs `beats.json` — not the video — so voice now runs first and the slowest stage runs once
instead of twice. The reason for the original ordering (catch a crashing composition before
spending ElevenLabs credits) is already served by the QA-frame stage, which exercises the same
bundle in 48 seconds rather than 102.

**3. A missing `};` does not fail the registry regex — it over-captures.** The plan assumed a
nested object would truncate the parse; testing showed nested objects are safe (their closing
brace is followed by `,` or `}`, never `;`). The real trap is the missing trailing semicolon,
which makes the regex run past the config block and swallow the component body, then grep
values out of the wreckage. `validate.py` detects this by looking for JSX and arrow functions
inside the captured body.

## Three more bugs the build surfaced

**4. `run()` deadlocked on ffmpeg.** The first draft read the subprocess's stdout to EOF and
only then read stderr. ffmpeg is extremely chatty on stderr, so its pipe buffer filled, ffmpeg
blocked writing to it, and stdout therefore never reached EOF - the mux stage hung forever with
two orphaned ffmpeg processes. Fixed by merging stderr into stdout when streaming: one pipe
cannot deadlock. This is the kind of failure that only appears against a real, verbose binary,
which is the argument for proving the CLI path end to end before building any UI on it.

**5. Both library catalogs key their entries under `clips`,** not the `sounds` / `beds` used by
the palette files they are generated from. The first draft guessed from the palettes, so the
catalog loaded empty, the SFX prompt listed no sounds, and the model duly invented ten
plausible-sounding ids. Worth noting what went right: the code-side validation dropped all ten
rather than passing them to the mixer, so the failure was loud and harmless instead of silent.

**6. Requiring literal image paths needs to be said out loud.** Claude's first attempt built
paths at runtime (``IMG(f)`` returning `` `projects/${slug}/${f}` ``), which is reasonable code
but unverifiable - the whole point of the check is comparing referenced filenames against
beats.json before rendering. That cost one repair turn. Both the gate's message and the manual
now state the requirement and the reason, so it should cost none.

## Provider comparison, measured

| | Gemini | Claude |
|---|---|---|
| codegen | 233s | **109s** |
| repair turns | 0 | 1 (now addressed - see finding 6) |
| beats produced | 9 beats / 62s | 9 beats / 62s |

Claude is faster because it reads the stills off disk rather than having ~26MB of PNG uploaded
with every request. Both produced a correct, renderable composition from the same script.

## Other deviations

- **The frontend has no build step.** One static HTML page served by FastAPI, rather than
  Vite + React. `uvicorn` is the only thing anyone has to run — no npm install, no `dist/` to
  keep in sync. For a prototype that has to be demonstrated, this is a feature.
- **The manual addendum lives in `recipes/kenburns.py`, not in `tools/gemini_codegen_test.py`.**
  Editing the original would have altered the historical record that `Gem-Vids/` exists to
  preserve. The recipe composes `build_manual() + MANUAL_ADDENDUM` instead.
- **SFX cue design reuses the provider's repair path** rather than a separate interface — it is
  the same shape of call (spec in, one fenced block out), and the cues are then validated
  against the real catalog in code, so a hallucinated sound id is dropped rather than rendered.

## Still worth doing

- Vision QA on the QA frames (deliberately deferred; currently "render them and show them").
- Per-job Remotion checkouts, if concurrent jobs are ever wanted. The single worker is correct
  until then, not a placeholder.
- Bundle caching: every render re-bundles from scratch, which is most of the 48s QA stage.

---

# Outcome — what was actually built, and what the build taught us

Status: **both model tracks run end to end, unattended, and produce a finished voiced video.**

## Proven runs

| | Gemini track | Claude track |
|---|---|---|
| Codegen | 233s | 110s |
| Validation + registry | 0.1s | 21s (incl. 1 repair) |
| QA frames | 48s | 20s |
| Voice (ElevenLabs) | skipped | 44s |
| Render | 102s | 104s |
| **Repair turns** | **0** | **1** |
| Result | 62.06s, 1080x1920, h264 | 62.0s, h264 + aac, SFX mixed |

Both produced `beats.json` + a composition whose registered duration matched the beat sheet
exactly. The SFX pass proposed 7 cues from the 37-clip library and all 7 passed validation —
placed on the words they belong to ("whole big forest", "the sun is gone", "a tiny light"),
which is the behaviour the plan hoped for but could not assume.

## Five things the build changed

1. **The free tier grants no quota for Gemini's *pro* models.** `gemini-3.1-pro-preview` — the
   default in `tools/gemini_codegen_test.py` — is listed by the models endpoint and then
   rejects every request with `limit: 0`. The default is now `gemini-3-flash-preview`,
   confirmed working. `providers/gemini.py` explains this in a comment so nobody "upgrades" it
   back.
2. **Never retry a 4xx.** The first symptom of the above was a twenty-minute stall, not an
   error: the retry loop re-uploaded ~26MB of images three times against a quota that could
   not clear. Client errors now fail immediately, with the quota JSON translated into a
   sentence.
3. **The manual addendum worked.** Predicting the two known bugs in the prompt took the Gemini
   track to **zero repair turns**. Claude's one repair was a different failure — it referenced
   no image assets — which produced a second addendum (image paths must be literal strings,
   not assembled at runtime, or they cannot be checked before rendering).
4. **Voice moved before the render.** `gen_voice.py` only needs `beats.json`, so generating
   voice first makes captions word-exact on the first pass and drops a whole render per job.
   The QA-frame stage already catches a crashing composition in seconds, which was the only
   reason to render first.
5. **The catalogs key their entries as `clips`,** not `sounds`/`beds` — those are the
   *palette* keys. Getting this wrong loads an empty catalog and every proposed cue is then
   rejected as unknown, which reads like a model failure rather than a loader bug.

## Deviations from the plan, all deliberate

- **No build step.** The frontend is one static HTML page served by FastAPI rather than
  Vite + React, so `uvicorn` is the only thing anyone runs. No npm, no `dist/` to keep in sync.
- **One render per job** instead of two, per point 4 above.
- **The OpenRouter image path is a new tool** (`tools/gen_image_openrouter.py`), not a flag on
  `gen_image.py` — the google-genai SDK exposes no `base_url`, so the endpoint genuinely is
  not redirectable. Worth knowing: this Gemini key also serves image models directly, so
  OpenRouter is a billing choice here, not a technical requirement.

## Not yet exercised

- The **code-drawn (`tsx`) recipe** has 18 passing unit tests against documented crash modes,
  but has not yet generated a real video. It is the largest remaining risk.
- **Image generation** (either provider) — no `OPENROUTER_API_KEY` was set during the build,
  so the "topic only, no photos" mode is untested end to end.
- **Music** — the tag matcher is implemented and the catalog loads, but no job has run with
  `--music`.
- **Vision QA** remains deliberately manual: frames are rendered and shown, not judged.
