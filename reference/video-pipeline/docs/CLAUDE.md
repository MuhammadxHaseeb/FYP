# CLAUDE.md — claude-faceless-shorts-creator

A **faceless-shorts factory** driven by Claude Code. Four production tracks, one repo — the
right skill is picked automatically from the request:

| The user asks for… | Skill | Pixels come from | Projects live in |
|---|---|---|---|
| "make a short about X" (default) | `/make-short` | 100% TSX (Remotion animation) | `shorts/short-N-<niche>/` |
| "make an AI video short", "blue-man video" | `/make-ai-short` | a fal video model (locked recurring character) | `ai-shorts/<series>/` |
| "vox style / documentary / explainer short" | `/make-vox` | layered paper-collage (AI images + cutouts) | `vox-shorts/vox-N-<topic>/` |
| "promo ad / client ad / ad for my business", "an ad like this reference video" | `/make-promo-ad` | 100% TSX in the CLIENT's brand (UI-card promo or kinetic line ad) | `shorts/short-N-<client>-…/` (epox: short-15, short-16) |

**Voice style:** `/natural-narrator` is the approved "friendly professor" voice-over: talks to the
viewer instead of reading the screen, concise, small grins via eleven_v3 tags, plus the Roman Urdu
captions / Devanagari TTS trick for Urdu-Hindi versions. Use it for any narrated track when the
user wants the voice to "sound natural" or "speak on its own".

All of them share the same backbone: a `beats.json` contract, ElevenLabs voice with word-exact
captions (`gen_voice.py`), frame-by-frame QA at phone scale, library-first SFX (`/suggest-sfx`),
optional music bed. The three faceless tracks loop seamlessly (frame 0 == last frame) and have no
CTA outros; **promo ads are the exception**: they end on ONE call-to-action end card, follow the
client's brand instead of `brand.md`, and ship as 9:16 + 4:5 + 1:1. TSX crash rules live in
`/vidtsx-2d-generator`.

## Layout

```
tools/            Python tools: gen_voice, gen_sfx, gen_music, mix_sfx, mix_music, gen_chords,
                  gen_image, gen_clip, bakeoff_clip, cutout, capture_web
remotion/         the Remotion project — src/lib/ (shared + niche kits incl. collage.tsx),
                  src/shots/{short-N, ai-N, vox-N}/ — promo-ad kits: lib/explainer.tsx
                  (UI-card promo) and lib/epoxad.tsx (kinetic line ad, epox brand tokens)
media/            Remotion's public root: library/ (reusable: sfx, music, logos)
                  + projects/<proj>/ (media for ONE video — incl. committed AI clips & layers)
shorts/           TSX shorts: script.md, beats.json, sfx-plan.json each
ai-shorts/        generative shorts: + character.json (LOCKED reference), shot sidecars, IDEAS.md
vox-shorts/       collage shorts: + DESIGN.md (the visual language — read before any vox work)
brand.md          the style contract every skill reads (palette, motion, safe areas, SFX taste)
IDEAS.md          the TSX-shorts idea bank + niche ranking
.claude/skills/   make-short, make-ai-short, make-vox, make-promo-ad, natural-narrator,
                  vidtsx-2d-generator, suggest-sfx
webapp/           the automated web prototype: the same pipeline with no human in the
                  loop, driven by Gemini or by the local Claude CLI (see webapp/README.md)
```

## Conventions (hard rules)

- **Run everything from the repo root.** Tools resolve engine paths (media/library, catalogs)
  against their own location, but project paths (`shorts/...`) against the CWD.
- **Python:** any Python 3.10+ — the core pipeline is stdlib-only. Only vox layer production
  needs extras: `pip install pillow rembg` (cutout.py) and `pip install playwright &&
  playwright install chromium` (capture_web.py). `ffmpeg`/`ffprobe` and `node`/`npx` on PATH.
- **API keys** live in `.env` at the repo root (copy `.env.example`). Never commit `.env`.
  ELEVENLABS_API_KEY = voice/SFX/music · FAL_KEY = AI clips + images · GEMINI_API_KEY = images.
  A voice that lives on ANOTHER ElevenLabs account gets its own key (e.g.
  `ELEVENLABS_API_KEY_URDU`), named by `"keyEnv"` in that project's beats.json.
- **Registry is generated:** after adding/renaming a shot, `cd remotion && npm run gen`
  (frames.mjs/render-all.mjs do NOT run it themselves).
- **Media rules:** `media/library/` is for CROSS-VIDEO reusable assets only (each with a
  catalog). Anything generated FOR ONE video (story frames, AI clips, collage layers) goes in
  `media/projects/<proj>/`, referenced as `staticFile('projects/<proj>/x')`. Reuse before you
  generate — check the catalogs first.
- **Committed vs gitignored media:** AI-generated clips and collage layers in
  `media/projects/` ARE committed (paid, non-reproducible pixels). `*/voice/` and `*/output/`
  are gitignored everywhere (regenerable); `ai-shorts/*/shots/*.mp4` working copies too — the
  canonical clip lives in `media/projects/<name>/`.
- **Costs:** state the derived generation cost BEFORE spending it (ai-shorts clips, and for
  client work every paid voice/SFX/music call too), and never regenerate a locked character from
  text (see /make-ai-short's iron rules).
- **The web prototype is a wrapper, not a fork.** `webapp/` shells out to these same
  `tools/*.py` and `remotion/scripts/*.mjs`. If you change a tool's CLI, check
  `webapp/backend/steps/` for the caller. Its static gate (`webapp/backend/validate.py`)
  encodes the registry's real parsing quirks and is worth reading before writing any
  composition by hand.
- **QA is not optional:** render frames at phone scale and READ them before any full render.
