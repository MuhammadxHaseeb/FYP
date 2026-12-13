# Gemini prompt — shot-by-shot breakdown of a reference video

Claude cannot watch video; Gemini can. The user pastes this into Gemini WITH the video (one video
per chat; in Google AI Studio raise frame sampling if offered — default is ~1 frame/s, so
sub-second motion is an estimate), then pastes the reply (esp. the JSON) back to Claude.
Used for the Zyno Solutions promo → epox short-16 (Dec 2026).

````text
You are a senior motion designer and video editor. Analyse the attached video so precisely that another
editor, who cannot see it, can rebuild it shot for shot. Be literal and measurable. If you are unsure of
something, say "uncertain" and give your best estimate. Never invent detail you cannot see or hear.
Watch the whole video more than once: once for structure, once for motion, once for audio.

Return ALL of the sections below, in this order.

## 1. Overview
- Duration (s), aspect ratio, resolution and fps if detectable, platform it looks made for.
- One-paragraph summary: topic, story arc, target viewer, the hook, and how it ends (loop / call to action / payoff).
- Overall style in 5–8 keywords (e.g. "flat vector, kinetic type, paper collage, 3D glass, documentary").

## 2. Visual system
- Background(s): colour (hex estimates), texture, gradients, grain, vignettes.
- Palette: every recurring colour as a hex estimate plus what it is used for (text, accent, highlight, shapes).
- Typography: for each text style (headline, label, caption, number), give the font category or likely font,
  weight, case, letter-spacing, size relative to frame height (%), colour, alignment and any effect
  (outline, glow, gradient fill, highlight box).
- Layout: where text and key elements sit (top/middle/bottom, % from edges) and the margins kept empty.
- Recurring elements: logos, icons, shapes, frames, characters, mascots, progress bars.

## 3. Shot-by-shot timeline (the most important part)
Go through the video in order, with a new entry every time anything changes (at least every 1–2 s).
For EACH entry give:
- t_start – t_end (seconds, to 0.1 s)
- ON SCREEN: every visible element and its position
- TEXT: on-screen text exactly as written (verbatim, keep case and punctuation)
- MOTION: what moves, the direction, distance (as % of the frame), the duration (s), and the easing
  (linear / ease-out / ease-in-out / spring-bouncy / overshoot), plus blur, scale, rotation, opacity changes
- CAMERA: static / push-in / pan / zoom / parallax / shake, with the amount
- TRANSITION in and out: cut / dissolve / slide / wipe / zoom / match-cut / mask reveal, with duration
- MADE WITH (pick one and explain why):
  A = vector or typographic motion graphics (shapes, text, icons, charts animated in code or After Effects)
  B = layered collage (photo cutouts, paper textures, maps, archival images moved in 2.5D)
  C = filmed, 3D-rendered or AI-generated footage (real camera, CGI, or video-model output)
  D = screen recording or UI mock-up

## 4. Audio
- Voice-over: full transcript with a start time for every sentence (s). Describe the voice: gender,
  approximate age, accent, pace (words per minute), tone, energy, pauses, laughs or smiles in the voice,
  and how it relates to the screen (reads the on-screen text, or adds to it).
- Captions/subtitles, if any: position, font, size, colours, words per caption, how the current word
  is highlighted, and the animation.
- Music: genre, mood, tempo (BPM estimate), instruments, how loud it is under the voice, where it
  builds, drops or stops (timestamps).
- Sound effects: a list of every SFX with its timestamp (s), what it sounds like (whoosh, pop, click,
  riser, impact, swoosh, ding, typing) and which visual moment it is synced to.

## 5. Retention techniques
The hook in the first 1–3 s, pattern interrupts, the payoff, the loop or ending, and any tricks used to
keep people watching (questions, countdowns, reveals, open loops). Give timestamps.

## 6. Rebuild recipe
- Step-by-step: how you would recreate this video, in production order.
- Which parts would need real footage or AI-generated video/images (category C), and which could be built
  purely as animated graphics (A/B/D).
- The 3–5 details that matter most to get the look and feel right.

## 7. Machine-readable beats (JSON)
End with one JSON code block of this shape, covering the whole video with no gaps:
{
  "format": {"width": 1080, "height": 1920, "fps": 30, "duration_s": 0},
  "palette": [{"hex": "#000000", "use": ""}],
  "fonts": [{"role": "headline", "font": "", "weight": 700, "case": "", "size_pct_of_height": 0}],
  "vo": [{"start": 0.0, "end": 0.0, "text": "", "delivery": ""}],
  "beats": [{"start": 0.0, "end": 0.0, "text_on_screen": "", "visual": "", "motion": "",
             "easing": "", "transition_in": "", "transition_out": "", "made_with": "A|B|C|D"}],
  "sfx": [{"at_s": 0.0, "sound": "", "synced_to": ""}],
  "music": {"genre": "", "bpm": 0, "mood": "", "events": [{"at_s": 0.0, "event": ""}]}
}
````
