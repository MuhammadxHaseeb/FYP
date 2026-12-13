# Decisions

Everything decided so far, pulled out of the docs into one place. **None of it is final.** The
project owner can change any of these as the situation changes. The status says how firmly each
one is held right now:

- **Open**: undecided, or the docs disagree.
- **Leaning**: a current position, easy to change.
- **Strong**: argued at length in the docs. Change it on purpose, and record why here.

Where a decision comes from: `P` = proposal-v3, `SH` = START-HERE-v3, `SPEC` =
spec-and-wireframes-v2, `CAT` = feature-catalogue-v2, `CB` = companion-behaviour,
`CI` = companion-implementation, `SVP2` = story-video-pipeline-v2, `TS` = tools-and-stack.

---

## ⚠ Conflicts between documents (resolve first)

### 1. Generated (AI) voice: banned, or the default narration?

| Earlier docs (Aug–Oct) | Story Video Pipeline v2 (Dec 13, newest) |
|---|---|
| "No generated human voice ever reaches either end" (P §4.6, SH #1, SPEC §03, CAT §H, TS) | Every story ships as `full.mp4` **with AI narration and captions**. A parent *may* re-record in their own voice |
| Templates are wordless, with no on-screen text (P §4.1, SH #4) | Captions on the AI-voiced video |
| The father's narration *is* the product; AI stories must not replace it (P §4.7) | The father's voice is optional |
| The phone plays scene images plus a manifest, with no server render (TS) | A finished mp4 per story |

SVP2 says this itself: *"Confirm §4.6 is updated before building v2."* Things that would need
re-checking if v2 stands: the scam-risk argument (P §4.6; it is about **cloned family voices**,
which v2 still bans, rather than stock narrators); the literacy argument for wordless templates;
risk Q3 ("will he narrate?"), which matters less if narration is optional; and the companion rule
"his is the only voice that speaks".

Since v2 is the newest, it may be the new direction. **Decision needed:** adopt v2 and update the
proposal, or keep v1. A middle option: AI narration for the father's *preview* only (B.3), never
sent to the child.

### 2. Story preview before he records

SPEC B.3 says to use a plain **human** reference narration, never synthetic. SH ("Assets") says
to consider priming him with the **music-only** pass instead. SVP2 uses the **AI** narration as
the default. Status: **Open**.

### 3. Age band

P §1.3 and Q8 say 4–12 is too wide, and that a narrower band or two modes is still undecided.
SPEC §02 already decided "v1 ships for **4–8**". Status: **Open**, with SPEC leaning to 4–8.

### 4. Video format

The pipeline is 1080×1920 vertical (SVP2 open question), while children often hold phones
sideways. SPEC §05 says 720p. Status: **Open**.

---

## Product

| # | Decision | Status | Source |
|---|---|---|---|
| D1 | Asynchronous only: nothing needs both ends awake | Strong | P §4.2 |
| D2 | Four tests per feature: survives asynchrony · costs the adult at home nothing but a press · accumulates · works if he cannot read | Strong | P §4.2 |
| D3 | Track *who starts* each feature. An all-father-initiated release is a design failure | Strong | P §4.2, SH #5 |
| D4 | Notifications go to him, never to the home side | Strong | P §4.5 |
| D5 | Feature set: 1 anchor (narrated story) + 6 light activities + capped generated video (his day / her video back) | Leaning | P §4.3 |
| D6 | Always present: archive (kept forever), countdown (in his voice), companion | Leaning | P §4.3 |
| D7 | Not building: voice cloning, discipline by proxy, shared calendars, family feeds, streaks, read receipts to him, social layer, manual growth tracker | Strong | P §4.7 |
| D8 | Removed in v2: Quran sabaq, bedside device, posted SD cards. Homework help deferred | Leaning (sabaq "most want revisited") | P App. C |
| D9 | Pairing by 6-character family code; no accounts or passwords | Leaning | SPEC A.4, H.4 |
| D10 | Daily task: playful, skippable, never tracked | Strong | SPEC M.3 |
| D11 | Every generated video is approved by an adult before delivery | Strong | P §4.3, SPEC D.4/F.4 |
| D12 | Real voices are never altered beyond denoise / normalise / encode | Strong | SVP2, P §4.6 |
| D13 | Public-domain or original stories only; no licensed characters | Strong | SPEC §05, SVP2 |
| D14 | No text inside generated images (OCR check fails the scene) | Strong | SPEC §05, SVP2 |

## Companion

| # | Decision | Status | Source |
|---|---|---|---|
| C1 | Seven rules: only gets happier · never speaks words · asks nothing of the adult · steps aside when Baba speaks · celebrates her sending · nothing to lose or break · sleepy after ~15 min | Strong | P §4.9, SH #6 |
| C2 | Six presets: cat, parrot, sparrow, baby goat, rabbit, teddy. No dog, no human dolls, no photo-based pets | Leaning ("ask families before animating all six") | P §4.9, CI |
| C3 | One shared rig for all six; props and outfits in slots; app sends events only | Leaning | CI |
| C4 | Prototype in SVG with Claude Code, ship in Rive; Lottie as fallback | Leaning | CI, TS |
| C5 | Build stops after the preview (prompts 1–4) until fieldwork reports | Leaning | CI |
| C6 | Who picks the pet: the child at setup (or Baba as a gift?) | Open | CI |
| C7 | Is 15 min the right sleepiness point? | Open (a guess) | CI |

## Commercial

| # | Decision | Status | Source |
|---|---|---|---|
| M1 | Free: whole template library, all light activities, 1 generated video per family per week (shared) | Leaning | P §5.1 |
| M2 | Paid: up to 8 generated videos per month + early access to new stories | Leaning | P §5.1 |
| M3 | Shared weekly cap may starve her video back; option to reserve the free one for her | Open | P §5.1 |
| M4 | Price anchored to what families already pay monthly for tuition | Leaning | P §5.3 |
| M5 | Subscription vs one-off; price | Open | SPEC §10 |

## Technical

| # | Decision | Status | Source |
|---|---|---|---|
| T1 | App framework: **Flutter** (Rive has a Flutter runtime; one codebase for both sides) | Leaning (decided 2026-12-13) | Owner |
| T2 | Speech recognition model (Urdu/Punjabi code-mixed, child speech) | Open (test on real recordings) | TS |
| T3 | OCR, job queue, storage, sync backend | Open | TS |
| T4 | Offline-first both ends; write file before database row; IANA timezones (Pakistan has no DST) | Strong | SPEC §06 |
| T5 | Provider abstraction for every model call | Leaning | SPEC §06 |
| T6 | Per-family asset library to cut custom-video image cost | Leaning | SPEC §06 |
| T7 | Templates: hand-made or pipeline-generated with light review (the "content treadmill" question) | Open (the most consequential unknown) | P §4.8, SPEC §05 |
| T8 | Spend logged per family and per video from day one; approval gate before any paid call | Strong | SVP2 |
| T9 | Never retry a 4xx from Gemini / ElevenLabs | Strong | SVP2, reference LESSONS |
| T10 | Visual style: family.co-inspired (Figtree + Inter, warm neutrals, two-tone flat illustrations). Urdu script Naskh vs Nastaliq undecided | Open (draft v1; final UI still to be designed) | design-system.md |

## Research / FYP

| # | Decision | Status | Source |
|---|---|---|---|
| R1 | Fieldwork before code: 5 families in Faisalabad, fathers on leave | Strong | P §7, SH |
| R2 | Self-completion questionnaires vs interviewer visits | Open (recorded disagreement) | P §7.4, SH |
| R3 | Send finished videos vs watch him narrate live | Open (recorded disagreement) | P §7.4, SH |
| R4 | Translate questionnaires into Urdu before use | Strong | SH |
| R5 | FYP research contribution: wordless narratable sequences + visuals from spontaneous speech; Hawvermale (2020) for evaluation | Leaning | SH, P §4.8 |
| R6 | Fallback ideas if fieldwork kills this: child Arabic/Quran makhraj coach; cross-border eldercare capture layer | Noted | SH |

---

## Change log

Add a line whenever a decision changes. Newest first.

| Date | Change | Why |
|---|---|---|
| 2026-12-13 | Design system draft v1 (`docs/design/design-system.md`), styled after the family.co hero. A starting point; the final UI will replace it | Owner liked family.co's fonts, colours and illustrations |
| 2026-12-13 | T1: app framework set to Flutter | Owner's choice; Rive Flutter runtime available |
| 2026-12-13 | Story Video Pipeline v2 proposes AI narration as default (see Conflict 1) | Not yet reconciled with proposal §4.6 |
| 2026-12-13 | Folder reorganised; this log created from the existing docs | Project start |
| 2026-10-11 | v3.0: feature set in tiers, companion added | See proposal App. C |
| 2026-08-13 | v2.0: narrate animated templates instead of reading books | See proposal §1.2 |
