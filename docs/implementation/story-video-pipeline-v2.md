<!-- Converted from ../_originals/story-video-pipeline-v2.docx. This Markdown is the working copy; the .docx is the as-received snapshot. -->

# Reaching Home — Story Video Pipeline v2

Dec 13, 2026 · @srxboltz

## Summary

Every story ships as a finished mp4 with AI narration, captions, music and sound effects. A family can watch it as it is, or a parent can re-record the narration in their own voice.

This reverses v1, which removed all generated voice and on-screen text. The existing Mall pipeline now carries over almost unchanged; the only new work is the own-voice path.

|  | v1 | v2 (this doc) |
|---|---|---|
| AI voice | Never | Default narration |
| Captions | Never | On the AI-voiced video only |
| Output | Scene images + manifest, played on the phone | Finished mp4 |
| Parent's voice | Required | Optional, replaces the AI voice |

## What each story produces

One generation run makes three files. A fourth is made only when a parent records.

| File | Contents | Used for |
|---|---|---|
| full.mp4 | Pictures, AI narration, captions, music, sound effects | "Use as is" |
| blank.mp4 | Pictures, music, sound effects. No voice, no captions | The base a parent records over |
| scenes.json | Each scene's start, end and narration text | Timing, and the script shown while recording |
| own-voice.mp4 | blank.mp4 re-timed to the parent's clips, their voice, music ducked under it | The re-voiced version |
| clone-voice.mp4 | blank.mp4 re-timed to the father's **voice clone** reading the scene script, music ducked under it | When he chooses "let my voice read it" (added 2026-12-14) |

## Father's voice clone (added 2026-12-14)

Decided in DECISIONS D15–D17 and proposal §4.6. The father may opt in to a clone of his own voice, which reads a story's script on nights he cannot narrate.

1. **Clone once, at setup.** He records about 1–3 minutes in the app, starting with a spoken consent line. He records once and is never asked again. The server keeps the sample, encrypted, as the master copy (see "Scaling the voice clone" below), uploads it to ElevenLabs Instant Voice Cloning, and stores the returned `voice_id` on his account.
2. **Each story.** For each scene the server sends the approved Urdu script line and his `voice_id` to ElevenLabs text-to-speech, then re-times blank.mp4 to those clips exactly as for own-voice.mp4.
3. **Mix any scene.** He can replace any scene with a real recording. Real clips and clone clips can sit in the same story.
4. **He approves before sending.** The story is labelled as read by his clone for both adults.
5. **Off switch.** Turning the clone off, or deleting his account, deletes his stored sample, the voice on ElevenLabs and the `voice_id`, together.

Cost: one text-to-speech call per scene, charged per character. State the cost before the first call and log it per family and per story (rules 8 and 9).

## Scaling the voice clone (added 2026-12-14)

ElevenLabs caps clones in two ways, and both matter:

| Plan | Clones kept at once (slots) | Clones added or edited per month |
|---|---|---|
| Starter | 10 | 65 |
| Creator | 30 | 95 |
| Pro | 160 | 290 |
| Scale / Business | 660 (some 2026 guides say 2,200 for Business) | 1,040 |
| Enterprise | Custom | Unlimited |

Figures from ElevenLabs help pages, some of them old. Check the current plan page before choosing.

**Rotating clones does not scale.** Deleting an idle father's clone and recreating it when he next makes a story uses the monthly add/edit allowance. With 1,000 fathers making one story a week on 10 slots, almost every story needs a recreated clone: about 4,000 a month against Starter's 65. Rotation stretches a plan a little; it does not make 10 slots serve thousands.

**Plan by size:**

| Fathers | Approach |
|---|---|
| FYP study (up to 10) | **Starter.** One permanent clone per father. No rotation |
| Up to about 600 | **Scale or Business.** Every father keeps a permanent clone |
| Thousands | **ElevenLabs Enterprise:** a contract with custom slots and unlimited clone creation |
| Thousands, cheaper | **A provider that takes the reference sample with each request** instead of storing a clone, so there are no slots. Check Urdu quality and its terms first |
| Thousands, no provider limits | **Self-hosted open-source voice model** on our own GPU server. Most work; Urdu quality unproven |

**What makes switching possible: keep every father's original sample.** It is the master copy of his voice. From it we can recreate his clone on a bigger plan, on another provider or on a better model later, without asking anyone to record again. Without it, every change of provider means every father records again.

Because the stored samples are the voice database the proposal warns about (§4.6), they need:

- Encryption at rest, in a separate private bucket that only the server can read. No download link, no copy left on the phone after upload.
- An access log for every use of a sample.
- Deletion of the sample, the provider clone and the `voice_id` together, when he switches the clone off or deletes his account.

**Consent at account creation.** A separate voice-consent screen with its own checkbox, not a line in the general terms: what is recorded, that it is used only to read stories, that it is stored by a US provider, and how to delete it. His spoken consent line is kept as proof. Our terms pass on ElevenLabs' prohibited uses, since we accepted them as its customer. An agreement does not override data law in the UAE, Saudi Arabia or Pakistan, so a legal check comes before a real launch.

**Code shape:** the voice provider sits behind the provider abstraction (DECISIONS T5). The app and the story pipeline ask for "his voice reading this line" and never call ElevenLabs directly, so moving to Enterprise or another provider changes one module.

## Pipeline

The left column is the existing Mall pipeline, unchanged. It renders once and writes two videos; the right column's lower half is the only new work.

![diagram](assets/story-video-pipeline-v2-image1.png)

story pipeline · 6 shared stages, 2 outputs, 1 optional branch

The approval gate sits before images and narration, so a rejected script costs only one LLM call.

## The own-voice path

The parent records one scene at a time, and the video stretches to fit their voice. Recording over the whole video in one take would force them to match the AI's pace.

1. **Record scene by scene.** The app shows one scene, looping its Ken Burns move, with that scene's narration text as a prompt. The parent speaks, then taps next or retakes. Music stays off so the clip is clean.
2. **Clean the audio.** Denoise and normalise only. Never change pitch, speed or words.
3. **Re-time the video.** Each scene's length becomes the length of the parent's clip. Re-render blank with these durations; trimming the existing mp4 would cut scenes mid-move.
4. **Mix.** Place each clip at its scene's new start. Duck the music bed under the voice, using the same logic as tools/mix_music.py. Sound effects play at their offsets within each scene.
5. **No captions.** The parent will not say the AI's exact words, so the AI captions would be wrong. Speech-to-text captions are a later option once Urdu and Punjabi recognition is tested.

## Data contract: scenes.json

scenes.json is written after the AI narration is generated, so its times are real, not estimated. It extends the Mall pipeline's beats.json with a version and per-scene sound cues.

```
{
  "id": "thirsty-crow",
  "version": 1,
  "source": "Aesop (public domain)",
  "lang": "ur",
  "music": { "bed": "gentle-village-loop.mp3", "mood": "warm" },
  "scenes": [
    {
      "id": "s1",
      "image": "s1.jpg",
      "text": "Ek kawwa bohat pyasa tha...",
      "start": 0.0,
      "end": 4.2,
      "sfx": [{ "file": "wings.mp3", "at": 0.5 }]
    }
  ]
}

```

- **Published stories never change.** Fix one by publishing version: 2; existing own-voice videos keep pointing at the version they were recorded on.
- **Store the parent's per-scene clips plus the story id and version**, not only the final mp4, so a video can be re-rendered later.

## Rules the pipeline must enforce

Each rule is a check a build can fail on, so the pipeline does not drift.

1. **Never alter a family member's recording** beyond denoise, normalise and encode. No pitch, speed or voice changing.
2. **No voice cloning of family members except the father's own, opt-in clone** (D15). Never the child's voice; no audio of the child is ever used to make a voice. The clone only reads approved story scripts from the library: no free text, messages, countdown or companion lines. Whether a stock AI narrator ships at all is still open (DECISIONS, Conflict 1).
3. **No captions over a real person's voice.** Captions appear only on full.mp4.
4. **No text inside images.** Prompts forbid it, and an OCR pass fails any scene with detected letters.
5. **No likeness of real people.** Characters are cartoons; a family's photos never go to an image model.
6. **Public-domain or original stories only:** Panchatantra, Hitopadesha, Aesop, Sheikh Chilli, Akbar–Birbal, or our own.
7. **Child-safe.** Nothing frightening for a four-year-old; reviewed for cultural fit.
8. **Approval before any paid call.** The script is approved before images and voice are generated, with the cost stated.
9. **Spend logged per family and per video** from day one.
10. **Never retry a 4xx** from Gemini or ElevenLabs; a retry re-uploads the whole request against a quota that cannot clear.
11. **The voice provider key and `voice_id`s stay on the server.** The app never calls ElevenLabs directly, and there is no endpoint that speaks arbitrary text in a father's voice.

## What to reuse from the existing repo

The ai-context/ bundle from claude-faceless-shorts-creator holds everything below. Its new-app/CLAUDE.md is the instruction file for the new app's repo.

| From the bundle | Used for |
|---|---|
| story-generation/ | Premise to script and shot list; works as is |
| skills/natural-narrator/ | How the AI narration sounds, including Urdu and Hindi |
| reference/punjabi-* | Punjabi voice recipe |
| skills/suggest-sfx/ | Sound effects, library first |
| skills/vidtsx-2d-generator/ | Remotion rules that prevent render crashes |
| LESSONS.md | Silent render failures and API quota traps |
| docs/PIPELINE.md | How each stage works |

The promo-ad, vox and AI-short skills are for other products and are not needed.

## Build order

The first story can be made by hand with the existing repo today; automation comes after families respond.

1. **One story by hand.** One folk story through the existing pipeline: script, Gemini images, AI narration, Remotion. Export both full.mp4 and blank.mp4.
2. **One own-voice video by hand.** A parent records scene by scene; re-time and mix with the existing tools. Record how long each step took and what went wrong.
3. **Automate story generation** in the app: premise in, full.mp4 + blank.mp4 + scenes.json out, with the approval gate.
4. **Build the in-app recorder:** scene-by-scene capture, retake, playback.
5. **Automate the re-time and mix** to produce own-voice.mp4.
6. **Clone test by hand.** Clone the owner's own voice with ElevenLabs Instant Voice Cloning, have it read one story's Urdu script, and compare it with a real recording of the same scenes. Go on only if it sounds like him in Urdu.
7. **Automate clone-voice.mp4:** consent and sample capture at setup, per-scene text-to-speech, the same re-time and mix as step 5, and the off switch.
8. **Later:** speech-to-text captions for own-voice videos, if recognition quality allows.

## Open questions

- ☐ **Does the proposal allow AI voice?** Partly answered 2026-12-14: §4.6 now allows the father's own voice clone. A **stock** AI narrator in full.mp4 is still undecided (DECISIONS, Conflict 1).
- ☐ **Does the clone work in Urdu and Punjabi?** Test on the owner's voice first (build step 6).
- ☐ **Vertical or horizontal?** The Mall pipeline is 1080×1920; children often hold the phone sideways.
- ☐ **How long is a story?** The pipeline targets 25–60 s; bedtime stories may want 3–5 min, which multiplies image and voice cost.
- ☐ **Where does the re-render run** for own-voice videos: server Remotion, or playback on the phone?
- ☐ **Which narration language and voice** per family: Urdu, Punjabi or English?
- ☐ **Consent and storage** for parents' and children's recordings, settled before any goes to a third-party API.
