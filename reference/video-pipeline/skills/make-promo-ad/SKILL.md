---
name: make-promo-ad
description: Build a paid-social PROMO AD for a business or client brand (1080×1920 first, then 4:5 and 1:1) in 100% TSX — the "UI-card promo" format (pill label + headline + one centre graphic per beat, blur-wash scene changes, word-by-word caption pill, slow camera drift, progress bar, foil CTA end card) or the shorter "kinetic line ad" (problem lines → answer with a Found scan → CTA). Voice-anchored: every reveal lands on a spoken word. Use when the user wants a "promo ad", "client ad", "ad for my software house / business / brand", "an ad like this reference video", an "explainer ad" for a company, or a new version/language of the epox ads (short-15, short-16). Not for faceless content shorts (make-short), video-model pixels (make-ai-short) or the paper-collage documentary look (make-vox). Pairs with natural-narrator for the voice and suggest-sfx for sound.
---

# make-promo-ad — business promo ads, end to end

Two formats, both proven on epox (Dec 2026). Both are pure TSX on Remotion, skinned by the
CLIENT's brand rules (they replace `brand.md`), and both end on a call-to-action instead of a
loop. That is the opposite of the faceless-shorts rules, on purpose: an ad's job is one action.

| Format | Length | Kit | Reference build |
|---|---|---|---|
| **UI-card promo** (default): chip + headline + centre graphic per scene, caption pill | 30–35 s | `remotion/src/lib/explainer.tsx` | `short-16` `EpoxExplainer9x16` (Roman Urdu), `EpoxExplainerEn9x16` (English) |
| **Kinetic line ad**: 3 problem lines → "We find it first." → CTA, glass logo loop on top | 14 s silent, ~35 s narrated | `remotion/src/lib/epoxad.tsx` | `short-15` `EpoxAd9x16` (silent), `EpoxAdEn9x16/4x5/1x1` (narrated) |

## 0. Inputs to collect (ask only what is missing)

- **Brand pack:** palette, fonts (use the client's own font FILES, loaded with `FontFace` +
  `delayRender`, as `epoxad.tsx` does; never Google substitutes), logo as SVG path or video
  loop (never retype a logo as text), and its rules (where the accent may appear, shadows yes/no).
  Copy assets into `media/projects/<client>-ad/`.
- **Claims the client allows.** Write them down and never exceed them. For epox: lower-case
  "epox", no counts of apps/users, no prices, and the user removed "2019", "Faisalabad" and the
  named restaurant product. A phone mock-up uses skeleton rows, not invented features.
- **Safe areas:** 9:16 → all text between y 269 (14%) and y 1248 (65%), because Reels covers the
  rest. 4:5 and 1:1 → 72 px margin. The caption pill sits at y 1188, NOT at the bottom.
- **Cost gate:** state the cost of every paid call first (voice ≈ 1 credit per character).

## 1. Learn a reference video (optional, when the user shares one)

Claude cannot watch video. Give the user `references/gemini-breakdown-prompt.md` to paste into
Gemini with the video. It returns a timestamped shot list, palette, type, motion, audio, a
MADE WITH A/B/C/D class per shot and a JSON beats block. A/D shots → this skill. B → make-vox.
C → make-ai-short. Rebuild the STRUCTURE and techniques. Never copy their brand, wording or claims.

## 2. Script (with natural-narrator)

One idea per scene, 7–9 scenes: hook question → problem (a picture of it) → why → brand →
method (3 one-word beats) → the brand line (hero moment) → what we build → CTA. Write the voice
with `/natural-narrator`: it talks TO the viewer and never reads the screen. The on-screen copy is
short and must work with the sound off.

## 3. Voice first, then animate

Generate the voice BEFORE building the timing (natural-narrator has the commands). Every cue is
then a `[line, word]` anchor on the real alignment:

```tsx
const { at, end } = timer(VO);            // at(3) = line start, at([5, 7]) = word 7 of line 5
const caps = captionWords(VO, ROMAN);     // caption text ↔ spoken words, by index
```

Scene windows: `from(i) = at(i) - 0.15`, `to(i) = at(i+1) - 0.1`. The last scene holds 3.5–4 s.
**Hero beat rule:** add a ~0.9 s pause after the brand line (shift the later lines' `start` in
beats.json and re-run gen_voice WITHOUT `--auto-retime`; clips are cached, so it's free) so the
Found scan + corner lock finishes before the next scene washes in.

## 4. The kit (`lib/explainer.tsx`), what each piece is for

- `Scene from to [hold]`: blur-wash in, blur away up, plus a slow 3% camera push. Every scene.
- `Chip`: the small uppercase pill label over a headline.
- `Headline lines=[{text, at, muted?, out?, stack?}]`: rise-in lines. `stack + out` = a headline SWAP
  (pattern interrupt), e.g. "It wasn't the code." → "Nobody found the real problem.".
- `RowStack` (rows; `spin` = a loader icon that keeps turning), `TileRow` (2–3 square tiles; `missing`
  = dashed absent link, `searching` = the icon keeps hunting), `NoteCard`, `ChipGrid` (services),
  `PhoneMock` (generic app screen), `DropChart` (a usage line that climbs, then crashes on a word).
- `WordBeats`: big one-word beats ("Understand. Find. Build."); the earlier words dim.
- `Found` (from epoxad): the brand's signature. A scan line, foil fill, four corners lock on.
- `GlassLogo`: logo video loop, edge-masked. Its black is clamped to the ground with a
  `lighten` layer; without it a faint box shows (the source black was 9,10,13 vs ground 11,12,15).
- `FoilButton`: the ONE action. `CaptionPill`: paper pill, the spoken word black, others grey.
  `TopProgress`: a thin progress bar (fade it out when the end card arrives, or it crosses the logo).
- Frame 0 must already show text (`at: -1`). No empty opening second.

Kinetic line ad (`lib/epoxad.tsx`): `EpoxAd L copy tl`. `L` = `LAYOUT_9x16 | 4x5 | 1x1` (same
timeline, layout adapted), `copy` = all text in props (`AdCopy`), `tl` = `silentTimeline(copy)` or
`voTimeline(copy, VO, anchors)`. A new version = a new copy object + anchors, nothing else.

## 5. QA (not optional)

```
cd remotion && npm run gen
node scripts/frames.mjs <Id> <one frame per scene + the lock + the end card> --scale=0.5
```
Tile the PNGs and draw red lines at y 269/1248 (9:16) to check: text inside the safe area,
nothing over the logo, corners not touching neighbouring words, `textWrap: balance` (no orphan
words), the caption pill not colliding with centre graphics (keep graphics above ~y 1120).

## 6. Render, sound, master

```
node scripts/render-all.mjs <Id> --scale=1
ffmpeg -i remotion/out/<Id>.mp4 -i <proj>/voice/voice.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -t <dur> remotion/out/<Id>-voiced.mp4
python <proj>/make_sfx_plan.py          # builds sfx-plan.json FROM the word times (rerun after any retime)
PYTHONIOENCODING=utf-8 python tools/mix_sfx.py <proj>/sfx-plan.json
ffmpeg -i <out>-sfx.mp4 -vf "scale=in_range=full:out_range=tv,format=yuv420p" -c:v libx264 -crf 18 -preset slow \
  -profile:v high -r 30 -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 192k -movflags +faststart <final>.mp4
```
- Sound palette (library, $0): `whoosh-soft` on each scene change, `pop-reveal`/`ui-click-soft` per
  card, `whoosh-reverse` on a crash, `riser-soft` → `warm-shimmer` into the hero line, `ui-click-soft`
  as the lock tick in the pause after it, `pop-reveal` on the button. Cues under continuous speech
  barely measure (ducking). Accept that, or move them into a word gap.
- Remotion's mp4 comes out `yuvj420p`: the final ffmpeg pass above converts to true yuv420p.
- Deliverables: `<name>-9x16.mp4`, then 4:5 and 1:1 after approval, plus a cover PNG of the end
  card. Copy them where the user says (epox: `E:\Paradise07\Labs\side\our_website\marketing\ads\out\remotion\`).
  Don't commit unless asked.

## Gotchas learned

- `durationInSeconds` must be a literal number (the registry parses it with a regex). Update it
  by hand after a voice change: last VO end + hold.
- Lucide icons: type props as `React.ComponentType<any>`; `lucide-react` is already installed.
- The registry and `jobs.db` may already be dirty from other work. Only `npm run gen` should touch the registry.
