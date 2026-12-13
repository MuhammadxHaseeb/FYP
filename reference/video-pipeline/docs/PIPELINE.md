# Pipeline explainer — for building an automated video-generation prototype

## Who this is for

You (a fresh Claude session, or an engineer) are being asked to help design a **website
prototype**: a user gives some context (a story, maybe some photos) and the site generates a
finished short video with no human doing the step-by-step work in between.

This document explains the pipeline that currently produces these videos **by hand**, one video
at a time, driven by a person (me) talking to Claude Code inside a repo called
`claude-faceless-shorts-creator`. It's not automated yet. Your job, after reading this, is to
figure out what it takes to make it run on its own.

The author of this document is not an AI/software developer — they're describing this as "AI
automation." Read that as: turn a working manual process into an unattended pipeline.

---

## The 30-second version

A video like this is a **vertical (1080×1920) short, ~60 seconds**, made of:
- A handful of still images, each animated with a slow pan/zoom ("Ken Burns" effect)
- A synced voiceover reading a short script, word-by-word captions burned into the video
- A few sound effects placed on exact words/moments
- Optionally, a quiet music bed under everything

It's built in two halves:
1. **The video track** — a piece of code (a React/Remotion "composition") that says "show image
   A from second 0 to 9, image B from 9 to 13, ..." and renders that to an .mp4. Silent.
2. **Audio** — generated separately (voice, sound effects, music) and mixed onto that silent
   video afterward with ffmpeg.

Everything in between — turning "a father remembers visiting a mall" into an actual script, beat
timing, and image choices — is currently a human (me) making creative decisions in a chat with
Claude, not a program.

---

## The 8 stages, concretely

Each stage has a clear input and output. This is the exact sequence used to build the example
video ("The Mall").

| # | Stage | Input | Output | Tool |
|---|---|---|---|---|
| 1 | **Script + beat sheet** | A story/topic in plain language | `script.md` (human-readable) + `beats.json` (machine-readable) | none — written directly (currently: a person, with Claude, deciding) |
| 2 | **Images** | Either user photos, or a prompt per beat | One image file per beat | User-supplied, OR `gen_image.py` → Google Gemini image API |
| 3 | **Video composition (code)** | `beats.json` + the images | A `.tsx` file (React code describing the timeline) | hand-written, following a template |
| 4 | **Render (silent video)** | The `.tsx` composition | A silent `.mp4` | Remotion (`npm run render`, runs a headless Chromium under the hood) |
| 5 | **Voice generation** | The VO lines in `beats.json` | `voice.wav` + exact per-word timestamps written back into `beats.json` | `gen_voice.py` → ElevenLabs Text-to-Speech (`/with-timestamps` endpoint) |
| 6 | **Mux voice onto video** | The silent .mp4 + voice.wav | A voiced .mp4 | `ffmpeg` |
| 7 | **Sound effects** | The voiced .mp4 + a list of (time, effect, volume) cues | An SFX-mixed .mp4 | `mix_sfx.py`, pulling clips from a shared, growing sound-effect library (also generated via ElevenLabs, its Sound Effects API) |
| 8 | **Music (optional)** | The SFX-mixed .mp4 + a mood | A final .mp4 with a ducked-under-the-voice music bed | `mix_music.py`, pulling from a shared library of pre-generated instrumental beds |

The final file is the deliverable. Every intermediate stage's output is also a real file on disk
(this matters for automation — each stage is independently re-runnable and cacheable).

---

## The data contract: `beats.json`

This is the single most important file to understand, because it's **the seam between "what the
video says" and "what the video shows."** Everything downstream (stage 3 onward) is generated
mechanically from this file plus the image files it points to. If you're automating this
pipeline, `beats.json` (or something equivalent to it) is what your "context → beats.json" step
must produce.

Shape (simplified):

```json
{
  "format": { "width": 1080, "height": 1920, "fps": 30, "durationSec": 61 },
  "vo": [
    {
      "beat": "entrance",
      "text": "That day was my off day...",       // the clean caption text
      "tts": "[reflective] That day was my off day...",  // same line + delivery-style tags
      "start": 0.0, "end": 6.63,                   // seconds, filled in for real after stage 5
      "words": [ { "w": "That", "start": 0.21, "end": 0.24 }, ... ]  // per-word timing, for captions
    },
    ...
  ],
  "images": [
    { "beat": "entrance", "file": "b1-entrance.jpg" },
    ...
  ]
}
```

- `vo[]` is the script, split into beats (a beat = one visual/one line, roughly). `start`/`end`
  begin as *estimates* (word-count ÷ words-per-second) and get overwritten with the *real*
  ElevenLabs timings once stage 5 runs.
- `images[]` maps each beat to a source image file, one-to-one (a beat can also span more than
  one image, e.g. a quick 3-shot progression inside one spoken line — see the example video's
  "Inside there were these huge models... Bigger than me." beat).
- The video composition (stage 3) is generated by walking this array and turning each beat's
  `start`/`end` (seconds) into frame numbers (`seconds × fps`), then telling the renderer "show
  this image for these frames."

---

## Where a human is currently making judgment calls

This is the part that matters most for automation — it's the gap between "a script exists" and
"beats.json exists." Right now, for every video, a person (with Claude) does all of the
following in conversation, none of it scripted:

- **Deciding the beat count and pacing** — how many visual cuts, how long each holds, where the
  natural pauses in a spoken memory should fall (rushed narration reads wrong for this genre).
- **Mapping images to beats** — given a set of photos (or image *descriptions*, if generating),
  deciding which photo goes with which line, including cases where one line needs multiple quick
  images (a wide → medium → close progression landing on an emotional word).
- **Writing delivery tags** for the TTS model (e.g. `[reflective]`, `[wistful]`) — these steer
  how ElevenLabs' `eleven_v3` model performs the line emotionally.
- **Picking a voice** — there's a small roster of ElevenLabs voice IDs with known character
  (warm storyteller vs. curious explainer vs. etc.); matching one to the tone is a judgment call.
- **Placing SFX cues on exact words** — e.g. a camera-shutter sound timed to land exactly on the
  word "pictures," not roughly near it. This requires the *real* per-word timestamps from stage 5
  (not available until after the voice is generated), then going back and hand-tuning.
- **QA'ing rendered frames before committing to a full render** — pulling a handful of frames at
  key moments and visually checking them (captions not overlapping content, image crops looking
  right, beat cuts landing where intended) before spending the time/cost of a full render.

None of this is exotic AI work — it's the kind of thing an LLM call (or a few) could plausibly
do given the story/photos as input, but **today it's not automated, it's a conversation.**

## What's already mechanical (safe to automate as-is)

Everything from stage 3 onward, given a finished `beats.json` and images, is already just running
scripts/commands — no judgment calls, fully scriptable:
- Generating the `.tsx` composition from `beats.json` (a template-driven transform)
- The Remotion render (`npm run gen && npm run render`)
- `gen_voice.py`, `mix_sfx.py`, `mix_music.py`, `ffmpeg` muxing

If a prototype only needs to prove out "given a *complete* beats.json + images, produce a video
end-to-end with zero human input," that part is close to a straight port of existing scripts into
a server-side job.

---

## Images don't require the user to upload photos

Important: the example video used real user-supplied photos, but that's not a requirement of the
pipeline. This repo already has a working path for **AI-generated images** used exactly the same
way — `tools/gen_image.py`, which calls Google's Gemini image-generation API (model presets:
`gemini-3-pro-image` for quality, `gemini-3.1-flash-image` for cheap/fast) given a text prompt,
and optionally a reference image to keep a character/style consistent across beats. Two other
example videos in this repo (`short-7-kids`, `short-13-water`) are built entirely from
Gemini-generated stills — no user photos involved at all.

So a prototype has two viable modes, and can offer both:
- **(a) User uploads photos** — an LLM step maps the user's context + their photos onto beats.
- **(b) User gives just a story/topic, no photos** — an LLM step drafts a script *and* an image
  prompt per beat; Gemini generates the images. Same pipeline from stage 3 onward either way.

This means "the user must have photos" is not a real constraint on the prototype — the actual
gap to close is generating `beats.json` (script + timing + one image spec per beat) from
whatever context the user gives, not photo handling.

---

## What a prototype architecture needs

Given the above, here's what's actually novel vs. what's a port of existing scripts:

**The one genuinely new piece:** a "context → beats.json" step. Given a user's free-form input
(a story, maybe photos), an LLM needs to produce: the VO lines split into beats, estimated
timing, delivery tags, a voice pick, and either an image mapping (mode a) or an image prompt per
beat (mode b). This is the part that replaces the creative judgment described above. It's the
part worth spending the most design effort on.

**Everything else is infrastructure, not novel AI work:**
- **Server-side rendering** — Remotion can render headlessly via `@remotion/renderer` (no
  browser UI needed, but it does spin up headless Chromium under the hood). This is the slowest
  step (minutes, not seconds) and the one most worth planning capacity/cost around.
- **A job queue** — rendering can't be a synchronous HTTP request; the site needs to kick off a
  job and let the user check back (or push a notification) when it's done.
- **Storage** — for uploaded photos (mode a), Gemini-generated images (mode b), and the
  rendered video files.
- **API integrations** — ElevenLabs (voice + SFX), Google Gemini (images), each needing their
  own API keys and error handling (rate limits, failed generations, retries).
- **Cost control** — every API call costs money; a prototype should track/cap spend per video,
  especially since voice regeneration and image generation are the priciest steps.
- **Some replacement for the QA step** — either accept lower quality-assurance than a human
  reading frames provides, or have an LLM look at a few rendered frames (vision) and flag
  obvious problems before finalizing.

---

## Glossary

- **Beat** — one segment of the video: roughly, one visual + the line of narration playing over
  it. A video is a sequence of beats.
- **Ken Burns (effect)** — animating a still photo with a slow pan and/or zoom, so it's not a
  static frame. Named after the documentary filmmaker known for this technique.
- **Remotion** — a framework for building videos out of React code; each frame of video is just
  that React component rendered at a given point in time.
- **TSX** — TypeScript + JSX, the file format Remotion compositions are written in.
- **Ducking** — automatically lowering the volume of one audio track (e.g. music) when another
  (e.g. voice) is present, so they don't compete.
- **LUFS** — a standardized loudness measurement (Loudness Units Full Scale), used to keep
  audio at a consistent, professional volume across a project.
- **Word-exact captions** — captions that highlight/pop exactly the word currently being spoken,
  which requires knowing the real start/end time of every individual word (from the TTS API's
  timestamp data), not just an estimate.
- **Mux** — combine separate audio and video streams into one file (here, via `ffmpeg`).
