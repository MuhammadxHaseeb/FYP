# Reaching Home — FYP

An asynchronous app that lets a father working in the Gulf *do something* with his young child
at home, instead of a video call she drops out of after ninety seconds. He picks a short animated
story and narrates it in his own voice (or, on busy nights, lets a clone of his voice read
it); she watches whenever she likes and can send one back. A
small animated companion on her screen carries everything between them.

**Status (13 Dec 2026):** design and planning only. Nothing is built, and no families have been
interviewed yet. The documents are **working drafts, not final**. Anything can change as the
situation or the evidence changes. [DECISIONS.md](DECISIONS.md) tracks what is open and what is
leaning one way.

---

## Read in this order

1. **[docs/START-HERE-v3.md](docs/START-HERE-v3.md)**: the handoff note. Four-line pitch, what
   changed between versions, risks, next steps. Its file table lists documents that are not in
   this folder (see *Missing* below).
2. **[DECISIONS.md](DECISIONS.md)**: every decision with its current status, plus where the
   documents disagree with each other.
3. **[docs/proposal/proposal-v3.md](docs/proposal/proposal-v3.md)**: the full argument: problem,
   evidence, product, commercial model, risks, fieldwork plan, companion (§4.9, Appendix E).
4. Then whichever area you are working on, below.

**To see the UI:** open [prototype/index.html](prototype/index.html) in a browser and tap through it.
The same screens live on the design canvas at
https://claude.ai/artifact/7ukk9oejYgH1R31ZUei6sZ (needs a claude.ai sign-in and a share).

## Folder map

```
fyp/
├── README.md                 you are here
├── DECISIONS.md              decision log: current position + status, conflicts between docs
├── CLAUDE.md                 instructions for AI coding agents working in this folder
│
├── docs/
│   ├── START-HERE-v3.md      handoff note (Oct 11)
│   ├── proposal/             WHY: the case for the product
│   │   └── proposal-v3.md
│   ├── product/              WHAT: features, behaviour, screens
│   │   ├── feature-catalogue-v2.md      34 features, the menu, not the plan (Aug 13)
│   │   ├── companion-behaviour.md       what the companion does, day in the life (Oct 11)
│   │   └── spec-and-wireframes-v2.html  65 screens / 13 flows, open in a browser (pre-companion)
│   ├── design/               LOOK: visual design
│   │   ├── design-system.md             draft v1: colours, fonts, illustration rules (not final)
│   │   └── critique-2026-12-13.md       design review (24/40) and the 13 fixes
│   ├── implementation/       HOW: build plans
│   │   ├── companion-implementation.md  rig, event contract, data model, Rive plan (Oct 11)
│   │   ├── companion-build-guide.md     earlier step-by-step Claude Code prompts for the pet
│   │   ├── story-video-pipeline-v2.md   story generation, own-voice and voice-clone paths
│   │   └── tools-and-stack.md           every tool needed, by phase (Oct 11)
│   ├── research/             background
│   │   ├── origin-idea-transnational-parenting.md   original idea doc + evidence + sources (Aug 11)
│   │   └── pawchi-feature-breakdown.md              the app that inspired the companion
│   └── _originals/           the .docx files exactly as received (read-only snapshots)
│
├── prototype/
│   ├── index.html            clickable UI prototype: open in any browser (works on phones too)
│   ├── source/               the 13 screens as exported from the design canvas
│   └── build.py              rebuilds index.html:  python prototype/build.py prototype/source prototype/index.html
│
├── reference/
│   ├── README.md             what in here is relevant to this project
│   └── video-pipeline/       code + docs bundle copied from the claude-faceless-shorts-creator repo
│
└── fieldwork/
    └── README.md             where questionnaires and family responses will go
```

### Conventions

- **Markdown is the working copy.** Edit the `.md` files. The `.docx` files in `docs/_originals/`
  are snapshots kept so nothing is lost. If you edit a Word doc instead, re-convert it or note
  the change in `DECISIONS.md`.
- **File names:** lowercase-kebab-case, no spaces, version suffix (`-v3`) when a doc is versioned.
  Keep superseded versions as `-v2`, `-v3` side by side, or move them to an `archive/` folder.
- **When something changes:** update the doc, then add a line to the log at the bottom of
  `DECISIONS.md` saying what changed and why.

## Missing (referenced in the docs, but not in this folder)

Track these down from the old chats, or recreate them:

| Document | Referenced by | Why it matters |
|---|---|---|
| Reaching-Home-Brief-v2.docx (8pp brief) | START-HERE, Proposal App. D | The short version for collaborators |
| Questionnaire-1-Father.docx (40 Qs) | START-HERE, Proposal §7.1 | **Needed for fieldwork, the next step** |
| Questionnaire-2-Home.docx (26 Qs) | START-HERE, Proposal §7.1 | **Needed for fieldwork, the next step** |
| Family-Conversation-Record v1 / v2 | START-HERE, Proposal §7.4 | Interviewer-led fallback if forms come back thin |
| Proposal v1 / v2, Feature-Map.md | START-HERE | Archive only. Safe to leave missing |
| Story Video Pipeline v1 | Pipeline v2 | v2 says what it reversed; v1 itself is gone |
| `new-app/CLAUDE.md` | Pipeline v2 ("What to reuse") | Not in the `ai-context` bundle that was copied |
| Spec & wireframes v3 | none | The wireframes predate the companion; a v3 would add it |
