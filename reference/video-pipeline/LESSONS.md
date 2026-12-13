# Hard-won findings

Things learned by hitting them, that are not written down anywhere else in the repo. Most cost
real time or real money to discover. Read this before debugging anything that "should work".

---

## Silent failures — the expensive category

**`gen-registry.mjs` exits 0 when it skips a broken shot.** It also falls back to a **5-second**
duration when it cannot find `durationInSeconds:`. So a 61-second video registers as 5 seconds
with no error anywhere. Never trust its exit code — read `remotion/src/shots.manifest.json` and
assert the registered duration against `beats.json`.

**A composition must be registered before it can be rendered.** `render-all.mjs` renders from
the manifest, so a brand-new `.tsx` that has not been through `gen-registry.mjs` produces
*nothing*, successfully. If a render "worked" but no file appeared, this is why.

**Two renders writing the same file corrupts it.** `render-all.mjs` always writes
`remotion/out/<CompId>.mp4`. Two processes at once interleave their writes and produce a file
whose h264 stream is damaged — `Invalid NAL unit size`, `Error splitting the input into NAL
units`. A player hitting that **freezes on the last good frame**, which looks exactly like "the
video only uses one picture". Check `ffmpeg -v error -i FILE -f null -` before believing a
visual bug. The file size is the giveaway: 1.4MB for a 50-second 1080x1920 video is impossible.

**Never run a CLI job while the web server might render.** The single worker protects the web
path from itself; it does not protect it from you.

---

## Models and keys

**Gemini's free tier grants NO quota for the pro models.** `gemini-3.1-pro-preview` is listed by
the models endpoint and then rejects every request with `limit: 0`. Confirmed working on the
free tier: `gemini-3-flash-preview`, `gemini-flash-latest`, `gemini-3.1-flash-lite`.

**Never retry a 4xx.** A retry re-uploads the whole request; for a nine-beat short that is ~26MB
per attempt. Three attempts against a quota that cannot clear turned an instant rejection into a
**twenty-minute stall** that looked like a hang.

**Rotating a key by adding a second one silently fails.** Putting the new key in as
`ELEVENLABS_API_KEY_2` next to the old `ELEVENLABS_API_KEY` leaves everything *looking*
configured while every request goes to the dead account. `settings.py` now warns about
near-miss key names in `preflight()`.

**Claude costs ~9x Gemini in reported terms** for identical work — 331,397 input tokens vs
43,590, because the Claude CLI prepends its own ~31.5K-token system prompt to every call. On a
subscription nothing is charged, but it matters if the track ever moves to a paid API.

**Sonnet is the right default for this pipeline.** Both AI steps are heavily constrained (a
strict JSON schema; a 40,000-character operating manual with the component APIs inlined). Gemini
*Flash* clears that bar with zero repair turns, so Sonnet clears it comfortably. Reach for Opus
only if the script *writing* disappoints — the codegen half is transcription against a spec.

---

## Images

**OpenRouter is not a base-URL swap.** `tools/gen_image.py` uses the `google-genai` SDK, which
exposes no `base_url`/`http_options`. OpenRouter speaks OpenAI-compatible chat completions and
returns the image as a base64 data URI at `choices[0].message.images[].image_url.url`. Hence the
separate `tools/gen_image_openrouter.py`.

**Verify slugs against the live catalogue.** Several plausible names do not exist — there is no
`google/gemini-2.5-flash-image-preview` and no `openai/gpt-image-1`. Run
`python tools/gen_image_openrouter.py --list-models`.

**These models return JPEG even when you ask for `.png`.** The tool corrects the extension to
match the bytes, so `--out` is a request, not a guarantee. Everything downstream must look files
up **by stem**, not by exact filename.

**Measured prices** (OpenRouter's own per-token figures are useless for images):
Nano Banana 2 Lite `$0.03`/image · Nano Banana 2 `$0.07`/image. A 9-image video is ~$0.27.

**Style must lead the prompt.** `"<style>. Scene: <what happens>"` produces the named style;
appending `"Art style: ..."` after a long scene description reliably comes back **photoreal**.
These models weight the opening of a prompt most heavily.

**The script model invents its own art direction if you let it.** It wrote "Cinematic oil
painting" and "Cinematic photography" on separate runs of Ghibli-intended briefs. An explicit
`art_style` preset overrides whatever it chose — that override is the only reason the style
holds.

**Character consistency is not automatic.** Each image is generated with no memory of the
others, so three recurring people become three different families across eight shots. The fix:
generate `ref-character.*` from a character-sheet prompt first, then pass it as `--ref` to every
beat. The `ref-` prefix keeps it out of the beat list.

---

## Audio

**TTS clips end at the last phoneme with no decay.** Mixing them raw cuts the waveform at
whatever amplitude it happened to be at — measured at **-8.8 dB on the final 40ms**, which is
audible as the voice snapping into silence at the end of every line. `gen_voice.py` now applies
a 20ms fade in and a 120ms fade out per clip; that tail drops to -33.6 dB.

**The narration pace assumption was wrong.** The screenwriter assumed 2.4 words/sec; eleven_v3
actually delivers ~3.5. Every line finished ~1.5s early, and with a 1-2s pause added on top a
30-second video was **14 seconds of dead silence**. Now 3.0 w/s with a 0.6s gap.

**Do not ask a language model for a schedule.** Asking for `start`/`end` gets pacing *intent*,
not correct arithmetic, and small errors compound across nine beats into seconds of dead air.
The timeline is laid out in code (`screenwriter.reflow`).

**Still open: codegen re-times the script.** The screenwriter lays out a tight 30s timeline and
the *codegen* model then writes its own `beats.json` timings, stretching it to 44s. Observed on
four runs. The fix is to pass the reflowed timings into the codegen prompt as fixed values
rather than letting it estimate.

**`--auto-retime` is essential after translating or re-voicing.** It recomputes every beat's
start from the clips' real durations so no line is ever atempo-squeezed. Without it a longer
translation gets compressed up to 1.3x and sounds rushed.

**Voice is cached by `sha1(voice|model|text)`.** Re-running a project reuses its clips for free.
Changing the voice or a single word re-bills only what changed.

**Music is the biggest "feels natural" win** and costs nothing — the beds are already in the
library. Continuous audio under the voice stops the gaps reading as dead air.

---

## Dubbing into another language

Documented properly in `reference/punjabi-dub-pattern.md`. The essentials:

**Keep `text` in the caption language and put the other language in `tts`.** The bundled fonts
load `subsets: ['latin']` only — Space Grotesk and Inter have no Gurmukhi or Arabic glyphs, so
native-script captions render as empty boxes. Keeping captions English sidesteps fonts and RTL
layout entirely.

**Then `--captions-from-text`**, which emits empty word arrays so `timeWords()` estimates the
written words across each line's real measured duration. Line-level sync stays exact; word-level
highlight becomes approximate — inherent to dubbing, since the spoken and written words differ.

**Reference images in place for a dub.** A dub generates no new pixels, so point the composition
at the original project's `projects/<slug>/` and skip the copy. A deliberate exception to the
one-folder-per-video rule in CLAUDE.md.

---

## Windows specifics

**Force UTF-8 on every subprocess.** Only `mix_sfx.py` reconfigures its own stdout; the rest
print em-dashes and will `UnicodeEncodeError` on a cp1252 console **after** the paid API call has
been billed. `settings.tool_env()` sets `PYTHONIOENCODING` and `PYTHONUTF8`.

**A timeout passed to `wait()` is not a timeout.** Reading a subprocess pipe blocks until the
pipe closes, so a child that hangs while holding stdout open never reaches the `wait()` call at
all. The timeout must be a watchdog that **kills the child** — killing it closes the pipe, which
ends the read loop.

**Merge stderr into stdout when streaming.** Reading one pipe to EOF and only then reading the
other deadlocks as soon as the second pipe's buffer fills, which ffmpeg manages within seconds.

---

## Working practice

- **Judge at the approval gate.** Editing an image prompt there is free; regenerating a bad
  image afterwards is $0.03.
- **Same slug = same folder.** Re-submitting reuses existing images for free; a new title makes
  a new folder and pays again. Resuming a failed job costs nothing for what already succeeded.
- **`--dry-run` prints the exact prompt and sends nothing.** Use it before spending.
- **Render at `--scale=1`.** The default is 2, i.e. 4K, which is how a 61-second short became a
  265MB file.
- **Check the QA frames, not just the exit code.** They exist because a composition can render
  perfectly and still be wrong.
