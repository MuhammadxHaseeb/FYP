<!-- Converted from ../_originals/companion-build-guide.docx. This Markdown is the working copy; the .docx is the as-received snapshot. -->

# Building Your Companion Pet with Claude Code

Oct 11, 2026 · @srxboltz

## Overview

You give Claude Code one picture of the pet, and it rebuilds that pet as a cartoon drawing made of separate parts that it can animate. Nothing is AI-generated per child, so every pose looks consistent and nothing costs money to run.

The companion has four pieces:

- **The drawing.** A vector (SVG) pet built from named parts: body, head, ears, arms, eyes, mouth, tail. Only separate parts can move.
- **The animations.** Code moves those parts: bounce, blink, clap, spin, yawn, curl up.
- **The props.** Scroll, envelope, star, gift box and so on, each drawn once and placed in an invisible hand slot. One "hold up" animation works with every prop.
- **The events.** The app only sends messages like storyArrived or delivered, and the pet switches to the matching pose.

![diagram](assets/companion-build-guide-image1.png)

how the companion works · 4 steps

The picture is used once; after that, every event just picks a pose and a prop.

The drawing can be swapped later for a designer-made version in Rive without changing the rest of the app.

## Before you start

You need one good picture, Claude Code, and a project folder with two files in it.

**1. Pick the picture**

- One picture only: her plushie, your own drawing, or a cartoon pet you generated with an AI image tool.
- Front-facing, plain background, simple and cute style. A realistic photo of a fluffy dog gets simplified a lot.
- Your own design only. No well-known characters (Disney, Sanrio and so on).
- Save it as reference/pet.png in the project folder.

**2. Set up the folder**

```
cd your-project

# optional: Rive skill for the later upgrade
git clone https://github.com/bowtiedswan/rive-skills.git .claude/skills/rive-skills
claude

```

**3. Add the feature list**

Save your 41 features as docs/companion-spec.md.

**4. Add a CLAUDE.md**

Claude Code reads this file in every session, so the rules stick. Save it at the project root:

```

# Companion rules
- Full feature spec: docs/companion-spec.md
- The pet is drawn from reference/pet.png as an SVG with separate named parts.
- Pet look = a small "recipe" JSON (body, colors, ears, eyes, markings, outfit).
  Only the recipe is synced to Baba's app, never photos.
- Props go in slots: hand, head, body, ear. One animation per pose, reused for every prop.
- All rendering goes through one Companion interface so the drawing can be swapped later.
- NEVER: hunger/sadness/loneliness, words/speech, reminders,
  streaks/scores/levels, "Baba hasn't watched yet".
- Pet sounds are non-verbal only. Baba's voice clips are audio files attached to states.

```

## Step-by-step prompts

Paste these into Claude Code one at a time. Wait for each to finish and check the result before sending the next. Start each one in plan mode so you can approve the plan before code is written.

**Prompt 1: draw the pet**

```
Look at reference/pet.png. Redraw this character as a cute, simple cartoon SVG, front-facing. Build it from separate named parts: body, head, left-ear, right-ear, left-arm, right-arm, eyes, mouth, tail. Keep the colors and shape of the reference but simplify the details. Save it as pet/pet.svg and make pet/preview.html that shows it large in the middle of the page.

```

Open pet/preview.html in your browser to see it.

**Prompt 2: fix the look** (repeat until you're happy)

```
Make the ears rounder, the eyes bigger and the fur a bit warmer brown.

```

**Prompt 3: bring it to life**

```
Add idle animations in preview.html: gentle breathing, blinking every few seconds and a small ear twitch. Add a button that makes it giggle and roll over.

```

**Prompt 4: add props and Baba events**

```
Add an invisible hand slot to the pet. Draw simple props as separate SVGs: scroll, envelope, star and gift box. Add buttons: "Story arrived" (hold scroll and bounce), "Voice message" (hold envelope to ear), "Delivered" (come back holding a star), "Goodnight" (yawn and curl up).

```

**Prompt 5: plan the rest**

```
Read CLAUDE.md and docs/companion-spec.md. Map all 41 features to poses, slots and events in a table at docs/companion-states.md. No code yet.

```

**Prompt 6: move it into your app**

```
Turn this pet into a reusable Companion component for my app. The rest of the app should only call it with events like storyArrived, voiceMessage, delivered and goodnight. Store the pet's look as a recipe JSON.

```

After that, add the remaining features a few at a time in the same way: countdown and tree, souvenir shelf, widget images, then the play features (#21–36).

## How features map to poses

A handful of reusable poses covers most of the 41 features, because props and outfits are swapped into slots instead of animated separately. Prompt 5 asks Claude to complete this table for every feature.

| Pose or behavior | Slot | Features it covers |
|---|---|---|
| Hold something up | hand | Scroll (#1), gift box (#4), countdown (#9), drawing (#16), envelope on widget (#20) |
| Hold to ear | hand | Envelope for voice message (#2) |
| Wear | head, body | Hard hat or suitcase (#3), Eid, 14 August and birthday outfits (#23) |
| Carry off and return | hand | Her recording (#7), returns with a star (#8), drawing to Baba (#16) |
| Celebrate | none | Story ends (#6), milestones (#10), Baba comes home (#11) |
| Sit and watch | none | Watches Baba's story with her (#5) |
| Giggle and roll | none | Tapped or tickled (#22) |
| Sleep | none | Yawns at night (#35), sleepy after 15 minutes (#36), tucked in with Baba's goodnight (#15) |
| Idle loop | none | Stretch, nap, chase a butterfly (#21) |
| Mini-games | hand | Ball, bubbles, kite, drumming, hide and seek, photo booth (#25–34) |

Baba's voice clips (#9, #14, #15) are audio files played when a pose starts. The "Never does" list (#37–41) holds automatically because the pet has no hunger, stats, streaks or speech in its code.

## Tips and next steps

**Working with Claude Code**

- One change per prompt. Big prompts give messy results.
- Show it what's wrong: drag a screenshot of the preview into Claude Code with "the arm looks broken here, fix it".
- Say "commit this" whenever something looks good, so you can always go back.
- If it gets messy: "go back to the last commit and try again more simply".
- If Claude adds anything from the "Never" list, point it back to CLAUDE.md.

**Widget**

Home-screen widgets can't play animations. Ask Claude to render a few still images of the pet (idle, holding envelope, sleeping) and switch between them.

**Later upgrade to Rive**

Once the app works, a designer can redraw the pet in Rive for a more polished look. Give them docs/companion-states.md as their to-do list. Then ask Claude Code, with the rive-skills skill, to write a Rive version of the Companion component. The rest of the app stays the same.

## Resources

- [bowtiedswan/rive-skills](https://github.com/bowtiedswan/rive-skills): Claude skill covering Rive state machines, data binding and the iOS, Android and Flutter runtimes
- [Rive data binding docs](https://rive.app/docs/runtimes/data-binding.md): swapping images, artboards and options at runtime
- [Avatar Creator](https://rive.app/community/6236-12120-avatar-creator): free-to-remix Rive file (CC BY) with swappable parts
- [Rive: Animate Web UIs with State Machines](https://marmelab.com/blog/2023/01/30/rive-animation-state-machine.html): how app events trigger animations
