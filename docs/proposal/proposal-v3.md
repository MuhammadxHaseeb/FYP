<!-- Converted from ../_originals/proposal-v3.docx. This Markdown is the working copy; the .docx is the as-received snapshot. -->

**REACHING HOME

Proposal**

A product proposal for migrant workers separated from their children

Version 3.0  ·  11 October 2026  ·  audience: people considering working on this

> **Scope note.** Version 1.0 deliberately excluded commercial questions. This version includes them — §5 covers the free and paid tiers — because the product now has a cost that scales with usage, and a feature set that cannot be designed without knowing which side of the paywall each item sits on.
>
> **Version 3.0** sets out the feature set as one anchor, six lighter activities and one capped generated-video feature (§4.3), and adds the companion (§4.9 and Appendix E). How each is built is left to separate implementation documents.
>
> Each section carries a status tag so you know where your input actually changes something:
>
> —   **Settled** — decided, with reasoning. Reopen only with new evidence.
>
> —   **Open** — genuinely undecided. Your view matters here.
>
> —   **Needs input** — blocked on someone with knowledge I don’t have.

## Contents

**1.  Summary**

1.1 What it is   ·   1.2 What changed since version 1.0   ·   1.3 Who it’s for

1.4 Why it matters   ·   1.5 Confident, and not settled   ·   1.6 What working on this involves

**2.  The Problem**

2.1 The user, defined precisely   ·   2.2 What happens today   ·   2.3 Evidence of harm

2.4 What they use now, and the three reasons it isn’t enough

**3.  Why This Gap Is Still Open**

3.1 United Through Reading   ·   3.2 Storybook Dads   ·   3.3 What both prove and teach

3.4 The population nobody has served   ·   3.5 Why the gap has stayed open

**4.  The Product**

4.1 The core loop   ·   4.2 The four tests   ·   4.3 The feature set   ·   4.4 The wider catalogue

4.5 The design constraint   ·   4.6 The voice rule   ·   4.7 Not building   ·   4.8 Technical shape   ·   4.9 The companion

**5.  Commercial**

5.1 Free and paid   ·   5.2 Two exposures   ·   5.3 The only honest price anchor

**6.  Risks and Open Questions**

6.1 The single biggest risk   ·   6.2 Open questions   ·   6.3 What would kill this   ·   6.4 Least confident

**7.  How We’d Find Out**

7.1 The instruments   ·   7.2 The plan   ·   7.3 What each result means   ·   7.4 Two recorded disagreements

**8.  What I’d Want You to Own

Appendix A — Evidence summary

Appendix B — Feature catalogue scored against §4.2

Appendix C — Change log (1.0 → 2.0 → 3.0)

Appendix D — Bibliography

Appendix E — The companion: full feature list**

# 1.  Summary

## 1.1  What it is

An asynchronous product that lets a father working abroad do something with his young child at home, instead of staring at her through a video call she disengages from after ninety seconds.

He opens the app when his shift ends and picks a short animated story. He watches it once. Then he plays it again with only its music and sound effects, and tells the story himself — out loud, in his own words, in Urdu or Punjabi. **His voice becomes the story.** It arrives at home, and she watches it whenever she likes, as many times as she likes.

She can send one back. She talks about her day — the zoo, school, an argument with her brother — and her recording drives a short animated film he watches at eleven at night in a labour camp. Her voice is the soundtrack; only the pictures are generated.

Nothing requires both of them to be awake at once, and everything either of them records is kept.

**New in version 3.0: the companion.** A small animated friend lives on the child’s screen. It carries everything Baba sends, sits with her while she watches, and gives her something to do between messages. It never needs anything, never speaks and never gets sad. See §4.9.

**The feature set in version 3.0.** One anchor: the narrated story. Six lighter activities that take him seconds to a few minutes: a daily question, a shared canvas, a puzzle from his photo, colour what Baba drew, a quick fact and a daily task. One generated-video feature, capped: his day, or her day back to him. See §4.3.

## 1.2  What changed since version 1.0

**Status: Settled. The mechanic changed after a full design review; the problem and evidence did not.**

Version 1.0 had the father recording himself reading a bedtime story from a book. Three problems killed that loop.

—   **A blank record button is intimidating.** It asks a tired man to invent something, which is the same reason people abandon journalling apps.

—   **It required books.** Shipping picture books into labour camps is a supply chain, not a feature.

—   **It required reading.** A significant share of this workforce has limited formal schooling, which made literacy a premise-level risk (v1.0 §6.2, Q6).

Narrating a wordless animation solves all three at once. He chooses rather than invents; the story lives in the app; and nothing on screen is text.

|  | **Change** |
|---|---|
| Removed | The Quran sabaq feature · the bedside hardware device · posted SD cards · reading aloud as the core action · §5 of v1.0 (delivery mechanism comparison) in its entirety |
| Deferred | Homework help. Still a real gap in the evidence, no longer a designed feature. Do not describe it to families until it has a shape |
| Added | The animated template library · child-to-father videos · a free and paid tier · a hard rule on generated voices · an explicit 4–12 age band |
| Unchanged | The problem, the evidence base, both precedents, the "United Through Taking a Shower" insight, and the fact that not one family has been consulted |

A full change log is at Appendix C.

Version 3.0 changes none of the above. It sets out the feature set as one anchor, six lighter activities and one capped generated-video feature (§4.3), adds the companion module (§4.9) and one new open question (Q9). The change from 2.0 to 3.0 is also logged in Appendix C.

## 1.3  Who it’s for

Pakistani and wider South Asian labour migrants in the Gulf — Saudi Arabia, UAE, Qatar, Oman — on multi-year contracts, with children aged roughly four to twelve living at home with their mother or grandparents.

**The 4–12 band is wide and that is now a known problem.** A four-year-old and a twelve-year-old want different things: hide-and-seek in a photo is a 4–8 feature, a jigsaw cut from his photograph is 7–12, recording an interview with him is 8–12. Nothing in the games section of the catalogue serves the whole range. Either the band narrows or the app has two modes, and that decision should be made before the first release rather than discovered in it.

Secondary cohort: South Asian diaspora in the UK, Italy and North America with the same separation. Treat as unverified — it was included because it seemed useful, not because it was researched.

Adjacent populations with an identical shape, relevant as expansion and not as launch: seafarers, long-haul drivers, military deployments, fly-in-fly-out mining workers.

## 1.4  Why it matters

A systematic review of 111 observational studies found children with migrant parents at higher risk of anxiety, depression, suicidal ideation, substance abuse and conduct disorder than children with non-migrant parents. This is a measured harm, not a soft complaint.

Two organisations have run recorded parental audio across enforced separation for 37 and 23 years respectively, across millions of families, with published outcome data. Neither has ever served labour migrants, who are by a wide margin the largest of the three separated populations.

## 1.5  What we’re confident about, and what isn’t settled

### Confident

—   The harm is real and measured. (§2.3)

—   The mechanic works. Two long-running programmes with outcome data. (§3)

—   Nobody has done it for this population. (§3.4)

—   Video calls specifically fail young children. Documented. (§2.4)

—   The generation pipeline is feasible. A working Claude → Remotion prototype exists. (§4.8)

### Not settled

—   Whether the father will actually narrate, more than once. (§6.2, Q3)

—   Whether the adult at home will reliably open it, now that the hardware fallback is gone. (§6.1)

—   Whether the pipeline can handle spontaneous child speech. (§6.2, Q4)

—   Whether the video-call disengagement finding holds for these specific families. (§6.2, Q2)

—   Whether the companion draws the child toward Baba or away from him. (§6.2, Q9)

**We have spoken to zero families.** Everything in the second list is answerable in a week of fieldwork and none of it is answerable by more reading. See §7.

## 1.6  What working on this would involve

A template pipeline that turns a story into a wordless animated sequence a non-expert adult can narrate. A generation pipeline that turns unstructured spontaneous speech into matching visuals. An Urdu and Punjabi audio pipeline. Scheduling that is correct across time zones. Offline-first sync on low-end Android. A child-facing interface for someone who may not read. Plus fieldwork with real families in Faisalabad.

The difficulty is in the constraints — bad networks, cheap phones, two languages, users at both ends who may not read comfortably, and a design problem where the person who has to open the app is not the person who wants the product.

# 2.  The Problem

**Status: Settled. The evidence base here is strong and I don’t expect it to change. Unchanged from version 1.0.**

## 2.1  The user, defined precisely

Not “migrants.” Specifically:

—   Male, typically 25–45, working a manual or semi-skilled job in the Gulf

—   On a contract of one to three years, often without leave in between

—   Working long shifts, frequently sharing accommodation, on a cheap Android phone

—   Has one or more children aged roughly 4–12 at home in Pakistan

—   The children live with their mother, or with grandparents

—   He is the household’s income, and defines himself substantially by that

The secondary user — and this matters more than it sounds — is **the adult at home holding the phone.** She is not the buyer, not the beneficiary, and has no obvious reason to cooperate. §4.5 is entirely about her.

## 2.2  What happens today

He calls home on WhatsApp or IMO. The call goes to his wife. At some point the phone is handed to the child for a minute or two. He asks how school was. She says fine. She hands the phone back. This repeats for one to three years.

He misses birthdays, Eid, first days of school, and every illness. When he returns, the child is shy with him.

## 2.3  Evidence of harm

**Fellmeth et al. (2018)** — systematic review of 111 observational studies. Children with migrant parents show elevated risk of anxiety, depression, suicidal ideation, substance abuse and conduct disorder relative to children with non-migrant parents.

**Phenomenological study of 30 Pakistani migrant fathers** in Bergamo and Naples, Italy. Six themes emerged, and they read like a product specification: emotional pain of physical separation; helplessness during family illness or crisis; emotional impact on special occasions; fear of weakening family bonds; guilt, stress and identity conflict; coping through faith.

Two findings we build directly on. First, the fathering role is now exercised through digital caregiving — the phone is the fathering, which means improving the phone is improving the fathering. Second, children struggle to bond with or recognise the authority of an absent father after years apart, and fathers report feeling rejected.

**Farooq & Javed (2009), GC University Faisalabad** — 300 respondents across eight villages in Faisalabad district. Children reported loneliness and **lack of guidance** in the father’s absence. Note the second word: he hasn’t only stopped being present, he has stopped being useful.

This study was conducted in our own city, at a local university. It remains the single most actionable item in this document — see §7.2.

## 2.4  What they use now, and the three reasons it isn’t enough

WhatsApp is free, installed, universal and works. Any honest proposal has to explain what it structurally cannot do.

**1. It provides a channel, not an activity.** You can talk to a five-year-old on a video call. You cannot do anything with them. With nothing to share, the call collapses. This is documented — there is a published paper whose headline finding is that small children disengage from video calls with migrant parents.

**2. Nothing persists.** A call ends and leaves no trace. After three years there is no record of the father’s voice — nothing the child can return to, and nothing accumulating in his absence.

**3. Synchronicity is the wrong shape.** A twelve-hour shift in Riyadh and a school day in Punjab barely overlap. And the highest-pain moments in the research — illness, birthdays, Eid — are precisely the ones you cannot schedule a call around.

**There is a fourth reason, and it is the one version 2.0 is built on.** WhatsApp has no memory of an activity in progress. It cannot hold state between turns. A story half-told, a drawing half-finished, a puzzle half-solved — none of these can exist in a messaging app, because every exchange starts from nothing. That is the structural gap.

**This is not a better video call. It is asynchronous, activity-shaped, and it accumulates.**

# 3.  Why This Gap Is Still Open

**Status: Settled. Prior art is well documented and the gap is clear. Unchanged from version 1.0.**

## 3.1  Prior art — United Through Reading (US, military, since 1989)

Founded by Betty Mohlenbrock, a military spouse and reading specialist, who took a video camera and children’s books to a San Diego naval base in 1989 to record sailors reading for their children.

—   3.3 million military family members served

—   300 fixed recording stations across US bases, plus mobile vans

—   Runs a free app. Anyone joining this project should download and use it in week one.

Three details worth more than the rest:

—   **On Navy and Coast Guard ships, recordings go onto SD cards and are mailed home.** They arrived at physical, offline delivery independently, for the same reasons we considered it.

—   **One military spouse still keeps 32 mini-disks** her husband made while deployed. The archive is the asset — confirmed by a real family, not theorised.

—   **The insight the whole product should be built around.** A father whose wife was deployed calls the programme “United Through Taking a Shower” — he tells the children mummy is going to read them a story, then runs off and does the dishes.

> This resolves our biggest risk. The adult at home is not doing us a favour by opening the app. **She is getting ten minutes to herself.** Every notification, every message and the entire positioning should be built around her benefit, not his.

There is a free academic evaluation: **Hawvermale (2020)**, a UNT master’s thesis measuring effects on the child’s reading, child behaviour, and stress levels for both the deployed member and the caregiver at home. It provides a ready-made evaluation methodology if this becomes an academic project.

## 3.2  Prior art — Storybook Dads (UK, prisons, since 2003)

—   100 prisons across England and Wales

—   80,000+ stories recorded; 13,000 parents and children served in 2023

—   98% of families say the recording improved the parent–child relationship

—   96% of participants said it made them feel better about themselves as a parent — which maps directly onto theme 5 of the Pakistani fathers study

**Operational lesson:** they don’t just record. Software removes errors and background noise, then adds music and sound effects, with most editing done by trained prisoners. A tired, self-conscious man stumbling through one take is not the same product as an edited version with atmosphere. This remains our cheapest high-value feature and it applies unchanged to narration over animation.

**Their caveat, worth taking seriously:** an evaluation found methodological flaws — impact assessment relies on the child’s feedback arriving via the caregiver at home, who may not have a positive relationship with the absent parent, and no quantitative measures were taken. If we evaluate this formally, design around exactly that trap.

## 3.3  What both prove, and what they teach

**Prove:** recorded parental audio across enforced separation measurably improves the relationship, sustains over decades, and works for children who have never met the technology. We are not inventing a mechanic. We are porting one.

**Teach:** (1) edit the recordings — noise removal, music, sound effects; (2) give the child something to look at while she listens; (3) position it to the adult at home as her ten minutes; (4) measure with the child, not only through the caregiver.

Lesson 2 is the one version 2.0 leans on hardest. UTR sends the book so the child can follow along. Our animation is that idea, made native to the medium and removed from the supply chain.

## 3.4  The population nobody has served

| **Separated population** | **Served since** | **By whom** |
|---|---|---|
| Military deployment | 1989 — 37 years | United Through Reading |
| Incarceration | 2003 — 23 years | Storybook Dads |
| Labour migration | Never | — |

Labour migrants are the largest of the three by a wide margin.

## 3.5  Why the gap has stayed open

Worth stating plainly, because “nobody has got round to it” is a bad reason to build.

—   **Both precedents grew from institutions, not markets.** UTR grew out of the US military through USO partnerships. Storybook Dads grew inside the prison service. Labour migration has no equivalent single institution with a welfare mandate and physical access to workers.

—   **The population is dispersed and hard to reach.** Soldiers are on bases. Prisoners are in prisons. Migrant workers are scattered across employers, camps and countries.

—   **Nobody complains about the absence of a thing they have never seen.** There is no review corpus for this. Scored against a conventional review-mining framework the idea rates around 6/10 — excellent on pain evidence, near-zero on customer feedback, because no customer feedback can exist. That blindness is exactly why the gap is still open after two decades.

# 4.  The Product

**Status: 4.1–4.2 settled. 4.3–4.4 open. 4.5 and 4.7 settled. 4.6 changed on 14 December 2026 (father’s voice clone). 4.8 open. 4.9 open, new in version 3.0.**

## 4.1  The core loop

**He picks a story. He watches it once so he knows what happens. He plays it again with only music and sound effects, and narrates it himself, scene by scene, redoing any scene he wants. He hears it back, and sends it. She watches it at home whenever she wants.**

**On nights he cannot narrate,** he can let his own voice clone read the story’s script instead (§4.6). He still hears it back before sending, and can replace any scene with his real voice.

Four properties make this work where a blank record button would not:

—   **He never has to invent anything.** Choosing is easier than creating, and the animation prompts him scene by scene. A blank recording screen is the reason journalling apps get abandoned in week two.

—   **Templates carry no on-screen text.** He narrates what he sees, so reading is never required of him. This is what retires the literacy risk that dominated version 1.0 — a decision that is cheap now and expensive later.

—   **Templates are made once and reused across every family.** His audio is layered over a cached video at playback rather than rendered per family, so the core loop has no per-night marginal cost. Preserve this property through every future design decision.

—   **The child can reverse it.** Her recording drives the visuals of a video for him, so she is a producer and not only a recipient. This is the half of the product that addresses the returning-stranger problem from her side.

Two supporting decisions that belong to the loop rather than to any feature: the animation is paced to his voice rather than the reverse, so he is never chasing a fixed timeline; and any narration assistance is audible — a line he hears and repeats — never a script he has to read.

## 4.2  The four tests every feature must pass

Apply before adding anything. Most candidates fail one of the four.

—   **Does it survive asynchrony?** If it needs both ends awake, it is dead on arrival.

—   **What does it cost the adult at home?** If she has to produce something regularly, it dies in week three.

—   **Does it accumulate?** Things that leave a residue compound. Things that evaporate don’t.

—   **Does it still work if he cannot read?** New in version 2.0. Anything requiring literacy serves half the market at most, and the feature set was originally designed before that constraint was known.

There is a fifth consideration that is not a pass/fail test but should be tracked across the whole build: who initiates. Features where he always starts make him the giver and her the receiver, which is the exact relationship the product exists to repair. A release made only of father-initiated features is a design failure even if every individual feature is good.

## 4.3  The feature set

Version 3.0 sets the product out in three tiers. One anchor carries the ritual; six lighter activities keep contact going on days he has no time for a story; one generated-video feature is the only thing with a running cost, and the only thing capped.

### The anchor

| **Feature** | **Flow** | **What happens** | **His time** | **Who starts** |
|---|---|---|---|---|
| Narrated story | B, C | He picks a wordless animated story, watches it once, then narrates it scene by scene in his own voice, or lets his voice clone read it (§4.6). She watches it whenever she likes. | 10–12 min (about 2 with his clone) | Father |

### Six lighter activities

| **Feature** | **Flow** | **What happens** | **His time** | **Who starts** |
|---|---|---|---|---|
| Daily question | I | He asks one question in his voice; she answers in hers. | ~30 sec | Father asks, she answers |
| Shared canvas | J | One persistent drawing they both add to over days, replayable stroke by stroke with their voices over it. | A few min | Either |
| Puzzle from his photo | K | He photographs something where he is; the app cuts it into 6, 12 or 24 pieces. She sees the photo and hears his voice note only after solving it. | ~1 min | Father |
| Colour what Baba drew | L | He sketches a black outline; she colours it in and sends it back. | A few min | Father draws, she finishes |
| Quick fact | M | He records a 30-second fact or memory, delivered to her in the morning. | ~30 sec | Father |
| Daily task | M | He picks a playful task from a suggested list (“find something round”). She can do it or skip it, with no tracking. | ~10 sec | Father picks, she does |

### Generated video — the only capped feature

| **Feature** | **Flow** | **What happens** | **His time** | **Who starts** |
|---|---|---|---|---|
| Custom video of his day | D | He talks for up to 3 minutes; generated pictures are set under his real voice. He approves it before it is sent. | Up to 3 min | Father |
| Her video back to him | F | She talks about her day; pictures are generated under her real voice. An adult approves it before it is sent. | — | Child |

Both share one free video per family per week; the paid tier allows 8 a month (§5.1). Nothing generated is sent without a person approving it first.

### Always there

Three foundations sit under every activity rather than beside them: **the archive** (everything either of them records, kept and replayable indefinitely, validated by the 32 mini-disks), **the countdown** (days until Baba comes home, spoken in his voice; handle the number going up when contracts are extended), and **the companion** (§4.9), which carries each activity to her.

Behind these: audio cleanup, offline capture on his side, correct scheduling across time zones, a growing template library, Urdu and Punjabi throughout, and pairing by family code with no accounts or passwords.

**Who starts, honestly.** Of the eight activities, only her video back to him starts with her, and it shares a weekly cap with his day. The shared canvas can start from either side; everything else starts with him. That is the imbalance §4.2 warns about. The cheapest fixes: let the daily question run both ways, so she can ask him one too, and keep a plain voice reply to anything he sends always free and uncapped.

## 4.4  The wider catalogue

**Status: Open. Nothing below §4.3 is committed.**

A separate document, Reaching Home — Feature Catalogue, lists 34 features across six sections with an age band and an initiating side for each. Summary of the sections:

| **Section** | **Contains** |
|---|---|
| A. Story and narration | Story templates, picture-prompt stories, two-author stories, branching stories, she-reads-to-him, the fixed goodnight |
| B. Custom video | His day animated, her day animated, occasion pre-records, what he’s building |
| C. Drawing and making | Shared canvas, colour what Baba drew, draw what I say, finish the picture |
| D. Games and puzzles | Puzzle from his photo, hide and seek, guess the sound, photo hunt, paheliyan, voice tag, match the pair |
| E. Everyday connection | Question of the day, ask and answer, the tour, her radio show, interview Baba, she teaches him, eat together apart, wake-up delivery |
| F. Time and archive | The archive, the countdown, derived growth record, the letter for later, end-of-contract keepsake |
| G. The companion | Messenger, countdown keeper, souvenirs and shelf, his view of her friend, play on its own. 41 behaviours, listed in Appendix E. New in version 3.0 (§4.9) |

Sections A and D are heavily father-initiated; section E is almost entirely child-initiated. Building A and D without E produces exactly the giver-and-receiver imbalance §4.2 warns about. Section G leans the other way: most of what the companion does is started by her. Four of the six lighter activities in §4.3 were promoted from this catalogue (question of the day, shared canvas, puzzle from his photo, colour what Baba drew); the quick fact and the daily task are new.

## 4.5  The design constraint that governs everything

**Status: Settled. Carried unchanged from version 1.0 and it survived the pivot intact.

The adult at home has one job: open it. Never set up, coordinate, or remember. And it must be framed as her ten minutes, not her chore.**

Every feature is evaluated against her effort and her benefit, not his. If she has to do work with nothing in it for her, this dies — and no amount of quality elsewhere will save it.

One rule follows directly and is not negotiable: **notifications go to him, and never to her.** The moment she receives a message saying she has not played his story yet, the product has become a chore with a guilt mechanic attached, aimed at the one person it promised not to burden.

## 4.6  The voice rule

**Status: Changed on 14 December 2026 (was Settled). The rule is decided; the details marked Open below are not.**

> **The only generated voice in this product is a clone of the father’s own voice, made with his consent and used only to narrate stories.**
>
> He records a short sample of his voice once, at setup. After that, on nights he has no time or no quiet corner to narrate, he can let his voice clone read a story’s script for him. He hears it before it is sent, can re-record any scene in his real voice, and can switch the clone off or delete it at any time. Her voice, and every other voice in the family, is never cloned or synthesised.

### Why this changed

Version 3.0 banned every generated voice. That rule made his narration the whole product and Q3 (“will he actually narrate, more than once?”) the load-bearing risk: a twelve-hour shift and a shared room are exactly the conditions under which a man records once and stops. A clone of his own voice lowers the cost of a story from 10–12 minutes to about two, so a tired week does not mean a silent week for her. The decision was taken by the project owner to save fathers time.

### How the original three objections are handled

—   **The effort is the gift.** Real narration stays the first choice in the flow, not the clone. Stories narrated by the clone are labelled as such for both adults. Whether a child values a clone-narrated story the same way is now an open research question (Q10), not an assumption.

—   **The mess is the payload.** Her voice is never cloned, synthesised or tidied: everything she records reaches him as she said it. His real recordings are never altered beyond denoise, normalise and encode.

—   **It would build the perfect target for an existing scam.** The canonical script in the region is “Dad, I’ve been arrested in Dubai,” and 47% of adults in India have been scammed by voice cloning or know someone who has. The risk is real, so the clone is fenced in:

    —   Fathers only, opt-in, with consent recorded in his own voice at setup. Never the child, never the adult at home.

    —   It only ever reads story scripts from the template library. No free text, no messages, no countdown lines, no companion lines. There is no feature anywhere that makes his clone say arbitrary words.

    —   He approves every clone-narrated story before it is sent, like every generated video (§4.3).

    —   The voice model lives with the voice provider, referenced by an ID that only the server holds. His original sample is kept encrypted on our server, readable only by the server, so he never records twice. The app never holds the provider key. Deleting his account, or switching the clone off, deletes the sample and the voice model.

    —   No audio of the child is ever used to make a voice. If her speech goes to a speech-recognition service, it is for transcription only.

### Still open

—   **Urdu and Punjabi quality.** Untested. Try it on the owner’s own voice before any father hears it.

—   **Templates now need a script.** The clone reads text, so each template needs a short Urdu script per scene. Templates stay wordless on screen; the script is only for the clone.

—   **Cost and tier.** Each clone-narrated story is a paid speech call. Whether it is free, capped or paid-tier only is undecided (§5.1).

—   **Who is told, and how.** The adults see a label. Whether and how the child is told is undecided.

—   **Keepsake exports.** Whether clone-narrated stories can leave the app at all.

—   **Scale.** The voice provider caps how many clones are kept and created: ElevenLabs Starter allows 10 kept and 65 created a month, enough for the study but not for thousands of fathers. The plan is Starter for the study, then an enterprise contract, a provider with no stored clones, or a self-hosted model. Each father’s original sample is kept, encrypted, so the switch never asks him to record again. Details in Story Video Pipeline v2.

## 4.7  Not building

**Status: Settled. Each violates §4.2 or §4.5.**

—   **Cloned or synthesised voices of anyone but the father,** above all the child. His own clone is allowed only within the limits of §4.6.

—   **AI-generated stories that replace his narration** rather than carrying it. The animation is the wrapper; his voice, real or his own clone, is the artefact. Never a stock narrator in his place.

—   **Discipline by proxy.** “I’ll tell your father” is a real household dynamic, and building it would cast him as the punisher — precisely the relationship §2.3 shows collapsing. Resist even if mothers ask for it.

—   **Shared calendars, task assignment, expense splitting.** All of it requires someone else to maintain it. This is the drift that turns a warm product into an admin tool.

—   **Family group feeds.** The moment it becomes a family feed, the father stops being the point.

—   **Streaks and counters she can break.** Any counter aimed at the adult at home is a guilt mechanic. If anything is gamified, gamify his recording, not her playing.

—   **Read receipts shown to him.** “She hasn’t watched it yet” turns him into her supervisor and turns the product into a surveillance relationship between two adults.

—   **Any social or public layer.** This is the most intimate thing a family owns and there is no version of making it social that does not cheapen it.

—   **Manually-entered growth trackers.** Height and weight logged monthly is data entry aimed at exactly the wrong person. Derive the growth record from what is already being captured — her recordings a year apart, her handwriting across months — or do not have one.

—   **A companion with needs, speech or a score.** No hunger, no sadness, no talking, no streaks or levels. See §4.9.

## 4.8  Technical shape and the genuinely hard parts

**Status: Open. Feasibility is proven; the hard parts are unsolved.

Template generation.** Turning a story into a wordless animated sequence that a non-expert adult can narrate. A working prototype exists — a Claude → Remotion pipeline with Gemini for imagery has produced a full VOX-style animated explainer. Feasibility is therefore not in question. **What is in question is whether templates can be generated at scale with light review, or whether each one costs a week of hand-work.** Those are the same feature and completely different companies: one is an asset, the other is a content treadmill that turns a small team into a studio by month nine.

**Generation from spontaneous speech.** A child describing her day produces half-sentences, backtracking, three mentions of an elephant and one of a giraffe. Producing visuals that match what she was actually talking about is the hardest problem here and the most defensible research contribution. Test it against a real recording of a real child before promising the feature.

**Playback composition.** His audio layered over a cached template at play time, paced to his voice. No per-family rendering for templates; generation cost applies only to custom videos, which is why §5 caps them.

**Audio pipeline.** Record, denoise, normalise, optionally score, encode small. Opus at low bitrate keeps a five-minute narration near a megabyte, which matters on prepaid data. Scene-by-scene capture with retakes, so a three-minute take is never all-or-nothing after a twelve-hour shift.

**Scheduling and offline sync.** Correct delivery across time zones and DST boundaries, on devices that may have been offline for days. Note that Pakistan does not observe DST while several libraries assume otherwise. Boring, easy to get subtly wrong, and a wrong delivery time breaks the ritual.

**Language.** Urdu and Punjabi throughout, including modes usable by someone who does not read comfortably. Any speech handling has to cope with code-mixed Urdu-English, which general models handle poorly.

**Low-end Android and child-facing UI.** 2GB RAM, small APK, no assumption of wifi. The child’s surface is effectively one large button. Video weighs considerably more than audio did in version 1.0, so storage and data cost at the home end are now live constraints rather than theoretical ones.

## 4.9  The companion

**Status: Open. New in version 3.0. Nothing here is committed until fieldwork. Implementation is covered in a separate document.**

A small animated friend lives permanently on the child’s side of the app. Its job is to make everything from Baba feel like an event, to be the way in for a child who cannot read, and to give her something to do between his messages.

It is chosen from a small set of characters we design. No photos are taken and nothing is generated per family. It is picked once at setup and stays for good.

### Why it earns a place

—   **It is the child’s interface.** A four-year-old who cannot read does not need menus. The parrot is holding an envelope, so she taps the parrot. §4.8 already says her screen is “closer to toy design than app design”; this is that, made concrete.

—   **It notifies without notifying.** Notifications never go to her (§4.5). A companion visibly excited about something new, shown on a home-screen widget, tells the child without pinging the adult. It is the closest thing to the bedside device that was cut, and it bears directly on Q1.

—   **It fills the waiting.** Baba sends a few things a week. Between them, a child who opens the app should find something alive, not an empty inbox.

—   **It is built once.** A fixed set of characters with a fixed set of reactions. It adds nothing to the template treadmill (§4.8, Q7).

### Ground rules

Every companion behaviour must obey all seven. A behaviour that breaks one is cut, however good it looks.

—   **It only ever gets happier.** No hunger, needs or stats that drop. When nothing has arrived for two weeks, it plays contentedly. A companion that waits forlornly turns his absence into something she watches every day.

—   **It never speaks words.** Chirps, purrs and bleats only. A talking companion would be a generated voice and would compete with Baba. His voice is the only one that speaks in the app, and his voice clone is never used for the companion (§4.6).

—   **It asks nothing of the adult at home.** No reminders, no feeding, no tasks (§4.5).

—   **It steps aside when Baba speaks.** While his story plays, it sits and watches with her, still and quiet. This is Q6 applied to the companion.

—   **It celebrates her sending as much as her receiving.** Otherwise it reinforces the giver-and-receiver imbalance of §4.2.

—   **Nothing she can lose or break.** No streaks, coins, levels or unlocks. Coming back after a week looks exactly like coming back after an hour.

—   **It gets sleepy after about fifteen minutes of play.** It yawns, curls up, and play ends on its own. No timer, no warning. A mother who sees the app swallow her child’s afternoon stops opening it.

### Build first, if fieldwork supports it

| **Feature** | **What it does** | **Who starts** |
|---|---|---|
| Choosing a friend | At setup she picks one of six companions and names it by saying the name aloud. Her recording is its name from then on. | Child |
| Home screen friend | The companion is the main screen, with idle animations: stretching, napping, chasing a butterfly. | — |
| The messenger | When something from Baba arrives, it is holding it and bouncing. She taps the companion to open it. | Father |
| Watching together | While Baba’s story plays it sits beside the frame, still. When it ends, it claps. | — |
| Carry it to Baba | When she records something, it carries it off and comes back with a star: delivered. Never “Baba watched it.” | Child |
| Countdown keeper | Holds the days-until-Baba-comes-home countdown in his voice. If the number goes up, it simply shows the new number. | — |
| Home-screen widget | The companion and the countdown on the home screen, holding an envelope when something new arrives. | — |

Beyond these seven: souvenirs that every story Baba narrates leaves the companion, and a shelf where tapping one replays that story; a father’s view where her companion delivers her messages and he sees the shelf grow; and play on its own — dress-up, snack time, ball, bubbles, kite, dance, rhythm copying, drawing it, a photo booth, hide and seek, a tree that grows with the countdown, and a window showing Baba’s sky. The full list of 41 behaviours is in Appendix E.

### Starting roster

| **Companion** | **Urdu** | **Its sound** |
|---|---|---|
| Cat | Billi | Purr, small meow |
| Parrot | Tota (“Mithu”) | Whistles, squawk |
| Sparrow | Chirya | Chirps |
| Baby goat | Bakri ka bacha | Little bleat |
| Rabbit | Khargosh | Thump, sniff |
| Teddy bear | Teddy | Squeak, giggle |

—   **No dog.** Many Pakistani households consider dogs unclean; it would be a poor default.

—   **Animals and toys only, no human-like dolls.** A human character starts to look like a stand-in person, which competes with Baba.

—   **Presets only.** A companion made from a family’s photo brings generation cost, privacy questions and branded-toy copyright. Presets avoid all three.

### Where the idea came from

The companion was prompted by Pawchi, an iOS self-care app that turns a photo of a pet or plushie into a virtual companion whose wellbeing depends on the user’s habits. Kept: a personal character, and ambient presence on the home screen. Dropped: stats that decay, chat with the pet, streaks, credits and a forced subscription. Pawchi’s mechanic runs on obligation, which suits an adult who chose it and would be wrong aimed at a child and the adult at home.

# 5.  Commercial

**Status: Open. New in version 2.0 — v1.0 placed this out of scope.**

## 5.1  Free and paid

| **Tier** | **Contains** |
|---|---|
| Free | The whole template library, which keeps growing. All six lighter activities. One generated video per family per week — his day or her video back, shared between them. |
| Paid | Up to 8 generated videos a month. Early access to new templates as they are released. |

**One tension in the shared cap.** If he uses the week’s free video on his day, she has none until next week, and her video back is the main way she produces anything. Worth watching in fieldwork; one option is to reserve the free video for her.

The logic is that the costed thing is charged for and the addictive thing is not. Template playback has no marginal cost, so it can be free forever. Custom generation costs real money per render, so it is capped rather than unlimited — a subscription with unbounded generation means the most engaged fathers lose the most money, and those are precisely the users you least want to throttle.

## 5.2  Two exposures

**The free tier may be sufficient.** Small children rewatch the same story happily for weeks, so a fixed library plus one custom video a week could satisfy a family indefinitely. What converts is not more stories — it is the personal ones. Her zoo day. His day. The Eid message. A fixed library can never contain those, which means the paid tier should be positioned as **“about us” rather than “more of them”** — a framing that has the advantage of being true.

**The payer and the beneficiary are in different countries.** He pays; his daughter experiences the value. Payment rails are better on his side and card penetration is thinner on hers, so he is almost certainly the payer — which means every paid feature has to be legible to a man who will never watch it. The remittance framing helps: a man already sending money home every month is not confused by the idea of paying for something used at home.

## 5.3  The only honest price anchor

**Willingness to pay is the one thing five interviews cannot tell you.** Everyone says yes to a hypothetical price. The single revealed number available is what these households already pay monthly for tuition or a tutor — a father buying his child’s education from a distance, which is the same purchase in a different form. Both questionnaires capture it. Anchor to that number, not to anything anyone says they would pay.

# 6.  Risks and Open Questions

**Status: Open throughout. This section is the point of the document.**

## 6.1  The single biggest risk

**The adult at home stops opening it.**

Everything else is solvable. This is not obviously solvable, it is outside our control, and it would kill the product silently — usage would decay rather than anyone complaining.

Version 1.0 had two independent mitigations: reframe her role (§4.5) and remove her from the loop with a bedside device. **Version 2.0 has only the first.** Going app-only is a deliberate bet and not an oversight, but it should be recorded plainly that there is now no second move if she will not open the app. If fieldwork returns a negative on Q1, the hardware path has to come back.

## 6.2  Open questions

|  | **Question** |
|---|---|
| Q1 | Will the adult at home reliably open it, with no device fallback if she does not? The whole product rests here. Answerable only by fieldwork. |
| Q2 | Does the video-call disengagement finding hold for these specific families? It is documented in general. If Gulf–Pakistani calls already work well, the premise collapses. Most likely to kill the idea, and should be asked first. |
| Q3 | Will he actually narrate — and more than once? Wanting to and doing it are different things in a shared room after a twelve-hour shift. This is the load-bearing assumption of version 2.0 and it has never been observed. |
| Q4 | Can the pipeline turn spontaneous child speech into visuals that match what she was talking about? Untested against real recordings. |
| Q5 | Who at home is actually holding the phone? We have assumed the mother. In many households it is a grandmother, an older sibling, or an uncle. Each changes the design. |
| Q6 | Does the animation deepen his voice or drown it? A child watching a cartoon while her father talks underneath it is not the outcome we want. |
| Q7 | How many templates before a child stops asking — and does the library become a content treadmill we cannot step off? See §4.8. |
| Q8 | Does the 4–12 band hold, or does the app need two modes? See §1.3. |
| Q9 | Does the companion draw the child toward Baba or away from him? If she plays with it and skips his stories, it is drowning his voice — Q6 in a new form. Watch in weeks 2–3. See §4.9. |
| Q10 | Does a story read by his voice clone mean as much to her as one he narrated himself? Does the clone sound like him in Urdu or Punjabi, and would he or the adult at home accept it? Does having the clone make him narrate for real less often? See §4.6. |

## 6.3  What would kill this idea

—   Q2 comes back negative — calls already work fine for these families.

—   Q1 comes back negative and there is no fix now that the device is gone.

—   Q3 comes back negative across most of the cohort. If fathers will not narrate, there is no product — only a library of cartoons any child in the world could watch.

Any of these is worth knowing in week two rather than month nine.

## 6.4  Where I’m least confident

—   **Q3.** The case for it is strong — he is abroad precisely for this family, and narrating is easier than reading. But performing aloud is socially exposing in a shared dormitory, and the difference between wanting to and doing it has never been observed in this cohort. The whole of version 2.0 rests on an assumption held on reasoning rather than evidence.

—   **The content treadmill.** I do not know whether template generation is an asset or a job, and that determines whether anyone would still want to be running this in year two.

—   **The age band.** 4–12 was chosen before the feature set existed. The catalogue suggests it is too wide.

—   **The companion.** It could be the best answer to Q1 or a distraction from the whole point. There is no evidence either way yet.

—   **Who starts.** The v3.0 feature set is mostly father-started (§4.3). If fieldwork shows the child as a receiver only, the both-ways daily question is the first fix.

—   **The secondary diaspora cohort.** Included because it seemed useful, not because it was researched. Treat §1.3’s second paragraph as unverified.

# 7.  How We’d Find Out

**Status: Open on details, settled on the principle — fieldwork before code.**

## 7.1  The instruments

> **The fathers are home on leave.** This is the one week in the year both sides of the separation are reachable in the same city, and it will not come round again for a year. It also means their answers about camp life are recalled rather than lived — so every question asks about the last contract, not the next one. A man sitting in his own house with his children in the room is in the best mood he will be in all year.

Two self-completion questionnaires, one per side:

—   **Questionnaire 1 — For the father.** 40 questions. Household facts, phones and connectivity at home, his working day, what he already sends, the idea, a self-administered narration task, and money.

—   **Questionnaire 2 — For the family at home.** 26 questions. Evenings, the calls as they actually go, the child’s own answers filled in alongside her, and her reaction to the idea.

**The idea is not described until the final section of either document.** Everything answered after reading the pitch is contaminated by knowing what we hope to hear. If either instrument is rebuilt as an online form, the section order must be locked — the first thing anyone does with a form is scroll to the end.

**Section F of the father’s questionnaire is the important one.** He is sent one template with music and sound only, asked to narrate it himself, and then asked seven questions about how that felt. Question 32 — “if you did not try it, what stopped you” — is the single most informative question in either document. A stack of blank Section Fs is a finding, and it is the finding that decides Q3.

Both documents must be translated into Urdu before use. Answers given in a second language come back shorter and flatter.

## 7.2  The plan

**Week 1.** Five families in Faisalabad, both questionnaires each. In parallel: email the Sociology department at GC University Faisalabad, who have already interviewed this population in this district; download and use the United Through Reading app; read the Hawvermale thesis.

**Weeks 2–3.** Build videos from what the families gave us and send them back — one template narrated by a father who has never done it before, and one child-made video generated from a real recording of a real child describing a real day. Then leave them alone with it. If a companion preview exists by then, watch whether the child reaches for the companion or for Baba’s story (Q9).

**Week 4.** Read the result against the table below.

## 7.3  What each result would mean

| **Result** | **Meaning** |
|---|---|
| Child asks for it unprompted; adult keeps opening it | Build. Commit fully |
| Child engages; adult needs reminding | Build — but Q1 is unsolved and app-only may not survive it. The hardware path returns |
| Fathers will not narrate, or do it once and stop | Redesign the core loop before anything else (Q3) |
| Generated visuals do not match what the child described | Ship the child’s audio without animation and re-scope (Q4) |
| Child indifferent; calls already fine | Stop. The premise is wrong (Q2) |
| Child plays with the companion but skips Baba’s stories | Cut the companion back to the messenger and watching together, and drop play on its own (Q9) |

**The only metric that matters:** did the child ask for it unprompted, and did the adult at home keep playing it without being reminded?

## 7.4  Two recorded disagreements

Recorded so a new collaborator can judge for themselves rather than rediscover them.

**Self-completion versus interviewer-completed.** The questionnaires are self-completion by decision. The argument against: five families is a qualitative sample, so its whole value is depth — the exact words, the pause, the thing said while you are putting your shoes on. A form gives shallow data from a sample too small to be shallow with. Fifty families and a form is a real study; five families and a form is the worst of both. An interviewer-completed version exists (Family Conversation Record v2) if the returned forms come back thin.

**Testing the narration live.** The plan sends families finished videos and collects their opinion. The argument against: showing a man a finished video answers does he like it — and everyone likes a video made for their child. Watching him decide whether to speak over a template answers will he do this, which is Q3. Section F preserves a weaker self-reported version.

# 8.  What I’d Want You to Own

If you join this, these are the areas that need a person rather than a hand.

—   **Fieldwork and user research.** The most valuable and least glamorous role. Five families, then a standing relationship through the build. Requires Urdu or Punjabi and a willingness to sit in people’s homes. Whoever does this shapes the product more than whoever writes the code.

—   **The template pipeline.** Turning a story into a wordless animated sequence a non-expert adult can narrate, at a cost per template that does not scale with headcount. This is the difference between owning an asset and owning a job.

—   **Generation from speech.** Taking an unstructured spoken account — a child’s or a father’s — and producing visuals that match it. The hardest technical problem here and the most defensible as a research contribution.

—   **Audio.** Record, denoise, normalise, encode small, optionally score. Owning the quality bar for what a five-year-old hears.

—   **Offline sync and scheduling.** Correct delivery across time zones and DST, on devices offline for days. Under-estimated, unglamorous, and the thing most likely to break trust when it fails.

—   **Child-facing design.** An interface for a four-year-old who cannot read, on a cheap phone. Closer to toy design than app design.

—   **Companion design.** Six characters on one shared body, about a dozen reactions each, and the discipline to keep them free of needs, speech and scores. Closer to character animation than app design.

—   **Language.** Urdu and Punjabi throughout, including non-literate modes. Not a translation pass at the end — a constraint from the first screen.

—   **Evaluation.** If this becomes an academic project, designing a measurement that avoids the Storybook Dads trap (§3.2): do not assess impact only through the caregiver.

# Appendix A — Evidence summary

| **Claim** | **Source** | **Type** |
|---|---|---|
| Children of migrant parents show elevated anxiety, depression, suicidal ideation, substance abuse, conduct disorder | Fellmeth et al. (2018), 111 studies | Peer-reviewed systematic review |
| Six emotional themes in transnational fatherhood; fathering exercised through digital caregiving; children fail to recognise returning fathers | 30 in-depth interviews, Pakistani fathers in Italy | Peer-reviewed qualitative |
| Children report loneliness and lack of guidance in father’s absence | Farooq & Javed (2009), 300 respondents, Faisalabad district | Peer-reviewed, local |
| Young children disengage from video calls with migrant parents | Published study | Peer-reviewed qualitative |
| 3.3m military families served; SD cards mailed from ships; 32 mini-disks kept | United Through Reading / USO | Organisational + press |
| 98% of families report improved relationship; 96% of parents feel better about themselves | Storybook Dads, 2023 | Organisational outcome data |
| Evaluation caveat: impact assessed via caregiver; no quantitative measures | Independent evaluation of Storybook Dads | Secondary |
| 47% of adults in India scammed by voice cloning or know someone who has | Regional cybersecurity reporting | Secondary — verify before citing externally |

**Not evidence, and labelled as such throughout:** anything about the secondary diaspora cohort; assumptions about who holds the phone; the assumption that fathers will narrate; the assumption that the 4–12 band is coherent.

# Appendix B — Feature catalogue scored against §4.2

✓ pass  ·  ~ conditional  ·  ✗ fail. Full descriptions in the Feature Catalogue.

| **Feature** | **Async?** | **Cost to adult at home** | **Works if he can’t read?** | **Verdict** |
|---|---|---|---|---|
| Story template | ✓ | None — open it | ✓ wordless | Anchor (Flows B, C) |
| Her video back to him | ✓ | Low — hold the phone, approve | ✓ | Generated video, capped (Flow F) |
| The archive | ✓ | None | ✓ | Always there |
| The countdown | ✓ | None | ✓ | Always there |
| His day, animated | ✓ | None | ✓ | Generated video, capped (Flow D) |
| Occasion pre-record | ✓ | None | ✓ | Cheap, high value |
| Ask and answer | ✓ | Low | ✓ | Support |
| Audio post-processing | ✓ | None | ✓ | Support |
| Daily question | ✓ | Low — hold the phone | ✓ | Light activity (Flow I) |
| Colour what Baba drew | ✓ | None | ✓ | Light activity (Flow L) |
| Quick fact | ✓ | None | ✓ | Light activity (Flow M) |
| Daily task | ✓ | ~ optional; skippable, untracked | ✓ | Light activity (Flow M) |
| Shared canvas | ✓ | None | ✓ | Light activity (Flow J) |
| Guess the sound | ✓ | None | ✓ | Catalogue — cheapest to build |
| Two-author story | ✓ | Low | ✓ | Catalogue — strongest turn-taking |
| Puzzle from his photo | ✓ | None | ✓ | Light activity (Flow K) — 6, 12 or 24 pieces by age |
| She teaches him | ✓ | Low | ✓ | Catalogue — inverts the giving |
| The letter for later | ✓ | None | ✓ | Catalogue — near-zero cost |
| Companion — messenger, countdown, widget | ✓ | None | ✓ | Always there, if fieldwork supports it (§4.9) |
| Companion — souvenirs and shelf | ✓ | None | ✓ | Catalogue — makes the archive browsable |
| Companion — play on its own | ✓ | None | ✓ | Catalogue — capped by sleepiness (§4.9) |
| Homework help | ✓ | ~ one photo | ✗ text-heavy work | Deferred — undesigned |
| Quran sabaq | ✓ | Low | ✓ | Cut in v2.0 — see Appendix C |
| Manual growth tracker | ✓ | ✗ recurring entry | ✓ | Rejected |
| Live video call | ✗ | High | ✓ | Rejected |
| Shared calendar | ✓ | ✗ ongoing upkeep | ✓ | Rejected |
| Discipline reporting | ✓ | Low | ✓ | Rejected on principle (§4.7) |
| Family group feed | ✓ | ✗ | ✓ | Rejected (§4.7) |
| His voice clone reads a story (opt-in) | ✓ | None | ✓ | Planned, within the limits of §4.6 |
| Cloning the child’s voice, or anyone else’s | ✓ | None | ✓ | Rejected (§4.6) |
| Companion with needs or stats | ✓ | ✗ guilt mechanic | ✓ | Rejected (§4.9) |
| Talking companion or chat | ✓ | None | ✗ text chat | Rejected (§4.6, §4.9) |

# Appendix C — Change log

## Since version 3.0 (working changes)

—   **Changed: the voice rule (§4.6), 14 December 2026.** Version 3.0 banned every generated voice. The father may now opt in to a clone of his own voice, which can read a story’s script on nights he cannot narrate. The child’s voice, and everyone else’s, is still never cloned. Added Q10.

## From version 2.0 to 3.0

—   **Added: the companion (§4.9).** A preset animated friend on the child’s side that carries Baba’s messages, holds the countdown and offers play between messages. Full list in Appendix E.

—   **Changed: the feature set (§4.3).** One anchor (the narrated story), six lighter activities, and one capped generated-video feature. Her video back to him moves from build-first into the capped generated video, shared with his day: one free per family per week, 8 a month on the paid tier. Every generated video is approved by a person before sending.

—   **Added: Q9** — does the companion draw her toward Baba or away from him.

—   **Added:** a companion row in the §4.4 catalogue, §4.7 and Appendix B entries, a §7.3 result, and a companion-design role in §8.

—   **Unchanged:** the core loop, every settled decision, the evidence, and the fact that no family has yet responded.

## From version 1.0 to 2.0

## Removed

—   **Reading aloud as the core action.** Replaced by narration over animation. See §1.2 for the three reasons.

—   **The Quran sabaq feature.** It was strong on the four tests and it is the loss I would most want revisited. It was the only daily-obligation feature, and daily obligations are what make products habitual. It came out because it does not fit the template-and-narration mechanic and because v1.0 §6.2 Q4 — supportive or surveillant — was never resolved. Worth reopening if fieldwork says the sabaq happens daily regardless.

—   **The bedside device, and §5 of v1.0 entirely.** App-only by decision. This removes the only independent mitigation for the single biggest risk — see §6.1.

—   **Posted SD cards and physical media.** Connectivity is assumed adequate. Both questionnaires ask about it so the assumption gets tested rather than carried.

—   **Custom generated story text he reads aloud.** Reintroduced reading through the back door.

## Deferred

—   **Homework help.** It was one of the original four and it justified itself on the word "guidance" in the Faisalabad research, which is still the strongest single word in the evidence base. But it was always the weakest of the four on accumulation — a solved maths problem has no re-listen value — and it does not fit the new mechanic. The gap is real; the feature has no shape yet. Do not describe it to families.

## Added

—   **The fourth test** — does it work if he cannot read. Applying it retrospectively reordered the entire feature set.

—   **The voice rule (§4.6),** now covering the child as well as the father.

—   **Child-to-father videos,** which is the first feature in either version where the child produces rather than receives.

—   **Commercial (§5),** previously out of scope.

—   **The who-initiates consideration (§4.2),** and the age-band problem (§1.3), both surfaced by building the catalogue.

—   **Three additions to the rejected list:** streaks, read receipts shown to him, and any social layer.

## Risk renumbering

| **v1.0** | **Was** | **Now** |
|---|---|---|
| Q1 | Will she press play? | Q1, unchanged — but with no hardware fallback |
| Q2 | Does disengagement hold? | Q2, unchanged. Still ask first |
| Q3 | Which delivery mechanism? | Closed. App-only |
| Q4 | Is sabaq surveillant? | Closed. Feature cut |
| Q5 | Who holds the phone? | Q5, unchanged |
| Q6 | Is the father literate? | Largely retired by wordless templates |
| — | — | Q3 new — will he narrate? Now load-bearing |
| — | — | Q4 new — generation from child speech |
| — | — | Q6 new — does animation drown his voice? |
| — | — | Q7 new — template treadmill |
| — | — | Q8 new — does the 4–12 band hold? |

**The net effect:** version 2.0 retires the risk that dominated version 1.0 (literacy) and replaces it with a new one that has never been observed (will he perform). That is a reasonable trade only if Q3 is tested early, which is what §7.1 exists to do.

# Appendix D — Bibliography

### The problem

Fellmeth et al. systematic review: sciencedirect.com/science/article/pii/S2666623525000078  ·  Pakistani transnational fatherhood, Italy: ncbi.nlm.nih.gov/pmc/articles/PMC12434326  ·  Farooq & Javed, Faisalabad district: agris.fao.org/search/es/records/64724e8853aa8c896305be7c  ·  Young children’s disengagement in video calls: researchgate.net/publication/354795779  ·  Maternal migration and left-behind children: pmc.ncbi.nlm.nih.gov/articles/PMC11776297  ·  Engaged transnational parenting across three regions: pmc.ncbi.nlm.nih.gov/articles/PMC6473664

### Precedents

USO Reading Program: uso.org/programs/uso-reading-program  ·  Hawvermale (2020) UTR evaluation thesis: digital.library.unt.edu/ark:/67531/metadc1703307  ·  UTR SD cards on ships: militaryfamilies.com  ·  UTR “taking a shower” quote: 10news.com/positivelysandiego  ·  Storybook Dads: storybookdads.org.uk  ·  Storybook Dads outcome data: charityawards.co.uk/children-and-youth-2024-winners-storybook-dads  ·  Storybook Dads process (UNESCO): uil.unesco.org/en/articles/storybook-dads-uk  ·  Bedtime stories from inside (peer-reviewed): tandfonline.com/doi/full/10.1080/13691457.2022.2040442  ·  Evaluation caveat: en.wikipedia.org/wiki/Storybook_Dads

### Adjacent products

Kinzoo family messenger: apps.apple.com/us/app/kinzoo-family-messenger-app/id1453081302  ·  Pawchi: Pets & Plushies (Tap Theory, iOS App Store) — prompted the companion, §4.9

### Companion documents

Reaching Home — Brief v2.0 (8pp short version)  ·  Reaching Home — Feature Catalogue v2.0 (34 features)  ·  Questionnaire 1, For the father  ·  Questionnaire 2, For the family at home  ·  Family Conversation Record v2 (interviewer-completed alternative)  ·  START-HERE v3.0 (handoff note)  ·  Companion implementation (separate document, in progress)

# Appendix E — The companion: full feature list

Every behaviour the companion could have, numbered so a separate implementation document can refer to them. Nothing here is committed; §4.9 says which come first. Baba’s cheers (14) and goodnight (15) are recordings of his real voice, made once and reused.

### Connected to Baba and the app

**1.**  Holds a scroll and bounces when a new story from Baba arrives

**2.**  Holds an envelope to its ear when a voice message from Baba arrives

**3.**  Wears a hard hat or carries a suitcase when Baba’s day video arrives

**4.**  Holds a gift box on Eid or her birthday, with Baba’s pre-recorded message

**5.**  Sits quietly and watches Baba’s story with her

**6.**  Claps and spins when a story ends

**7.**  Carries her recording off to Baba

**8.**  Comes back with a star once her message is delivered

**9.**  Holds the countdown to Baba coming home, in Baba’s voice

**10.**  Celebrates countdown milestones (100, 30, 7 and 1 days)

**11.**  Throws a big celebration the day Baba comes home

**12.**  Collects a souvenir from every story Baba narrates

**13.**  Keeps a shelf of souvenirs; tapping one replays that story

**14.**  Plays one of Baba’s recorded cheers when she finds it in hide and seek

**15.**  Plays Baba’s goodnight when she tucks it in

**16.**  Admires her drawing or photo, then carries it to Baba

**17.**  Appears on Baba’s screen when it delivers her message

**18.**  Shows the sky where Baba is right now (day or night in his city)

**19.**  Grows a tree with the countdown that flowers on the day Baba comes home

**20.**  Sits on the home-screen widget, holding an envelope when something new arrives

### On its own, just for play

**21.**  Idle animations: stretching, napping, chasing a butterfly

**22.**  Giggles and rolls over when tapped or tickled

**23.**  Dress-up with outfits, plus seasonal ones for Eid, 14 August and her birthday

**24.**  Snack time: makes funny faces at a samosa, jalebi, lemon or chilli

**25.**  Plays ball

**26.**  Pops bubbles with her

**27.**  Flies a kite with her

**28.**  Dances to music

**29.**  Dances to her drumming, getting sillier the faster she taps

**30.**  Copies her clapped rhythm in its own sound

**31.**  Poses so she can draw it

**32.**  Hangs her drawings on its wall

**33.**  Pops into her selfies in a photo booth

**34.**  Plays hide and seek

**35.**  Yawns and curls up at night

**36.**  Gets sleepy after about 15 minutes, which ends play naturally

### Never does

**37.**  Gets hungry, sad or lonely

**38.**  Talks in words

**39.**  Reminds anyone to do anything

**40.**  Keeps streaks, scores or levels

**41.**  Shows “Baba hasn’t watched yet”

Nothing is built. Zero families have responded.
