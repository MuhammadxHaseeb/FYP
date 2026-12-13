# Story generation: premise in, beat sheet out

These are copies of the working code that turns a user's free-form premise into a story (script
plus shot list). Use them as the starting point for the story-generation feature in a new app.

| File | What it is |
|---|---|
| `screenwriter.py` | **The core.** `build_script_prompt()` is the full prompt. `parse_script()` / `reflow()` / `normalise()` turn the model's JSON into timed beats, and `to_markdown()` renders `script.md` |
| `context.py` | `JobContext`: the inputs (brief, n_shots, target_seconds, …) the prompt reads |
| `providers/base.py` | The provider interface plus `extract_blocks()`, which pulls the fenced ```json out of a reply |
| `providers/gemini.py` · `providers/claude_cli.py` | The same prompt sent to Gemini or to the local Claude CLI |
| `example-script.md` · `example-shotlist.json` | One real output ("the-white-house") |

## Design decisions to keep

- **Ask for JSON, render the prose yourself.** The model returns one structured object (title,
  durationSec, styleSuffix, characterSheet, mood, beats[]). `script.md` is generated from that
  object. Asking for prose and parsing it back is guesswork.
- **One beat = one image + one spoken line.** Each beat has `text` (the clean caption), `tts`
  (the same line with eleven_v3 tags like `[sighs]`), and `imagePrompt`.
- **Pace: 3.0 words/sec, 0.6 s gap between beats.** These were measured from real ElevenLabs
  output. At 2.4 w/s, a 30 s video had 14 s of dead air.
- **Every image prompt stands alone.** The image model has no memory of earlier beats, so each
  prompt describes the whole scene. The art style goes once in `styleSuffix`.
- **Character sheet first.** One reference image of every recurring character is generated
  before the beats and passed to each one, so faces don't drift.
- **Emotional arc.** The delivery tags must move from beat to beat. If every beat is
  `[softly]`, the result is flat; that was the most common failure.
- **Approval gate.** Nothing paid (images, voice) runs until a person has approved the script.
- **No engagement CTA** ("follow for more") at the end.

See `../LESSONS.md` for the Gemini quota traps. The main one: never retry a 4xx.
