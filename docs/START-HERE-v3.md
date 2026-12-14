# START HERE — Reaching Home

*Handoff note, version 3.0, 11 October 2026. Written so this project can be picked up cold.*

---

## The project in four lines

Migrant fathers in the Gulf can't be fathers over WhatsApp — a video call with a small child
collapses in ninety seconds. Build the asynchronous version, and give him something to *do*: he
picks a short animated story and tells it himself in his own voice, she watches it whenever she
likes, and she can send one back about her day. A small animated companion lives on her screen,
carries everything he sends, and keeps her company between his messages.

**Status: unvalidated. Zero families interviewed. Nothing built.**

---

## What changed in v3.0

Two things: the feature set is now laid out in tiers, and the companion was added.

### The feature set (Proposal §4.3)

| Tier | Feature | Flow | His time |
|---|---|---|---|
| **Anchor** | Narrated story — picks a wordless story, watches once, narrates scene by scene | B, C | 10–12 min |
| Light | Daily question — he asks in his voice, she answers in hers | I | ~30 sec each end |
| Light | Shared canvas — one drawing both add to over days, replayable stroke by stroke with voices | J | a few min |
| Light | Puzzle from his photo — 6, 12 or 24 pieces; photo and his voice note revealed when solved | K | ~1 min |
| Light | Colour what Baba drew — he sketches an outline, she colours it and sends it back | L | a few min |
| Light | Quick fact — 30-second fact or memory, delivered in her morning | M | ~30 sec |
| Light | Daily task — playful task from a list ("find something round"); do it or skip it, no tracking | M | ~10 sec |
| **Generated, capped** | Custom video of his day — up to 3 min of his real voice, pictures generated under it; he approves before sending | D | up to 3 min |
| **Generated, capped** | Her video back — her real voice, pictures generated; an adult approves before sending | F | — |

Generated videos share **one free per family per week; 8 a month on the paid tier.** Everything else
is free. The archive, the countdown and the companion are always there underneath.

**Two things to watch, written into the proposal:** the set is mostly father-started (only her video
back starts with her — cheapest fix is letting the daily question run both ways), and the shared cap
means a week he uses the free video on his day is a week she can't send one.

### The companion

**The companion**: a preset animated friend (cat, parrot, sparrow,
baby goat, rabbit or teddy bear) that lives permanently on the child's side of the app. It is not
a feature of its own; it is the face of the app.

- **Messenger.** When something from Baba arrives it is holding it and bouncing. She taps the
  companion to open it. That is the whole notification on her side.
- **Watches with her.** While his story plays it sits still beside the frame, then claps.
- **Carries her recordings to him**, and comes back with a star: delivered.
- **Holds the countdown**, in his voice, and sits on a home-screen widget.
- **Collects souvenirs** from every story he narrates; a shelf where tapping one replays that story.
- **Plays on its own** between messages: dress-up, ball, bubbles, kite, dance, drawing it, a photo
  booth, hide and seek, a tree that flowers the day Baba comes home, a window showing Baba's sky.

Full list of 41 behaviours: Proposal v3, Appendix E. Section 4.9 has the reasoning, the roster and
the rules. **How it will be built is deliberately left to a separate implementation document.**

Where the idea came from: Pawchi, an iOS self-care pet app. Kept the personal character and the
ambient home-screen presence. Dropped everything that runs on obligation — decaying stats, chat with
the pet, streaks, credits.

---

## What changed in v2.0 (from v1.0)

The mechanic changed. v1.0 had him **reading a bedtime story from a book**. He now **narrates an
animated template** — he picks a story, watches it, replays it with only music and sound effects,
and tells it himself. Nothing is read. The child can reverse the loop: she talks about her day and
her recording drives a short animated video he watches after his shift.

| | |
|---|---|
| **Removed** | Quran sabaq feature · bedside hardware device · posted SD cards · reading aloud as the core action |
| **Deferred** | Homework help — still a real gap, no longer a designed feature. Do not describe it to families |
| **Added** | Animated template library · child-to-father videos · free and paid tiers · age range fixed at 4–12 |
| **Unchanged** | The evidence base, the precedents, the "United Through Taking a Shower" insight, and the fact that none of this has been tested on a single family |

---

## Files, and which ones matter

| File | What it is | Keep? |
|---|---|---|
| `Reaching-Home-Brief-v2.docx` | 8pp brief — for collaborators. **Current** | ✅ Primary |
| `Reaching-Home-Feature-Catalogue.docx` | 34 features across six sections, plus what's excluded. The menu, not the plan | ✅ Primary |
| `Questionnaire-1-Father.docx` | 40 questions, self-completion, for the father | ✅ Primary |
| `Questionnaire-2-Home.docx` | 26 questions, self-completion, for the adult at home + child | ✅ Primary |
| `Family-Conversation-Record-v2.docx` | Interviewer-completed field form, two parts. Use if you ever switch back to visiting | Archive |
| `Family-Conversation-Record.docx` | v1.0 field form | Archive |
| `Reaching-Home-Feature-Map.md` | v1.0 feature tiers. **Superseded by the catalogue — delete it** | ❌ Retire |
| `Reaching-Home-Proposal-v3.docx` | Full proposal — v2.0 product plus the companion (§4.9, Appendix E). **Current** | ✅ Primary |
| `Reaching-Home-Proposal-v2.docx` | Previous proposal, before the companion | Archive |
| Story Video Pipeline (Claude doc) | How templates and generated videos get built, adapted from the Mall pipeline | ✅ Primary |
| Companion Implementation (Claude doc) | How the companion gets built: rig, events, runtime, Claude Code prompts | ✅ Primary |
| `Reaching-Home-Proposal.docx` | 17pp full proposal — **describes the v1.0 product** | ❌ Retire |
| `idea-transnational-parenting.md` | Original working doc. Only file with the full voice-cloning rejection (since reversed for the father's own voice, 2026-12-14) and funding analysis | ✅ Keep |

**Download all of these before deleting the chat.** They are not stored anywhere else.

---

## Decisions that are settled — don't reopen without new evidence

### 1. The voice rule (changed 2026-12-14)

**Changed by the owner on 14 December 2026.** The father may now opt in to a **clone of his own
voice**, which reads a story's script on nights he cannot narrate. He hears it before sending, can
redo any scene for real, and can switch it off or delete it. The child's voice, and everyone
else's, is still never cloned or synthesised. The limits (father only, approved story scripts only,
labelled, deleted with his account) are in proposal §4.6 and `DECISIONS.md` D15–D17.

The original rule, kept below because its three reasons are what those limits answer:

Generated pictures, music, sound effects, scene direction and story text are all fine. **Voices are
not** — not the father's, not the child's, not "cleaned up," not "smoothed." The reasons:

- The effort **is** the gift. A synthetic archive records nothing.
- Her mispronunciations and his tiredness are the payload. He is not short of clean narration; he
  is short of *her*.
- **It builds the perfect target for an existing scam.** The canonical script in the region is
  *"Dad, I've been arrested in Dubai."* India is the worst-hit country on earth: 47% of adults have
  been scammed by voice cloning or know someone who has. A database of voice models of migrant
  workers **and their children**, indexed by family, is exactly the asset those scammers are trying
  to assemble.

A technical collaborator *will* propose this, framed reasonably. It came up twice in one afternoon
during the v2.0 rework.

### 2. Also rejected

Discipline by proxy · shared calendars · family group feeds · streaks or counters she can break ·
read receipts shown to him · any social or public layer · manually-entered growth trackers (derive
the growth record from what's already captured, or don't have one).

### 3. Notifications go to him, never to her

The moment she gets a reminder saying she hasn't played his story, the product has become a chore
with a guilt mechanic attached, aimed at the one person it promised not to burden.

### 4. Templates are wordless

No on-screen text in any template. He narrates what he sees. This is what retires the literacy
risk that dominated v1.0, and it's a decision that's cheap now and expensive later.

### 5. Watch the who-starts balance

Every feature has a side that initiates. Features where **he** starts make him the giver and her
the receiver — which is the exact relationship the product exists to repair, so a build made only
of those quietly reinforces the distance. The catalogue marks this per feature. A healthy build has
plenty of rows where she starts: the tour, her radio show, interviewing him, teaching him a word,
reading to him. **If the first release is all father-initiated, that is a design failure even if
every individual feature is good.**

### 6. The companion's seven rules

Decided with the companion in v3.0. Same status as the rules above.

1. **It only ever gets happier.** No hunger, needs or stats that drop. With nothing new for two
   weeks, it plays contentedly. A companion that waits forlornly puts his absence on display daily.
2. **It never speaks words.** Non-verbal sounds only. A talking companion is a generated voice and
   competes with Baba. His is the only voice that speaks in the app, and his voice clone is never
   used for the companion.
3. **It asks nothing of the adult at home.** No reminders, no feeding, no tasks.
4. **It steps aside when Baba speaks.** Still and quiet while his story plays.
5. **It celebrates her sending as much as her receiving.**
6. **Nothing she can lose or break.** No streaks, coins, levels, unlocks or "Baba hasn't watched yet."
7. **It gets sleepy after about fifteen minutes of play** and ends the session itself. A mother who
   sees the app swallow her child's afternoon stops opening it.

Also settled: **presets only** (no companion made from a family's photo — cost, privacy, branded-toy
copyright), **no dog** in the roster (many households consider dogs unclean), **no human-like
dolls** (a stand-in person competes with Baba).

---

## Things that exist only in the chat, not in the documents

### The four tests every feature must pass

Survives asynchrony · costs the adult at home nothing but a press · accumulates · **works if he
cannot read**. The fourth was added during the v2.0 rework and it reordered the whole feature set.

### The pricing shape

Free: template library (growing), all six lighter activities, and one generated video per family
per week, shared between his day and her video back. Paid: up to 8 generated videos a month, early
access to new templates. Charge for the costed thing,
not the addictive thing. Two exposures: custom generation is unbounded cost against a fixed price
(hence the cap), and **the payer and the beneficiary are in different countries** — he pays, she
experiences the value.

**The only honest price anchor is what families already pay monthly for tuition.** What anyone says
they'd pay is worthless. Question 10 on the father's questionnaire captures the tuition number.

### The burden question — which costs never stop

Cheap forever: the core loop, archive, countdown, audio cleanup, templates once made.
**Cost that never stops: new templates.** A free library that must keep growing to stay attractive
is a content treadmill, and content treadmills are what kill small teams. It doesn't show up as a
burden in month one; it shows up in month nine when you're a studio instead of a product company.
**The decision that settles it:** is a template something you hand-make, or something the pipeline
generates from a story text with light review? Same feature either way — completely different
company in year two.

### The two fallback ideas, if fieldwork kills this

**a) Child Arabic/Quran reading coach.** Every Qaida app plays audio *at* the child; none listens.
Tarteel matches whole words, which can't catch the actual beginner error — right word, wrong
articulation point (ص→س، ط→ت، ض→د، ظ→ز). Parents already pay tutors monthly for exactly this
feedback loop. Collecting a labelled dataset of Pakistani children's makhraj errors is a real,
citable research contribution, and no benchmark exists.

**b) Cross-border eldercare capture layer.** Same shape: one adult child abroad, forwarding
WhatsApp voice notes and photographed prescriptions into a void. Indian incumbents (Samarth,
Anvayaa, Care247) are *service* companies — nobody owns the capture layer.

### The FYP tension — partially resolved

v1.0's problem was that this was a strong product bet and a weak research bet. The v2.0 mechanic
improves that: **generating narratable wordless visual sequences, and generating visuals from
unstructured spontaneous speech**, are real technical questions with real evaluation shapes. The
Hawvermale (2020) UNT thesis still provides a ready-made evaluation methodology for the outcome
side. This is no longer obviously the weaker FYP bet, but it hasn't been argued through properly.

### Why conventional market research says "no gap here"

Scored against a review-mining framework this gets ~6/10 — brilliant on pain evidence (9/10),
near-zero on customer feedback (2/10), because **there is no review corpus.** Nobody leaves a
one-star review about a product that has never existed. That blindness is why the gap is still open
after two decades.

---

## The open risks, in order of what would kill this fastest

1. **Q2 — do the calls already work?** If Gulf–Pakistani calls with young children are fine, the
   premise collapses. Ask before anything else.
2. **Q3 — will he actually narrate?** *This is the new load-bearing assumption and it has never
   been observed.* Wanting to and doing it are different things in a shared room after a twelve-hour
   shift. The project owner's position is that he certainly will; that position is untested.
3. **Q1 — will she open it?** v1.0 had a hardware fallback for this. Going app-only removed it.
   Deliberate bet, not an oversight — but there is now no second move.
4. **Q4 — can the pipeline handle spontaneous child speech?** Half-sentences, backtracking, three
   elephants and one giraffe. Test with a real recording before promising the feature.
5. **Q5 — who is actually holding the phone?** Mother, grandmother, older sibling, uncle. Each
   changes the design.
6. **Q6 — does the animation deepen his voice or drown it?**
7. **Q7 — how many templates before a child stops asking?**
8. **Q8 — does the 4–12 band hold?**
9. **Q9 — does the companion draw her toward Baba or away from him?** *New in v3.0.* If she plays
   with it and skips his stories, it is drowning his voice — Q6 in a new form. The fallback is to
   cut it back to messenger and watching-together only. It may equally turn out to be the best
   answer to Q1, since the widget tells the child something arrived without pinging the adult.

---

## Two disagreements, recorded honestly

The project owner and the assistant did not agree on these. Both positions are here so a new
collaborator can judge for themselves.

**Self-completion vs. interviewer-completed.** The questionnaires are self-completion at the
owner's direction. The argument against: five families is a *qualitative* sample, so its whole value
is depth — the exact words, the pause, the thing said while you're putting your shoes on. A form
gives shallow data from a sample too small to be shallow with. Fifty families and a form is a real
study; five families and a form is the worst of both. **If the returned forms come back thin, this
is why, and the fix is to visit.**

**Testing the narration live.** The plan is to send families finished videos and collect their
opinion. The argument against: showing a man a finished video answers *does he like it* — and
everyone likes a video made for their child. Watching him decide whether to speak over a template
answers *will he do this*, which is Q3, which is the assumption everything now rests on. Section F
of the father's questionnaire preserves a weak version (he does it himself and self-reports).
**Question 32 — "if you did not try it, what stopped you" — is the most important question in either
document.** A stack of blank Section Fs is a finding.

---

## What to do next — in order

1. **Translate both questionnaires into Urdu.** Do not rely on bilingual comprehension; answers in
   a second language come back shorter and flatter.
2. **Get them to five families in Faisalabad** — fathers are home on leave, which is the one week
   in the year both sides are reachable in the same city.
3. **If you rebuild them as a Google Form, lock the section order.** The idea is not revealed until
   Section E (father) and Section D (home). A form makes it trivial to scroll ahead, and everything
   answered after reading the pitch is contaminated.
4. **Email the Sociology department, GC University Faisalabad.** Farooq & Javed (2009) studied this
   exact population in this exact district. Ask for a conversation and an introduction.
5. **Read the Hawvermale (2020) UNT thesis** — free at digital.library.unt.edu.
6. **Decide the age band.** The catalogue exposes the problem: hide-and-seek is 4–8, the photo
   puzzle is 7–12, interviewing him is 8–12. Nothing in the games section serves the whole 4–12
   range. Either narrow the band or accept you are building two modes.
7. **Weeks 2–3:** send back one father-narrated template and one child-generated video made from a
   real recording. Then leave them alone with it. If a companion preview exists by then, watch
   whether the child reaches for the companion or for Baba's story (Q9).

No further building until at least five families have responded. A companion *preview* — one
character, a few reactions, enough to show a child — is the one reasonable exception, because it
is a fieldwork prop. Stop there.

**The only metric that matters in week four:** did the child ask for it unprompted, and did the
adult at home keep playing it without being reminded?

---

## Assets that already exist

A working Claude → Remotion pipeline, with Gemini for images and ElevenLabs for reference audio,
has produced a VOX-style animated children's explainer (the water cycle). **This proves the
template pipeline is feasible.** Note that the ElevenLabs track was a stand-in to show what a good
narration sounds like — it is not the product, and a stock narrator never ships to a family (the
only generated voice allowed is the father's own clone; see rule 1).

Open question on that: showing a father a polished AI narration before he records may set a bar he
feels he can't meet. Consider priming him with the music-only pass instead, so the last thing in
his ear before he speaks isn't a professional performance.

---

## To resume in a new chat

Memory is off, so a new conversation starts with nothing. Upload `Reaching-Home-Brief-v2.docx` and
this file (and `Reaching-Home-Proposal-v3.docx` if the companion matters to the conversation), then
say something like:

> *"I'm building this. Here's the brief and my handoff notes. I've now heard back from [N]
> families — here's what they said. Help me work out what it means."*

That's enough to get straight back to work.
