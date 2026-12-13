# reference/

Material copied from other projects, kept for reuse. Nothing here is Reaching Home's own design.

## video-pipeline/

A snapshot of the `ai-context/` bundle from **claude-faceless-shorts-creator**, the repo that
produces faceless YouTube shorts. It proves the Claude → Gemini images → Remotion → mp4 pipeline
the story templates would be built on. Its own entry point is
[video-pipeline/INDEX.md](video-pipeline/INDEX.md). Its links are relative and still work.

What Story Video Pipeline v2 (`docs/implementation/story-video-pipeline-v2.md`) says to reuse:

| Path | Use for Reaching Home |
|---|---|
| `story-generation/` | Premise → script + shot list. Works as is |
| `LESSONS.md` | **Read first.** Silent render failures, quota traps, Windows gotchas |
| `docs/PIPELINE.md`, `docs/PIPELINE_AUTOMATION.md` | How each stage works; AI vs plain code |
| `skills/vidtsx-2d-generator/` | Remotion rules that prevent render crashes |
| `skills/suggest-sfx/` | Sound effects, library first |
| `skills/natural-narrator/`, `reference/punjabi-*` | AI narration in Urdu/Punjabi. **Only if AI voice is adopted** (see `DECISIONS.md`, Conflict 1) |
| `docs/PLAN.md`, `docs/README-webapp.md` | Design and outcome of the automated web prototype |

Not needed for this project (other products): `skills/make-promo-ad`, `skills/make-vox`,
`skills/make-ai-short`, `skills/make-short`, `docs/IDEAS*.md`, `docs/DESIGN-vox.md`,
`docs/brand.md` (a shorts channel's style), `reference/*-comic.json`. The example script and shot
list are adult content from that repo, not examples of a children's story.

`docs/CLAUDE.md` inside the bundle is **that** repo's instruction file. It does not apply here.

The real code (webapp, tools, Remotion project) still lives in the claude-faceless-shorts-creator
repo; only the story-generation Python was copied.
