"""Context -> script + shot list. The stage that did not exist before.

`PIPELINE.md` calls this "the one genuinely new piece": everything downstream of `script.md`
was already mechanical, but nothing turned a user's free-form premise *into* a script. The
pipeline's entry point was a beat sheet somebody had already written by hand.

This runs through the same `CodegenProvider` interface as the composition step, so it works on
either the Gemini or the Claude track without knowing which one it is talking to.

Output is one JSON object, not markdown. `script.md` is then generated *from* it. Asking for
prose and parsing it back would be guesswork; asking for a structured object and rendering the
prose ourselves is checkable.
"""
from __future__ import annotations

import json
import re

from ..context import JobContext
from ..providers.base import extract_blocks

# Narration pace, measured off real ElevenLabs output rather than assumed: eleven_v3 delivers
# these lines at about 3.5 words/sec. The estimate is deliberately a little slower than that,
# so a line that runs long still fits its slot — gen_voice.py speeds an overflowing line up by
# as much as 1.3x, which sounds rushed.
#
# Getting this wrong in the safe direction is not free. At 2.4 w/s every line finished
# ~1.5s early, and with a 1-2s pause added on top a 30-second video was 14 seconds of dead
# silence between beats.
WORDS_PER_SEC = 3.0

# Silence between one line ending and the next beginning. Long enough to breathe, short
# enough that the narration still feels like one continuous piece.
BEAT_GAP_SEC = 0.6


def build_script_prompt(ctx: JobContext) -> str:
    """Ask for a beat sheet and one image prompt per beat, from the user's premise alone."""
    shot_rule = (
        f"Use exactly {ctx.n_shots} beats." if ctx.n_shots else
        "Choose the beat count from the story itself — however many distinct visual moments it "
        "actually has. A single tender moment might be 5; a journey might be 9. Do not pad to "
        "reach a number, and do not compress two real moments into one image.")

    # target_seconds = 0 means the user did not pick a length, so the story sets it. Every
    # beat costs a paid image, which is why the ceiling is stated rather than left open.
    length_rule = (
        f"- Roughly {ctx.target_seconds} seconds of finished video."
        if ctx.target_seconds else
        "- Choose the length the story needs. These shorts work best between 25 and 60\n"
        "  seconds; going longer rarely helps. Do not stretch a small story to fill time.")
    pace_ref = (
        f"A {ctx.target_seconds}-second\n  video therefore holds far fewer words than "
        f"{ctx.target_seconds} x {WORDS_PER_SEC}."
        if ctx.target_seconds else
        "The spoken words are therefore far fewer than the runtime\n  multiplied by the pace.")

    return f"""You are the writer for a faceless vertical short (1080x1920, portrait).

The user has given you a premise, not a script. Turn it into a complete beat sheet AND the
image prompts needed to illustrate it.

## The premise
{ctx.brief}

## Target
{length_rule}
- {shot_rule}
- One beat = one image + one spoken line.

## Writing the narration
- Write for the ear, not the page. Short sentences. Concrete images.
- Pace at about {WORDS_PER_SEC} words per second. {pace_ref}
- **Timing is continuous narration, not a slideshow.** Each beat's `start` should be about
  {BEAT_GAP_SEC} seconds after the previous beat's `end` — a breath, not a stop. Longer gaps
  make the voice sound like it cuts out between shots. Only stretch a gap past a second where
  the silence is doing real dramatic work, and never past two.
- `text` is the clean caption: exactly the words spoken, no delivery tags.

## Performing the narration — `tts`

`tts` is the same line marked up with eleven_v3 audio tags. These are performance directions
for the voice actor, and they are stripped out before captioning, so they never appear on
screen. Used well they are the difference between a video that is read aloud and one that is
*performed*.

**Emotion:** `[excited]` `[sad]` `[happy]` `[angry]` `[nervous]` `[curious]` `[hopeful]`
`[proud]` `[regretful]` `[awed]` `[relieved]` `[resigned]`
**Volume and delivery:** `[whispers]` `[softly]` `[quietly]` `[firmly]` `[shouting]`
`[slowly]` `[rushed]` `[hesitant]`
**Non-verbal sounds:** `[laughs]` `[chuckles]` `[giggles]` `[sighs]` `[exhales]` `[gasps]`
`[sniffles]` `[voice breaking]` `[crying]` `[long pause]` `[pause]`

Rules that matter:

- **Give the video an emotional arc.** The tag on the last line should not be the tag on the
  first. If every beat is `[softly]` or `[gently]`, the narration is flat and the whole video
  feels the same from start to finish — that is the single most common failure here. Move
  through the feeling: curious, then worried, then hopeful, then quietly moved.
- **Tags can go mid-line, not only at the start** — that is how you land a specific word:
  `"He opened the door [gasps] and she was already running."`
- **Use a non-verbal sound where the story genuinely earns one.** A `[sighs]` before a hard
  admission, a `[chuckles]` on a warm memory, `[voice breaking]` on the line that hurts.
  One or two across the video. Sprinkled everywhere they become a tic.
- **Match the tag to the sentence.** `[excited]` on a line about loss will sound broken.
- Never tag more than about half the beats with the same word.
- End on the emotional payoff. No engagement-CTA outro — never "comment below", "follow for
  more", or similar.

## Writing the image prompts
Each beat needs an `imagePrompt` that a text-to-image model can render alone, with no memory of
the other beats. So:
- **Describe the full scene every time** — who is in frame, what they are doing, the setting,
  the light, the camera framing (wide / medium / close). Never write "the same room as before"
  or "he is now closer"; the model cannot see the previous image.
- **Name each character the same way every time**, using the exact wording from
  `characterSheet` below, so faces stay consistent across shots.
- Vertical 9:16 composition. Leave the lower third relatively uncluttered — captions sit there.
- **No text, letters, words, signage or watermarks in the image.**
- Do not put the art style in each prompt; it goes once in `styleSuffix` and is appended to
  every prompt automatically.

## The character sheet
`characterSheet` is a prompt for a single reference image showing every recurring character
together, full-body, neutral expressions, plain background. It is generated first and then
passed to every other shot as a visual reference, which is what keeps faces from drifting.
If the story has no recurring characters, set it to null.

## Output format — return EXACTLY one fenced ```json block, nothing else
```json
{{
  "title": "<short human title, 2-5 words>",
  "durationSec": <integer seconds>,
  "styleSuffix": "<the art style, appended to every image prompt, e.g. 'Studio Ghibli style anime watercolour, soft natural light, painterly'>",
  "characterSheet": "<reference-image prompt, or null>",
  "mood": "<3-6 words for the music underneath, e.g. 'reflective tender piano storybook'>",
  "notes": "<1-2 sentences on the emotional arc>",
  "beats": [
    {{
      "beat": "<short-kebab-slug, unique>",
      "text": "<the clean spoken line>",
      "tts": "<same line with [delivery] tags>",
      "imagePrompt": "<full standalone scene description>"
    }}
  ]
}}
```
"""


def parse_script(raw_response: str) -> tuple[dict, list[str]]:
    """Pull the JSON block out and shape-check it. Returns (script, problems)."""
    block, _ = extract_blocks(raw_response, want_json=True)
    if block is None:
        # Some models answer with a bare object and no fence.
        stripped = raw_response.strip()
        block = stripped if stripped.startswith("{") else None
    if block is None:
        return {}, ["the model did not return a ```json block"]

    try:
        script = json.loads(block)
    except json.JSONDecodeError as e:
        return {}, [f"the script JSON did not parse: {e}"]

    problems: list[str] = []
    beats = script.get("beats")
    if not isinstance(beats, list) or not beats:
        return script, ["the script has no `beats` array"]

    seen = set()
    for i, b in enumerate(beats):
        if not isinstance(b, dict):
            problems.append(f"beats[{i}] is not an object")
            continue
        for key in ("beat", "text", "imagePrompt"):
            if not str(b.get(key, "")).strip():
                problems.append(f"beats[{i}] is missing `{key}`")
        slug = str(b.get("beat", "")).strip()
        if slug in seen:
            problems.append(f"beats[{i}] reuses the beat slug '{slug}' — they must be unique")
        seen.add(slug)

    if not isinstance(script.get("durationSec"), (int, float)):
        problems.append("`durationSec` is missing or not a number")

    return script, problems


LEAD_IN_SEC = 0.3   # a beat of picture before the first word
TAIL_SEC = 1.0      # room to land on after the last word
MIN_LINE_SEC = 1.2  # even three words need time to register


def reflow(script: dict) -> float:
    """Lay the timeline out in code, overwriting whatever the model estimated.

    Language models are unreliable at this arithmetic — asking for `start`/`end` gets pacing
    *intent*, not a correct schedule, and small errors compound across nine beats into
    seconds of dead air. So the model's numbers are treated as a draft and replaced here.

    The estimate is deliberately slightly slow (see WORDS_PER_SEC). A line that comes back
    shorter than budgeted just widens its gap a little; one that comes back longer than its
    slot gets sped up by gen_voice.py, which is audible. Erring slow is the safe direction.

    Returns the total duration in seconds.
    """
    t = LEAD_IN_SEC
    beats = script.get("beats") or []
    for b in beats:
        words = len(str(b.get("text", "")).split())
        dur = max(MIN_LINE_SEC, words / WORDS_PER_SEC)
        b["start"] = round(t, 2)
        b["end"] = round(t + dur, 2)
        t = b["end"] + BEAT_GAP_SEC
    # The last gap is not a gap, it is the tail.
    return round(t - BEAT_GAP_SEC + TAIL_SEC, 1) if beats else 0.0


def normalise(script: dict) -> dict:
    """Fill in what the model left out and lay the timeline out properly."""
    script = dict(script)
    script["durationSec"] = int(reflow(script) + 0.999)  # whole seconds, rounded up
    script.setdefault("styleSuffix", "")
    script.setdefault("notes", "")
    for i, b in enumerate(script.get("beats") or [], 1):
        b.setdefault("tts", b.get("text", ""))
        b["beat"] = re.sub(r"[^a-z0-9-]+", "-",
                           str(b.get("beat", f"beat-{i}")).lower()).strip("-") or f"beat-{i}"
        b["file"] = f"b{i}-{b['beat']}.png"
    return script


def to_markdown(ctx: JobContext, script: dict) -> str:
    """Render script.md in the shape the composition prompt already expects.

    build_task_prompt() pastes this file in whole under a `### script.md` heading, so it needs
    to read like the hand-written scripts in shorts/*/script.md — a beat-sheet table.
    """
    rows = "\n".join(
        f"| {i} | {b['beat']} | {b.get('imagePrompt', '')[:90]} | {b.get('text', '')} | "
        f"{b.get('tts', '')} |"
        for i, b in enumerate(script.get("beats") or [], 1))
    return f"""# {script.get('title', ctx.title or ctx.slug)}

Vertical short, 1080x1920 @30, ~{script.get('durationSec')}s. Generated from a user premise.

**Art style:** {script.get('styleSuffix', '')}

**Arc:** {script.get('notes', '')}

## Original premise

{ctx.brief}

## Beat sheet

| # | Beat | On screen | VO (clean) | v3 delivery tags |
|---|---|---|---|---|
{rows}

## Production notes

- One image per beat, generated from the shot list in `shotlist.json`.
- Character consistency is held by `ref-character.png`, passed as a reference to every shot.
- No engagement-CTA outro — the video ends on the payoff line.
"""


def write_script(ctx: JobContext, script: dict) -> None:
    """Persist both artefacts: the prose the codegen step reads, and the machine shot list."""
    ctx.script_path.parent.mkdir(parents=True, exist_ok=True)
    ctx.script_path.write_text(to_markdown(ctx, script), encoding="utf-8")
    ctx.shotlist_path.write_text(
        json.dumps(script, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def load_script(ctx: JobContext) -> dict:
    return json.loads(ctx.shotlist_path.read_text(encoding="utf-8"))
