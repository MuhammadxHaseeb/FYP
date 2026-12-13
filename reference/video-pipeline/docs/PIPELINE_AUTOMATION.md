# Pipeline automation — where AI is used vs. where code runs the pipeline

## Purpose

`PIPELINE.md` explains what the video pipeline *does*. This document is the follow-up: for the
website prototype, **you (a person) won't be sitting in the loop** the way this conversation just
was. So every step in the pipeline needs to be sorted into exactly one of two buckets:

- **AI call** — a step that genuinely requires generation or judgment (writing code from a spec,
  fixing a bug, choosing a sound). Something only a model can do.
- **Code** — a step that is mechanical once its inputs exist: running a command, checking a file,
  copying an asset, deciding "did that work, yes/no." No judgment, no generation — just logic.

This split is grounded in a real run, not theory: we actually had Gemini write a video's
`beats.json` + Remotion composition from a script + photos, hit two real bugs, fixed them, and
carried it through to a finished video. What follows is that run, decomposed into "this part was
the model" vs. "this part had to be code standing in for what I was doing by hand."

**The core principle: default to code. Only reach for an AI call where code genuinely can't make
the decision.** Some things that *feel* like they need judgment don't — picking a music mood, for
example, can be a keyword match against tags instead of a model call. Reserve AI calls for the
few points where real generation or real judgment is unavoidable.

---

## The pipeline, stage by stage

| # | Stage | AI or Code | What actually happens |
|---|---|---|---|
| 1 | **Generate beats.json + composition** | 🤖 AI | One call: script + images + the "operating manual" (schema, component APIs, hard rules) in → `beats.json` + a `.tsx` file out. This is real generation — nothing else can do it. |
| 2 | **Validate the AI's output** | ⚙️ Code | Before spending a render cycle, static checks: is `beats.json` valid JSON matching the schema? Does the `.tsx` contain `export default`? Does it set `durationInSeconds` (not `durationInFrames`)? Do the image filenames it references match files that actually exist? *(See below — this would have caught both real bugs we hit, for free, before ever rendering.)* |
| 3 | **Plumbing** | ⚙️ Code | Copy the images into `media/projects/<project>/`, write a placeholder VO file from `beats.json`'s `vo[]` so captions have something to render before real voice timing exists. Pure file operations. |
| 4 | **Register + attempt render** | ⚙️ Code | Run the registry script, read back its *structured* output (not printed text — the manifest JSON it writes) and assert the registered duration matches `beats.json`'s `durationSec` within a small tolerance. Run the actual frame render; capture the exit code and any error text. |
| 5 | **Repair loop, on failure** | 🤖 AI (triggered by code) | If step 4 failed, code packages the *exact* error text and the current broken file, sends both back to the model with "fix this," and overwrites the file with the response. Code then loops back to step 2. **Cap this at a fixed number of attempts** (we needed exactly 1; budget for 2-3, then stop and flag for a human rather than looping forever). |
| 6 | **Visual QA** | 🤖 AI (optional) *or* 👤 human review | We did this by literally reading rendered frames ourselves. A vision-capable model *can* do this — sample a few rendered frames, send them back with a checklist prompt ("does the caption overlap anything, is the crop right, does the motion look intentional"). **This is the least proven part of the automated version** — fixing a *subjective* problem from a text description is much less reliable than fixing a *crash* from an error message. Recommendation: start by having this step flag for human review rather than auto-repair; only automate the fix-loop here once you trust the judgment quality. |
| 7 | **Voice generation** | ⚙️ Code (calls an AI service, but no judgment) | Code calls the ElevenLabs API with the exact lines/tags the model already wrote in `beats.json`. The synthesis itself is "AI," but the *orchestration* — which lines, what voice, what to do with the response — is fixed logic, not a decision. |
| 8 | **Re-time + re-render, mux** | ⚙️ Code | Update the composition's caption timing from the real voice output, re-render, mux voice onto video with ffmpeg. Mechanical. |
| 9 | **SFX cue design** | 🤖 AI | This is the second real judgment call: given the VO + real word timings + a catalog of available sounds (with tags/descriptions) + the house sound-design rules, propose *which sound, on which exact word, at what volume*. Structurally identical to step 1 — same shape of "spec in, generated artifact out" — we just did it by hand in the test instead of delegating it. |
| 10 | **Validate + mix SFX** | ⚙️ Code | Check the AI's proposed cue sheet: do the referenced sound IDs exist in the catalog, do cue times fall within the video's duration, are gains in a sane range? Then run the mix — pure ffmpeg. |
| 11 | **Music (optional)** | ⚙️ Code *usually suffices* | Picking a *mood* for a music bed doesn't need a full model call — a keyword/tag match between the beat sheet's mood words and each bed's tags is enough. Only reach for an AI call here if you want more nuanced mood-matching than tags provide. |

---

## What "code needs to implement this" looks like, concretely

You asked specifically about the moment right after beats.json exists — what does code actually
have to *do* with it. Concretely, in order:

1. `json.load` it. If it throws, don't proceed — go straight to a repair call with the parse
   error, or reject the whole generation and retry step 1.
2. Check required fields exist: `format.width/height/fps/durationSec`, `vo[]` (each entry has
   `beat`, `text`, `start`, `end`), `images[]` (each entry's `beat` has a matching `vo[]` entry).
3. Check the `.tsx` text (plain string/regex checks, no need to actually compile it yet):
   - Contains `export default <Something>;`
   - Its `compositionConfig` block contains `durationInSeconds:`, not `durationInFrames:`
   - `compositionConfig.id` is PascalCase (no hyphens/underscores)
   - Every `staticFile('projects/<project>/<file>')` call references a filename that's actually
     in `beats.json`'s `images[]` list (catches typos/hallucinated filenames before rendering)
   - No `useState`, `useEffect`, `setTimeout`, `setInterval` appear anywhere (the hard rule that
     crashes Remotion renders)
4. Only if all of the above pass: copy images, write the placeholder VO file, run the registry
   script, and — this is the part that's easy to get wrong — **read back the registry's
   structured manifest output, not stdout text**, and assert the registered duration is close to
   what `beats.json` asked for. (Our actual bug: the printed duration silently said `5s`. A script
   checking `abs(registered - beats.json.durationSec) < 1.0` catches this in one line, before any
   render is attempted.)
5. Attempt the actual frame render. Non-zero exit or thrown error → go to the repair loop (step 5
   in the table above), with the *raw* error text as input, capped at N attempts.
6. Only once render succeeds: proceed to voice → mux → SFX → mix, each of which is check-then-run
   the same way.

This is the shape of the whole prototype's backend, really: **a small state machine, where most
states are deterministic code, and a handful of states make one well-defined AI call with a
strict, checkable output contract, wrapped in a bounded retry loop.** Nothing about it requires a
person watching — the two places we needed judgment (fixing a bug from an error message, checking
a video visually) are exactly the two places you'd wire up an AI call or, initially, a "flag for a
human" fallback until you trust the automated judgment enough to remove it.

## What's proven vs. not, from the actual test we ran

- ✅ **Code-generation + repair loop**: proven. One AI call produced working files after one
  automated-shaped repair turn (we did the repair by hand, but it was just "here's the raw error,
  fix it" — no human insight was added beyond pasting the error).
- ✅ **Static validation catching real bugs before a render**: proven in hindsight — both bugs we
  hit (`durationInFrames`, missing `export default`) are exactly the kind of thing the checks in
  the list above catch for free, cheaper than a full render-and-crash cycle.
- ⚠️ **Vision-based QA**: not tested. We (a human) read the frames. Worth prototyping early, but
  budget for it being less reliable than the code-repair loop, and start with "flag for review"
  rather than "auto-fix."
- ⚠️ **AI-generated SFX cue sheets**: not tested — we designed the cues by hand in this run. Same
  shape of problem as step 1 (spec in, structured artifact out), so likely tractable the same way,
  but unproven until it's actually tried.
