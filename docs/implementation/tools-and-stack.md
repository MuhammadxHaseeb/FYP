<!-- Converted from ../_originals/tools-and-stack.docx. This Markdown is the working copy; the .docx is the as-received snapshot. -->

# Reaching Home — Tools & Stack Required

Oct 11, 2026 · @srxboltz

## Overview

Reaching Home needs about eight named tools, most of which already exist in the Mall pipeline, plus five pieces the two plans leave to be chosen. This doc lists them all, drawn from Companion Implementation and Story Video Pipeline (both Oct 11, 2026).

- **Already in hand:** Claude Code, Gemini image generation, Remotion, ElevenLabs sound effects and music, ffmpeg, a browser for SVG prototypes.
- **New, named in the plans:** Rive (production companion renderer), with Lottie as the fallback.
- **Still to choose:** the app framework, a speech-recognition model, an OCR tool, a job queue, and storage.
- **Voice (changed 2026-12-14):** the father's own opt-in voice clone is allowed, via ElevenLabs Instant Voice Cloning on the server (DECISIONS D15, T11). Still banned: cloning anyone else, a stock narrator in his place (open, Conflict 1), voice changing, and any text-to-speech library in the app.

Tools marked suggestion below are not named in the plans; they are common options to evaluate.

## Companion implementation

The companion runs at zero cost per child: Claude Code and an SVG browser preview for the prototype, Rive for production. The table runs in build order.

| Tool | Layer | What it does here | When |
|---|---|---|---|
| Claude Code | Prototype art + code | Draws the shared rig and the cat as named-part SVGs; builds idle, tap and event animations (Prompts 1–6) | Now |
| Web browser (SVG + CSS/JS) | Prototype renderer | Runs pet/preview.html; shows a child the companion during fieldwork | Now |
| Markdown spec files | Project context | CLAUDE.md, docs/rig.md, docs/companion-spec.md, docs/event-contract.md keep Claude Code on the rules | Now |
| ElevenLabs sound-effects library | Audio assets | About 10 non-verbal sounds per pet and about 6 shared sounds (clap, whoosh, fanfare, pop) | Now |
| Opus audio encoding | Audio assets | Her name clip and Baba's cheer, goodnight and countdown clips | After fieldwork |
| App framework: Kotlin, Flutter or React Native | App shell | Hosts the Companion component, written once per framework | After fieldwork (open question) |
| Rive editor + runtime | Production renderer | One state-machine input per event; small files that run on a 2 GB Android phone | After fieldwork |
| Lottie | Fallback renderer | Used only if Rive fails; each pose becomes a separate file | If needed |
| Android home-screen widget | Widget | Swaps 3–4 static stills per pet (widgets cannot animate) | After fieldwork |
| Sync backend (unnamed) | Data | Syncs the companion record to Baba's app | After fieldwork |
| Device camera, audio timing, simple physics | Mini-games | Photo booth; drumming and rhythm copying; ball, bubbles, kite | Last |
| rive-skills repo (third party) | Optional Claude Code skill | Rive help for Claude Code; read it fully before adding to .claude/skills | Optional |
| Budget Android phone, 2 GB RAM | Testing | Check smooth idle animation and under about 1 MB download per pet | Early |

One non-tool dependency: a designer will likely be needed to make the production Rive art from the prototype and event contract.

## Story video pipeline

The video side reuses the Mall stack, with ElevenLabs text-to-speech kept only for the father's own voice clone, and adds speech recognition, OCR and a vision check. Rendering moves onto the phone, so Remotion is kept only for the prototype and keepsake exports.

| Tool | Templates | Custom videos | Notes |
|---|---|---|---|
| LLM (Claude) | Story text to scene manifest; narratability check | Transcript to 4–8 beats; safety pass on image prompts | Small cost next to images |
| Vision LLM | — | Checks each image for text, anything frightening, mismatch with her words | Fails closed to a neutral scene |
| Gemini image generation | 6–10 images per story, once | 4–8 images per video | Style reference + character sheet; cheaper model for drafts, quality model for final |
| OCR (suggestion: Tesseract or Google Cloud Vision) | Every image; any letters fail the scene | Every image | No on-screen text ever |
| Speech recognition with word timings | — | Urdu/Punjabi code-mixed with English, from a 4-year-old | Unchosen; test on real recordings (suggestion: Whisper large-v3, Google Chirp, ElevenLabs Scribe). A person transcribes in the prototype |
| Audio cleanup (suggestion: ffmpeg afftdn + loudnorm, or RNNoise) | — | Denoise and normalise her recording only | Never change words, pitch or speed |
| ElevenLabs sound effects + music | Loopable music bed; per-scene effects | Reuses the shared library | Carried over from Mall |
| ElevenLabs Instant Voice Cloning + text-to-speech | His clone reads each scene's Urdu script, when he chooses it | — | Server only; one `voice_id` per father; per-character cost logged per story. Test Urdu quality on the owner's voice first (added 2026-12-14) |
| ffmpeg | Encoding assets (.webp, .ogg, Opus) | Encoding; prototype mixing | Carried over from Mall |
| Remotion (.tsx) | Music-only mp4 for the questionnaire | Prototype mp4 in fieldwork weeks 2–3 | No server render in production; keepsake exports later |
| On-phone player (native animation + audio) | Ken Burns per scene, music ducked under Baba's voice | Same player, scene length from her audio | Replaces server rendering |
| Opus encoder (low bitrate) | Baba's per-scene voice clips, about 1 MB per story | Her recording | Only voice travels between phones |
| Job queue (unnamed) | Internal batch jobs | Async jobs; notifies him, never her | Generation takes minutes |
| Storage (unnamed) | Versioned, immutable templates | Her audio, images, manifests | Audio-first archive |

## Shared infrastructure, accounts and keys

Both plans share one set of accounts. Key handling rule: no TTS-capable key ever reaches the app. The ElevenLabs key lives on the server, which only ever voices approved story scripts.

| Item | Used by | Note |
|---|---|---|
| Claude Code subscription | Companion prototype; video beats drafting | Build tool, not a runtime dependency |
| Anthropic API key | Manifest, beats, safety pass, vision check | Per-call cost logged per family and video |
| Gemini API key | All generated images | The main per-video cost |
| ElevenLabs account | Sound effects, music, and the father's voice clone | Starter for the FYP (10 clone slots, 65 clone adds a month). Thousands of fathers need Enterprise or another approach: see the scaling plan in Story Video Pipeline v2 and DECISIONS T12. Server-side only |
| Encrypted voice-sample storage (unnamed) | Father's voice clone | His original sample, kept as the master copy so the clone can be recreated on any plan or provider. Private bucket, server-only, access logged, deleted with his account |
| Speech-recognition provider key | Custom videos | Pending model choice |
| Rive account | Production companion art | Designer's tool |
| Existing Mall repo (Node.js, Remotion, ffmpeg) | Prototype videos; keepsake exports | Strip voice and caption stages |
| Push notifications (suggestion: Firebase Cloud Messaging) | Father's app only | The child's companion never triggers notifications |
| Server-side cap and cost log | Custom videos | One free per week per family, checked before any paid call |
| Git with a PR checklist | Companion code | Reject any need, counter, word, reminder or sad state |

## Checklist by phase

Before fieldwork you need only what you already have; everything new waits until five families respond. Neither plan gives prices, so measure real cost per custom video in the prototype.

**Now, before fieldwork**

- ☐ Claude Code, set up with CLAUDE.md and the three spec files
- ☐ Browser preview for the SVG companion (Prompts 1–4)
- ☐ Mall repo with captions removed: Gemini, Remotion, ElevenLabs sound effects and music, ffmpeg
- ☐ Clone test: clone the owner's own voice (ElevenLabs Instant Voice Cloning) and have it read one Urdu story script. State the cost first
- ☐ One budget Android phone with 2 GB RAM

**Fieldwork weeks 2–3**

- ☐ Manual transcription by a person, Claude for beats, Gemini for images, Remotion for the mp4
- ☐ Consent for recording a few children's voices to test speech recognition

**After fieldwork, if the result says build**

- ☐ Choose the app framework (Kotlin, Flutter or React Native)
- ☐ Rive editor, runtime and a designer
- ☐ Speech-recognition model, chosen on real recordings
- ☐ OCR tool and vision-LLM check
- ☐ Job queue, storage, sync backend and push notifications for the father's app
- ☐ Server-side weekly cap and per-call cost log
- ☐ Voice-clone plan sized to the number of fathers (DECISIONS T12), encrypted sample storage, and a legal check on storing voices abroad

**Never in production:** cloning anyone's voice but the father's, the clone saying anything but an approved story script, voice changing, any TTS library or key in the app, captions or on-screen text.
