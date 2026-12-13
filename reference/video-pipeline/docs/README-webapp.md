# webapp — the prototype

A local website that turns the context for a video into a finished vertical short, with nobody
in the loop. It wraps the pipeline this repo already had; `PIPELINE.md` explains what that
pipeline does by hand, `PIPELINE_AUTOMATION.md` sorts each stage into "needs a model" vs "is
just code", and `PLAN.md` is the design this implements.

## Run it

```bash
pip install -r webapp/requirements.txt
uvicorn webapp.backend.app:app --port 8000 --reload
```

Then open <http://localhost:8000>. That is the whole thing — the frontend is one static page
with no build step, so there is no npm install and no `dist/` to keep in sync.

Check the environment first if something looks off:

```bash
python -m webapp.backend.cli --check
```

## Run it without the website

The pipeline is a library, not a servlet. This is the same code path the site uses, and it is
the better way to debug:

From a premise, everything generated (no gate — the CLI is the unattended path):

```bash
python -m webapp.backend.cli --slug ghibli-test \
    --brief "anime ghibli style: a father returns from army duty and meets his
             three-year-old daughter for the first time; she hides behind her mother" \
    --seconds 40 --model claude --image-model gemini
```

Or from a script and stills you already have:

```bash
python -m webapp.backend.cli --slug my-short \
    --script shorts/short-7-kids-gemini/script.md \
    --images shorts/short-7-kids-gemini/images \
    --model gemini --style kenburns
```

`--dry-run` prints the exact prompt and stops, without calling any model — useful for seeing
what the model is actually being told. `--no-voice --no-sfx` skips everything that costs money.

## How a job flows

The user gives a **premise**, not a script. Two AI systems are involved and they are chosen
independently:

```
context ("anime ghibli style: a father returns from the army...")
   |
   |  script model  (Claude CLI or Gemini free)
   v
script.md + shotlist.json      <- beats, delivery tags, one image prompt each
   |
   === APPROVAL GATE ===       <- nothing has cost money yet
   |  user edits wording, image prompts, or drops shots
   v
   |  image model  (OpenRouter: Gemini or GPT)
   v
ref-character.png, then b1..bN.png
   |
   v
codegen -> validate -> QA frames -> voice -> render -> mux -> SFX -> .mp4
```

The gate matters because images are the per-run cost. A job sits at `awaiting_approval` until
someone POSTs to `/api/jobs/{id}/approve`; nothing reaches the image model before that. Pass
`auto=true` on submit (or just use the CLI) to skip it.

**Character consistency** is handled by generating `ref-character.png` from the script's
`characterSheet` prompt first, then passing it as a reference to every beat — the same
technique `shorts/short-13-water` used by hand. Without it a story with three recurring people
renders three different families across eight shots. The `ref-` prefix keeps it out of the
beat list (`KenBurnsRecipe.images_for_prompt` filters it).

Uploading your own stills switches all of this off: the text you type is then treated as a
finished beat sheet, and no script or image generation happens.

## The two model tracks

| | Gemini | Claude |
|---|---|---|
| How it runs | HTTPS to the Gemini API | the local `claude` CLI, over stdin |
| Cost | free tier key | none — your existing subscription |
| Images | inlined into the request (~26MB for 9 beats) | read off disk via `--add-dir` |
| Needs | `GEMINI_API_KEY`, `google-genai` | Claude Code installed and logged in |

Both satisfy the same contract — one fenced ```json block and one fenced ```tsx block — so
nothing downstream knows which one ran. Adding a third is one file in `providers/`.

## The two styles

- **`kenburns`** — stills with a slow pan/zoom under word-synced captions. Needs source images.
  This is the proven track: `shorts/short-7-kids-gemini/` was produced this way.
- **`tsx`** — every pixel drawn by the composition, no photographs. Needs no assets, but the
  model is writing real animation code, so `recipes/tsx.py` carries a much larger set of
  crash checks.

## Layout

```
backend/
  settings.py     paths, keys, and the UTF-8 subprocess environment
  context.py      one job's identity and every path derived from its slug
  validate.py     the static gate — read this first
  pipeline.py     the state machine
  jobs.py         SQLite job store + the single worker
  app.py          the HTTP API
  cli.py          the same pipeline, from a terminal
  providers/      gemini.py | claude_cli.py     "which model wrote this"
  recipes/        kenburns.py | tsx.py          "which kind of video"
  steps/          remotion.py | audio.py        the mechanical stages
  tests/          run them directly with python, no pytest needed
frontend/
  index.html      the whole UI
```

## Two things that will bite you if you change them

**The Remotion registry is one global namespace.** `registry.gen.tsx` and
`shots.manifest.json` are shared files, and `render-all.mjs` with no id argument renders every
shot in the repo. That is why there is exactly one worker thread and why every render call
passes an explicit composition id. Giving each job its own checkout is the way to make this
concurrent; adding threads is not.

**`gen-registry.mjs` exits 0 even when it silently skips a broken shot,** and falls back to a
5-second duration when it cannot find `durationInSeconds`. Its exit code means almost nothing.
`steps/remotion.py` therefore reads `shots.manifest.json` and asserts the registered duration
against `beats.json` — that check is the only thing standing between a typo and a 61-second
video that renders as 5 seconds with no error anywhere.

## Tests

```bash
python webapp/backend/tests/test_validate.py
python webapp/backend/tests/test_tsx_recipe.py
```

`test_validate.py` runs against real artifacts, not fixtures: it extracts the broken
composition from the `generate` turn recorded in
`Gem-Vids/03-gemini-output/gemini-codegen-log.md` and asserts that both bugs that run actually
hit are caught before a render is ever attempted.

## Images

`tools/gen_image.py` talks to Google directly and its endpoint is not redirectable — the
`google-genai` SDK exposes no `base_url`. `tools/gen_image_openrouter.py` is the OpenRouter
equivalent, same `--prompt`/`--out`/`--ref` flags and the same JSON sidecar, so the two are
interchangeable. OpenRouter namespaces its model slugs, so confirm one before relying on it:

```bash
python tools/gen_image_openrouter.py --list-models
```

Note that this key's Gemini account also serves image models directly (`gemini-3-pro-image`,
`gemini-3.1-flash-image`), so OpenRouter is a billing choice here, not a technical requirement.
