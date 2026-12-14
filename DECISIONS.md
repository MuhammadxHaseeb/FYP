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

### 1. Generated (AI) voice: which one, if any, narrates a story?

**Partly settled on 2026-12-14 by D15:** the father's *own* voice clone may narrate a story. The
blanket ban ("no generated human voice ever", v3.0) is gone. What is still open is the **stock AI
narrator** that Story Video Pipeline v2 makes the default.

| Earlier docs (Aug–Oct) | Story Video Pipeline v2 (Dec 13) | Now (D15, Dec 14) |
|---|---|---|
| No generated human voice at either end | Every story ships as `full.mp4` **with a stock AI narrator and captions**; a parent *may* re-record | His own clone may narrate; never the child's voice, never anyone else's |
| Templates are wordless, with no on-screen text (P §4.1, SH #4) | Captions on the AI-voiced video | Wordless on screen; each template gains an Urdu script per scene for the clone to read |
| The father's narration *is* the product (P §4.7) | The father's voice is optional | His voice, real or cloned, is still the product. A stock narrator in his place is not allowed (P §4.7) |
| The phone plays scene images plus a manifest, with no server render (TS) | A finished mp4 per story | Unchanged: still open |

**Decision still needed:** whether a stock AI narrator ships at all. Options: (a) none: the
story is narrated by him, for real or by his clone; (b) stock narrator for the father's
*preview* only (B.3), never sent to the child; (c) SVP2 as written. D15 makes (a) workable,
because the clone removes most of the time cost that SVP2's stock narrator was solving.

### 2. Story preview before he records

SPEC B.3 says to use a plain **human** reference narration, never synthetic. SH ("Assets") says
to consider priming him with the **music-only** pass instead. SVP2 uses the **AI** narration as
the default. A new option since D15: preview the story read by **his own clone**, which shows
him what it will sound like without setting a professional bar. Status: **Open**.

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
| D7 | Not building: cloning anyone's voice but the father's (never the child's), discipline by proxy, shared calendars, family feeds, streaks, read receipts to him, social layer, manual growth tracker | Strong (voice part changed 2026-12-14, see D15) | P §4.7 |
| D8 | Removed in v2: Quran sabaq, bedside device, posted SD cards. Homework help deferred | Leaning (sabaq "most want revisited") | P App. C |
| D9 | Pairing by 6-character family code; no accounts or passwords | Leaning | SPEC A.4, H.4 |
| D10 | Daily task: playful, skippable, never tracked | Strong | SPEC M.3 |
| D11 | Every generated video is approved by an adult before delivery | Strong | P §4.3, SPEC D.4/F.4 |
| D12 | Real voices are never altered beyond denoise / normalise / encode | Strong | SVP2, P §4.6 |
| D13 | Public-domain or original stories only; no licensed characters | Strong | SPEC §05, SVP2 |
| D14 | No text inside generated images (OCR check fails the scene) | Strong | SPEC §05, SVP2 |
| D15 | **Father's voice clone.** He may opt in at setup (short sample, consent in his own voice). On nights he can't narrate, his clone reads the story's script. He hears it before sending, can redo any scene for real, can switch it off or delete it | Leaning (decided 2026-12-14) | Owner, P §4.6 |
| D16 | Clone limits: father only; story scripts from the library only (no free text, messages, countdown or companion lines); he approves every clone-narrated story; labelled for both adults; his stored sample, voice model and `voice_id` deleted together with his account; separate voice-consent screen at account creation; no audio of the child is ever used to make a voice | Strong | P §4.6 |
| D17 | Open around the clone: Urdu/Punjabi quality; does the child value it the same (Q10); cost and which tier pays; whether the child is told; keepsake exports of clone-narrated stories | Open | P §4.6, Q10 |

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
| T11 | Voice cloning provider: ElevenLabs Instant Voice Cloning (about 1–3 min sample, one `voice_id` per father, reused for every story). Called only from the server; the key never reaches the app. Professional Voice Cloning (30+ min of audio) is too much to ask of fathers | Leaning (test on the owner's voice in Urdu first) | Owner |
| T12 | Voice clone scaling: Starter (10 slots, 65 clone adds/edits a month) for the FYP, one permanent clone per father. Rotating clones does not scale. Thousands of fathers need ElevenLabs Enterprise, a provider that takes the sample per request, or a self-hosted model. Every father's original sample is kept, encrypted, server-only, so we can switch without anyone recording again | Leaning | Owner, SVP2 "Scaling the voice clone" |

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
| 2026-12-14 | T12 added: voice clone scaling plan (Starter for the FYP; Enterprise, a per-request provider or self-hosting for thousands). Father's sample now kept encrypted as the master copy instead of deleted after cloning. D16 extended with consent screen | ElevenLabs caps both clone slots (10 on Starter) and clone adds per month (65 on Starter) |
| 2026-12-14 | Voice rule changed: the father may opt in to a clone of his own voice to narrate stories (D15, D16, D17, T11). D7 narrowed. Conflict 1 partly settled. Proposal §4.6, §4.7, Q10 and the other docs updated | Owner's decision, to save fathers time. Lowers risk Q3 ("will he narrate more than once?") |
| 2026-12-13 | Design system draft v1 (`docs/design/design-system.md`), styled after the family.co hero. A starting point; the final UI will replace it | Owner liked family.co's fonts, colours and illustrations |
| 2026-12-13 | T1: app framework set to Flutter | Owner's choice; Rive Flutter runtime available |
| 2026-12-13 | Story Video Pipeline v2 proposes AI narration as default (see Conflict 1) | Not yet reconciled with proposal §4.6 |
| 2026-12-13 | Folder reorganised; this log created from the existing docs | Project start |
| 2026-10-11 | v3.0: feature set in tiers, companion added | See proposal App. C |
| 2026-08-13 | v2.0: narrate animated templates instead of reading books | See proposal §1.2 |
