<!-- Converted from ../_originals/companion-implementation.docx. This Markdown is the working copy; the .docx is the as-received snapshot. -->

# Reaching Home — Companion Implementation

Oct 11, 2026 · @srxboltz

## Summary

The companion is six preset characters built on one shared skeleton, animated by a small set of reusable poses, and driven entirely by events the rest of the app sends. Nothing is generated per child and nothing costs money to run.

Four decisions shape everything below:

- **One rig for all six pets.** Every animation is made once and works for the cat, parrot, sparrow, goat, rabbit and teddy. Without this, each animation is built six times.
- **Props and outfits go in slots.** One "hold up" pose works with a scroll, an envelope, a gift box or her drawing.
- **The app only sends events** (storyArrived, delivered, goodnight). It never tells the companion how to move.
- **Prototype in SVG, ship in Rive.** SVG is quick to iterate with Claude Code in a browser; Rive is what runs smoothly on a 2 GB Android phone. One Companion interface means swapping one for the other touches nothing else.

Scope: the 41 behaviours in Proposal v3, Appendix E, and the rules in §4.9. Numbers like #14 below refer to that list.

## Architecture

Four layers, each knowing only the one beneath it. The stories, inbox and countdown never touch animation code.

1. **App modules** (stories, messages, countdown, recorder) send events: storyArrived, delivered, goodnight.
2. **The Companion interface** receives events and holds the companion's record (which pet, outfit, souvenirs).
3. **The behaviour layer** turns an event into a pose, a prop in a slot and a sound. It also owns the idle loop, the quiet-while-Baba-plays rule and the sleepiness timer.
4. **The renderer** draws it. An SVG renderer for the prototype, a Rive renderer in production, both behind the same interface.

```
interface Companion {
  load(record: CompanionRecord): void;
  send(event: CompanionEvent): void;      // e.g. { type: "storyArrived" }
  setMode(mode: "normal" | "watching" | "night"): void;
  onTap(handler: () => void): void;      // she taps the companion to open what it holds
}

```

The interface has no feed, hunger, score or setMood("sad"). That absence is deliberate (see Rules).

## The shared rig

All six pets use one chibi skeleton: a round upright body, a big head, two short arms, two feet and a tail, with the joints in the same places. Species comes only from the parts that do not animate much.

**Shared parts (identical joints in every pet):** body, head, left-arm, right-arm, left-foot, right-foot, tail, eyes, eyelids, mouth. Plus four invisible slots: hand, head, body, ear.

| Pet | What makes it that pet |
|---|---|
| Cat (Billi) | Pointed ears, whiskers, long curling tail, striped markings |
| Parrot (Tota) | Beak instead of mouth, head crest, arms drawn as small wings, green and red |
| Sparrow (Chirya) | Small beak, rounder body, arms as stubby wings, brown speckles |
| Baby goat | Floppy ears, two small horn nubs, short tail, white with a patch |
| Rabbit (Khargosh) | Long ears, round tail puff, front teeth |
| Teddy bear | Round ears, stitched seam on the tummy, button nose |

- The parrot's and sparrow's wings use the same arm joints, so "hold up" and "clap" still work; they just look like wings doing it.
- Draw the cat first and lock the rig before drawing the other five. Changing joint positions after animations exist means redoing them.
- The style should be original and simple. Pets come from our own designs; no family photos, no known characters.

## Event contract

Seventeen events drive most of the companion's behaviours. They resolve to only nine poses, because props and outfits are swapped in slots instead of animated separately.

| Event | Sent by | Pose | Slot → prop | Plays | # |
|---|---|---|---|---|---|
| storyArrived | Inbox | Hold up, bounce until tapped | hand → scroll | Excited chirp | 1 |
| voiceMessageArrived | Inbox | Hold to ear, wiggle | hand → envelope | Chirp | 2 |
| babaDayArrived | Inbox | Wear, bounce | head → hard hat, or hand → suitcase | Chirp | 3 |
| occasionArrived | Inbox, on the date | Hold up | hand → gift box | Fanfare | 4 |
| babaPlaybackStart | Player | Sit and watch (mode: watching) | none | Silence | 5 |
| babaPlaybackEnd | Player | Celebrate (clap, spin) | none | Clap | 6 |
| recordingSent | Recorder | Carry off | hand → her item | Whoosh | 7, 16 |
| delivered | Server | Return, hold up | hand → star | Happy chirp | 8 |
| countdownShown | Countdown | Hold up | hand → calendar | **Baba's countdown clip** | 9 |
| countdownMilestone | Countdown | Celebrate | head → party hat | Fanfare | 10 |
| babaHome | Countdown | Big celebrate, then calm | body → garland | Fanfare | 11 |
| souvenirEarned | Player | Wear, admire | head or body → souvenir | Chirp | 12 |
| foundInHideSeek | Game | Giggle and roll | none | **Baba's cheer clip** | 14 |
| tuckedIn | Bedtime | Sleep | body → blanket | **Baba's goodnight clip** | 15 |
| tapped | Screen | Giggle and roll | none | Giggle | 22 |
| nightfall | Local clock | Sleep (mode: night) | none | Yawn | 35 |
| playTimeUp | Behaviour layer, after ~15 min of play | Sleep | none | Yawn | 36 |

Not events, but state the companion reads: Baba's city and time zone (the sky, #18), the countdown date (the tree, #19), and whether something unopened is waiting (the widget, #20). The souvenir shelf (#13) is a screen, not a pose. Behaviour #17, her companion delivering on his screen, uses the same recordingSent and delivered poses in the father's app.

Play behaviours #21–34 are mostly mini-games, not events. Treat each as its own small piece of work: ball, bubbles and kite need simple physics; drumming and rhythm copying need audio timing; the photo booth needs the camera.

## Data model

One small record per child, synced to Baba's app so her companion can appear on his screen. It holds choices and references, never images of the family.

```
{
  "childId": "c_8f2",
  "pet": "parrot",
  "nameClip": "audio/name_c_8f2.opus",
  "outfit": { "head": "cricket-cap", "body": null },
  "souvenirs": [
    { "item": "desert-hat", "fromStory": "thirsty-crow@v1", "narration": "n_441" }
  ],
  "drawingsWall": ["img/d_19.webp"],
  "babaClips": {
    "cheers": ["audio/cheer1.opus", "audio/cheer2.opus"],
    "goodnight": "audio/goodnight.opus",
    "countdown": "audio/countdown.opus"
  },
  "babaCity": { "name": "Riyadh", "tz": "Asia/Riyadh" },
  "homecomingDate": "2027-06-14",
  "treePlanted": "2026-11-01"
}

```

- **nameClip** is her own recording of the name she gave it ("Choosing a friend" in §4.9). Her real voice, never generated.
- **souvenirs only grows.** No field ever removes an item, and none tracks time since last play.
- **babaClips** are his real recordings, made once and re-recordable at any time.
- **What is not in the record:** hunger, mood, streaks, last-opened date, play time totals. If a future change adds any of these, it breaks the rules.

## Asset list

The whole companion is a fixed, countable set of assets. Once made, nothing needs regenerating, which is why it adds nothing to the template treadmill.

| Asset | Count | Made once per | Notes |
|---|---|---|---|
| Pet drawings on the shared rig | 6 | Pet | Cat first; lock the rig before the other five |
| Poses | 9 | Rig, shared by all pets | Idle, hold up, hold to ear, wear, sit and watch, celebrate, carry off and return, giggle, sleep |
| Props | About 10 | Shared | Scroll, envelope, gift box, star, calendar, suitcase, blanket, party hat, garland, her-item frame |
| Outfits | 8–10 to start | Shared, fitted to the rig | Raincoat, cricket cap, shawl; seasonal Eid, 14 August and birthday outfits |
| Souvenirs | One per template, roughly | Template | Added as stories are added; the only asset that grows |
| Pet sounds | About 10 per pet | Pet | Non-verbal only: chirps, purrs, bleats, giggles, yawns |
| Shared sounds | About 6 | Shared | Clap, whoosh, fanfare, pop |
| Widget stills | 3–4 per pet | Pet | Idle, holding envelope, sleeping, celebrating |
| Room backgrounds | 2 | Shared | Day and night, with the window that shows Baba's sky |

- **Souvenirs are the one growing asset.** Make them part of the template pipeline: when a story is published, its souvenir is published with it.
- **Sounds can come from the ElevenLabs sound-effects library** already used for the videos. Animal sounds are fine; the voice rule only covers human voices.

## Runtime

The SVG prototype is for designing and for fieldwork; Rive is what ships. Plan for the swap from the start rather than treating Rive as a later upgrade.

|  | SVG prototype | Rive (production) |
|---|---|---|
| Purpose | Iterate on the look with Claude Code; show a child in fieldwork | The app on families' phones |
| Runs in | A browser page | Native runtimes for Android, Flutter and React Native |
| On a 2 GB Android phone | Likely to stutter inside a WebView | Built for this; small files |
| How events map | JavaScript switches CSS/JS animations | Rive state machine inputs, one per event |
| Who makes the art | Claude Code from a reference drawing | A designer, using the prototype and the event contract as the brief |

- **Decide the app framework before the production renderer.** Native Kotlin, Flutter and React Native all have Rive runtimes, but the Companion component is written once per framework.
- **Lottie is the fallback** if Rive does not work out. It plays animations well but is weaker at reacting to events, so each pose becomes a separate file.
- **Home-screen widgets cannot animate.** Android widgets show static images, so the widget swaps between the 3–4 stills per pet listed in the assets.
- **Performance budget:** test on a real budget phone (2 GB RAM) early. Target smooth idle animation with the app's other screens loaded, and a companion download under about 1 MB per pet.

## Rules enforced in code

The seven ground rules from §4.9 become checks that live in the code, so they survive new contributors and new features.

| Rule | How the code enforces it |
|---|---|
| Only ever gets happier | No mood, hunger or need fields in the record or interface. No sad, lonely or waiting pose exists in the asset set |
| Never speaks words | The sound player only accepts files from the pet-sound and shared-sound folders, or Baba's clips. No TTS library in the app |
| Asks nothing of the adult at home | The companion cannot trigger notifications. Only the father's app receives push messages |
| Steps aside when Baba speaks | babaPlaybackStart forces mode watching; all other events queue until babaPlaybackEnd |
| Celebrates her sending | recordingSent and delivered have animations as big as storyArrived |
| Nothing to lose or break | No counters, timestamps of last play, coins or levels. souvenirs is append-only |
| Sleepy after ~15 minutes | The behaviour layer counts continuous play and sends playTimeUp. No visible timer, no warning |

- **Add a review checklist to every pull request** touching the companion: does this add a need, a counter, a word, a reminder or a sad state? Any yes is a rejection.
- **One subtle case:** the "nothing new" idle must look content. Avoid poses like gazing at the door or the window when the inbox is empty.

## Building it with Claude Code

Your earlier build guide works with three changes: the rig is shared across six pets from Prompt 1, the reference is our own design rather than a plushie photo, and the work stops after Prompt 4 until fieldwork reports back.

### Folder

- reference/cat.png — our own drawing of the first pet, front-facing, plain background
- docs/companion-spec.md — Appendix E of Proposal v3 (the 41 behaviours)
- docs/event-contract.md — the event table from this doc
- CLAUDE.md — below

If you use the third-party rive-skills repo later, read through it before putting it in .claude/skills: Claude Code follows whatever instructions are in there.

### CLAUDE.md

```

# Companion rules
- Spec: docs/companion-spec.md. Events: docs/event-contract.md.
- Six pets (cat, parrot, sparrow, baby goat, rabbit, teddy) share ONE rig: see docs/rig.md.
  Same parts, same joint positions. Species differ only in head, ears, tail, markings, colours.
- Props and outfits go in slots: hand, head, body, ear. One animation per pose, reused.
- All rendering goes through the Companion interface (load, send, setMode, onTap).
- The companion record holds choices only. Never photos.
- NEVER: hunger, mood, needs, sadness, loneliness, waiting; words or speech; TTS;
  reminders or notifications; streaks, scores, coins, levels; "Baba hasn't watched yet".
- Sounds are non-verbal. Baba's voice clips are audio files attached to events.

```

### Prompts (one at a time, plan mode first)

1. **Rig and first pet.** "Read CLAUDE.md. Design a shared rig for six companions and write it to docs/rig.md: parts, joint positions, slots. Then redraw reference/cat.png on that rig as a simple, cute SVG with separate named parts. Save pet/cat.svg and pet/preview.html showing it large."
2. **Fix the look** (repeat until happy). "Rounder ears, bigger eyes, warmer colours."
3. **Idle and tap.** "Add idle animations: breathing, blinking, an ear twitch, an occasional stretch. Tapping makes it giggle and roll over."
4. **Props and Baba events.** "Draw scroll, envelope, star and gift box as separate SVGs. Add preview buttons that send storyArrived, voiceMessageArrived, delivered, babaPlaybackStart, babaPlaybackEnd and nightfall, using the poses in docs/event-contract.md."

**Stop here for fieldwork.** The preview from Prompt 4 is enough to show a child and see whether she reaches for the companion or for Baba's story (Q9).

1. **Second pet.** "Draw the parrot on the same rig, reusing every animation unchanged. List anything that broke." If anything broke, fix the rig before drawing more pets.
2. **The Companion component.** "Build the Companion interface and an SVG renderer behind it, driven only by events from docs/event-contract.md." Then the Rive renderer, the widget stills, and the mini-games one at a time.

## Build order and open questions

Build the preview now, use it in fieldwork, and only then build the real thing. The order after that puts the messenger first, because it is the part that bears on Q1.

1. **Now:** Prompts 1–4. One pet, a browser preview, the main Baba events.
2. **Fieldwork weeks 2–3:** show the preview alongside Baba's story. Watch what she reaches for (Q9).
3. **If fieldwork says build:** lock the rig with a second pet, then the Companion interface, the messenger and watching-together events, the countdown and the widget stills. Choose the app framework and start the Rive renderer.
4. **Then:** the remaining four pets, souvenirs and the shelf, Baba's cheers and goodnight, the father's view.
5. **Last:** play on its own, one mini-game at a time, simplest first: dress-up, snack time, bubbles, then ball, kite, drumming, rhythm copying, drawing, hide and seek, photo booth.

### Open questions

- **Who picks the pet: her, or Baba as a gift?** This draft has her pick at setup.
- **Do all six pets feel right to these families?** Ask before animating all six.
- **App framework.** Native Android, Flutter or React Native. It decides which Rive runtime to use.
- **Who draws the production art?** Claude Code is enough for the prototype; a designer will likely be needed for Rive.
- **Is 15 minutes the right sleepiness point?** It is a guess. Watch real sessions.
