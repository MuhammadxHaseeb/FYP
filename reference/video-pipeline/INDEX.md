# ai-context

Everything an AI agent (or a new engineer) needs to work on this repo, collected in one place.
Copies, not originals — the live files stay where they are. Regenerate with the command at the
bottom if they drift.

**Read [LESSONS.md](LESSONS.md) first.** It is the only file here that exists nowhere else: the
findings that cost real time or money to discover, and that no amount of reading the code would
have told you.

---

## What each file is

### The instructions that actually drive behaviour

| File | What it does |
|---|---|
| [docs/CLAUDE.md](docs/CLAUDE.md) | Always loaded. The repo's hard rules and the routing table that picks a skill |
| [skills/](skills/) | The seven skills. These *are* the instructions — everything else is data |

The skills, in the order you would meet them:

- **`make-short`** — the default: 100%-TSX shorts, no photography
- **`make-ai-short`** — pixels from a video model, with a locked recurring character
- **`make-vox`** — layered paper-collage documentary style
- **`vidtsx-2d-generator`** — raw TSX generation + the crash rules the other three defer to
- **`suggest-sfx`** — the sound pass, library-first
- **`make-promo-ad`** — paid-social promo ads in a client's brand (UI-card or kinetic line ad)
- **`natural-narrator`** — the "friendly professor" voice-over style, incl. Urdu/Hindi

### Story generation (premise → script + shot list)

| File | |
|---|---|
| [story-generation/README.md](story-generation/README.md) | Start here: the design decisions behind turning a premise into a story |
| [story-generation/screenwriter.py](story-generation/screenwriter.py) | The full prompt + JSON parsing + timing reflow |
| [story-generation/providers/](story-generation/providers/) | Same prompt via Gemini or the Claude CLI |

### How the pipeline works

| File | |
|---|---|
| [docs/PIPELINE.md](docs/PIPELINE.md) | What the manual process does, stage by stage. Start here |
| [docs/PIPELINE_AUTOMATION.md](docs/PIPELINE_AUTOMATION.md) | Each stage sorted into "needs a model" vs "is just code". The spec the web prototype was built from |
| [docs/PLAN.md](docs/PLAN.md) | The web prototype's design, plus an Outcome section recording what the build actually changed |
| [docs/README-webapp.md](docs/README-webapp.md) | How to run the web prototype and the two hazards to respect |

### Contracts and taste

| File | |
|---|---|
| [docs/brand.md](docs/brand.md) | The style contract every skill reads: palette, motion, safe areas, SFX taste |
| [docs/DESIGN-vox.md](docs/DESIGN-vox.md) | The collage visual language — read before any vox work |
| [docs/IDEAS.md](docs/IDEAS.md) · [docs/IDEAS-ai-shorts.md](docs/IDEAS-ai-shorts.md) | Idea banks and the model-choice decisions, so they are not re-litigated |
| [docs/README.md](docs/README.md) · [docs/README-gem-vids.md](docs/README-gem-vids.md) | Repo overview; the file footprint of one Gemini-generated video |

### Worked examples

| File | |
|---|---|
| [reference/punjabi-dub-pattern.md](reference/punjabi-dub-pattern.md) | **The dubbing pattern.** English captions + native-language audio, and why that avoids fonts and RTL entirely |
| [reference/example-shotlist.json](reference/example-shotlist.json) | A real `shotlist.json`: beats, delivery tags, one image prompt each |
| [reference/punjabi-comic.json](reference/punjabi-comic.json) | Voice-design personas — the source of the Uncle voices |
| [reference/.env.example](reference/.env.example) | Key names only, with notes on which service needs which |

---

## The shape of the thing, in one diagram

```
context (a premise, in the user's words)
   |
   |  script model — Gemini free, or Claude CLI
   v
script.md + shotlist.json          beats, delivery tags, one image prompt each
   |
   === APPROVAL GATE ===           nothing has cost money yet
   |
   |  image model — OpenRouter
   v
ref-character.jpg, then b1..bN     the character reference goes first, and is
   |                               passed to every beat so faces do not drift
   v
codegen -> validate -> register -> QA frames -> voice -> render -> mux -> SFX -> music
```

Two AI steps do the creative work; everything else is deterministic code wrapped in a bounded
retry. That split is the whole design, and `PIPELINE_AUTOMATION.md` is where it came from.

---

## Where the real code lives

Not copied here, because copies of code go stale in a way copies of docs do not:

```
webapp/backend/validate.py     the static gate - read this first, it is the correctness anchor
webapp/backend/pipeline.py     the state machine
webapp/backend/settings.py     paths, keys, prices, the subprocess environment
webapp/backend/steps/          screenwriter | images | remotion | audio
webapp/backend/providers/      gemini | claude_cli - "which model wrote this"
webapp/backend/recipes/        kenburns | tsx      - "which kind of video"
tools/*.py                     the original CLI tools the pipeline shells out to
remotion/src/lib/              shorts.tsx (the kit), story.tsx (Ken Burns)
```

---

## Regenerating this folder

```bash
cd claude-faceless-shorts-creator
rm -rf ai-context/skills ai-context/docs
mkdir -p ai-context/skills ai-context/docs ai-context/reference
cp -r .claude/skills/* ai-context/skills/
cp CLAUDE.md PLAN.md PIPELINE.md PIPELINE_AUTOMATION.md brand.md IDEAS.md README.md ai-context/docs/
cp ai-shorts/IDEAS.md      ai-context/docs/IDEAS-ai-shorts.md
cp vox-shorts/DESIGN.md    ai-context/docs/DESIGN-vox.md
cp webapp/README.md        ai-context/docs/README-webapp.md
cp Gem-Vids/README.md      ai-context/docs/README-gem-vids.md
cp .env.example tools/personas/punjabi-comic.json tools/personas/english-comic.json ai-context/reference/
mkdir -p ai-context/story-generation/providers
cp webapp/backend/steps/screenwriter.py webapp/backend/context.py ai-context/story-generation/
cp webapp/backend/providers/{base,claude_cli,gemini}.py ai-context/story-generation/providers/
cp shorts/test-05-punjabi/script.md ai-context/reference/punjabi-dub-pattern.md
```

`INDEX.md`, `LESSONS.md`, `reference/example-shotlist.json` and `story-generation/README.md` are written by hand — do not overwrite them.
