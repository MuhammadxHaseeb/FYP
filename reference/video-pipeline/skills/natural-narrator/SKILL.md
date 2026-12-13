---
name: natural-narrator
description: The "friendly professor" voice-over style. A calm, natural narrator who TALKS TO the viewer like a friend (never reads the on-screen text), concise, with small grins ([warmly], [chuckles]) on ElevenLabs eleven_v3, and word-exact timings for syncing visuals and captions. Covers writing the script in that voice, picking or designing the voice (English George; Urdu/Hindi via a self-designed voice), the Roman-Urdu-captions + Devanagari-TTS trick, multi-account keys, and the cost gate. Use when the user asks for a voice that "sounds natural", "speaks on its own", "like a professor / teacher / friend", "with a smile / grin", a voice-over in Urdu, Hindi or Roman Urdu, a second-language version of a video, or says "natural narrator". Works with make-promo-ad, make-short and the other tracks (it only replaces how the VO is written and generated).
---

# natural-narrator — the voice that talks, not reads

Approved by the user on the epox ads (Dec 2026). They rejected a voice that read the ad out
("reading the ad"). What they approved: a narrator who **speaks on his own, concisely, warmly,
with a grin**, like a teacher explaining something to a friend.

## 1. Writing rules (the important part)

- **Talk to the viewer, don't read the screen.** The screen says "Project stuck?"; the voice says
  "That project? Still 'almost done'?". The screen carries the meaning sound-off; the voice adds
  personality and the why.
- **Concise.** About 2.3–2.6 spoken words per second, 7–9 short lines, ~50–70 words for a 30 s ad.
  One thought per line.
- **Rhythm and questions.** Open with a question ("Your software is running… but is it actually
  working?"). Use triplets for method ("First, understand. Then, find. Then, build."). Use "…" for
  a beat before the payoff ("That's why we say… we find it first.").
- **Grins, sparingly.** Use one delivery tag every 2–3 lines, at the start of the line:
  `[warmly]`, `[chuckles]`, `[curious]`, `[thoughtfully]` (all proven on eleven_v3). Tags go in the TTS text only;
  gen_voice filters them out of the word map, so they never reach captions or anchors.
- **Plain call to action at the end**, in the narrator's own words ("Tell us your problem. Message us today.").
- **No claims the client hasn't approved** (counts, prices, cities, product names; see the project's brief).

## 2. Voices

| Language | Voice | id | Key (.env) | Notes |
|---|---|---|---|---|
| English | George, warm British storyteller | `JBFqnCBsd6RMkjVDRZzb` | `ELEVENLABS_API_KEY` | premade; approved |
| Urdu / Hindi / Roman Urdu | urdu-roman-v1 (user-designed) | `Xb29kv35iSa79hLNRac4` | `ELEVENLABS_API_KEY_URDU` | separate free account |

- **The free plan cannot use Voice Library voices via the API** (402 `paid_plan_required`; e.g.
  "Raju"). Premade voices and voices the user DESIGNS on their own account work. A free account
  holds 3 custom voices.
- **To make a new voice:** the user opens ElevenLabs → Voice Design (the API for it is blocked on free).
  Description that worked: *"A warm, friendly Pakistani man in his early 30s, speaking natural,
  conversational Urdu… like a kind teacher explaining something to a close friend… gentle smile in his
  voice… Clean studio recording."* Use the real script as the preview text. Save-labels don't affect sound.
- **A key from another account:** the user adds `ELEVENLABS_API_KEY_<NAME>=sk_…` to `.env` (a real key
  starts with `sk_`; the key ID does not work) and the project's `beats.json` gets
  `"keyEnv": "ELEVENLABS_API_KEY_<NAME>"`. Find a voice by name: `GET /v1/voices` with that key.

## 3. Roman Urdu captions with a reliable Urdu/Hindi voice

TTS reads Devanagari Hindi far more reliably than Roman Urdu; spoken Hindustani sounds the same.
So each `vo[]` line carries `text` = the Roman Urdu caption and `tts` = the SAME sentence
**word-for-word** in Devanagari (same word count, including tokens like `epox` → `ईपॉक्स`). The
aligned word times then map onto the caption words by index:

```tsx
const caps = captionWords(VO, ROMAN);   // lib/explainer.tsx; falls back to estimates if counts differ
```
Check every line after generating: `len(text.split()) == len(words)` (the make-promo-ad build prints OK/MISMATCH).

## 4. Generate

```
# first take: lay lines end to end with a short breath
PYTHONIOENCODING=utf-8 python tools/gen_voice.py --beats <proj>/beats.json --voice <id> \
  --model eleven_v3 --auto-retime --gap 0.35
# then add the hero pause (shift later lines' start by ~0.9 s in beats.json) and re-run WITHOUT
# --auto-retime, with --emit-ts <shot>/vo.gen.ts — cached clips, no new cost
```
- Cost: ≈ 1 credit per TTS character (tags included). State it BEFORE generating; unchanged lines
  are cached by (voice, model, text) and cost nothing.
- Mastering for ads: the final mix → `loudnorm=I=-14:TP=-1.5` (see make-promo-ad §6).
