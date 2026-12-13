# Design system: Reaching Home

Draft v1 · 13 December 2026 · status: **Draft, not final.** This is the starting direction. The
final UI will be designed from it and will likely change colours, fonts and shapes. Treat every
value here as a placeholder until the final UI is approved.

Visual style inspired by the hero of [family.co](https://family.co/): lots of white space, warm
greys instead of black, and colour mostly in flat, two-tone, cute illustrations. We borrow the
**style only**. Their custom "Family" font and their illustrations belong to them and are not used.

Framework: Flutter (see `DECISIONS.md`, T1). Token names below map directly to a Dart
`AppColors` class and `ThemeData`.

---

## 1. Principles

1. **Calm UI, joyful art.** Interface surfaces stay neutral (white, cream, warm grey). Colour
   lives in illustrations, the companion and a few meaningful accents.
2. **Colour carries meaning.** Each accent stands for one thing (below), so a child who can't
   read learns what a colour means.
3. **Two sides, one family.** The child's side is light and bright. The father's side uses the
   same palette on a warm near-black, because he uses the app around 11 pm in a shared room.
4. **Big and touchable.** The child's main action is one large button. Minimum tap target is
   48 × 48 dp everywhere, 64 dp or more on the child's side.

## 2. Colour

### Neutrals

| Token | Hex | Use |
|---|---|---|
| `paper` | `#FFFFFF` | Child-side background |
| `paperWarm` | `#FBFAF9` | Alternate page background |
| `cream` | `#F6F4EF` | Cards, chips, secondary buttons, the soft circles behind illustrations |
| `creamLine` | `#E7E2D8` | Dividers, faint confetti |
| `ink` | `#343433` | Headings |
| `body` | `#474645` | Body text |
| `muted` | `#6F6D6A` | Secondary text and hints (passes 4.5:1 on white and cream) |
| `mutedDecor` | `#848281` | Large text or icons only (3.8:1, not for small text) |
| `action` | `#171717` | Primary button fill (white text on it) |

### Accents: one meaning each

| Token | Hex | Means | Second tone (illustrations) |
|---|---|---|---|
| `parrot` | `#34C759` | The companion | `parrotShade` `#26A847` |
| `sun` | `#FFBE4C` | Something from Baba (scroll, envelope, stories) | `sunShade` `#CA9230` |
| `sky` | `#5BBEF8` | Baba's sky, where he is, time and distance | `skyShade` `#3784F4` |
| `coral` | `#FF5310` | Love, celebration, hearts, milestones | `coralShade` `#C73E0A` |
| `blue` | `#3784F4` | Links and info (father side, settings) | none |

Accents are for **shapes, fills and icons**. Never use them as small text on white; they fail
contrast. When text has to sit on an accent, use the dark text pair:

| Background | Text on it | Contrast |
|---|---|---|
| `sun` `#FFBE4C` | `sunInk` `#3D2A06` (title) / `sunInkSoft` `#6B4A0E` (subtitle) | 8.3 / 4.9 |
| `parrot` `#34C759` | `parrotInk` `#0B3D1A` | 5.6 |
| `action` `#171717` | `#FFFFFF` | 17.9 |
| Accent as text on white | Use `linkBlue` `#1F6FD6` (4.9), `coralText` `#C73E0A` (5.1), `greenText` `#1F7A3A` (5.4) | |

White text on `parrot`, `sky`, `blue` or `coral` fails contrast (2.2–3.6). Don't.

### Father side (night)

| Token | Hex | Use | Contrast on night |
|---|---|---|---|
| `night` | `#1C1B1A` | Background | n/a |
| `nightCard` | `#2A2927` | Cards, rows | n/a |
| `nightText` | `#FBFAF9` | Headings | 16.5 |
| `nightBody` | `#E9E6E0` | Body | 13.8 |
| `nightMuted` | `#A8A6A2` | Secondary | 7.1 |
| `nightHint` | `#8F8D89` | Hints | 5.2 |

Accents keep their colours on night. All pass as icons and large text there: sun 10.4,
sky 8.3, parrot 7.8, coral-light `#FF7A45` 6.7. The main card ("Tell her a story") is `sun`
with `sunInk` text.

### Status

| Role | Colour | Note |
|---|---|---|
| Success / delivered | `parrot` + `parrotInk` | "Delivered" is the only status the child ever sees |
| Waiting / offline | `cream` + `body` | Offline is a normal state, never an error colour |
| Error (father side only) | `coralText` `#C73E0A` on `paper` | The child's side never shows an error colour |

## 3. Typography

| Role | Font | Weight | Size (sp) | Tracking |
|---|---|---|---|---|
| Display (onboarding, big moments) | Figtree | 600 | 34 | −2% |
| Title | Figtree | 600 | 24 | −1.5% |
| Heading | Figtree | 600 | 18 | −1% |
| Body | Inter | 400 | 16 | 0 |
| Body strong / buttons | Inter | 500 | 16 | 0 |
| Caption | Inter | 400 | 13 | 0 |

- **Figtree** stands in for family.co's custom "Family" font: friendly, rounded and free
  (Google Fonts, OFL licence).
- **Inter** for body text, same as family.co.
- Bundle the font files in the app (`assets/fonts/`). Don't fetch them at runtime: phones may be
  offline and data is expensive.
- Sentence case everywhere. No all-caps.

### Urdu and Punjabi: **Open**

| Option | Font | For | Against |
|---|---|---|---|
| Nastaliq | Noto Nastaliq Urdu | What people read daily; feels like home | Tall line height (~2×); hard to read small on cheap screens; slow to render |
| Naskh | Noto Naskh Arabic | Clear at small sizes, compact | Looks less "Urdu" to many readers |

Current suggestion: **Naskh for UI text** (buttons, labels, lists) and **Nastaliq for big
display moments** (the child's name, story titles, the countdown). Decide after showing both
to families. All layouts must work right-to-left (`Directionality`); test every screen in RTL.

## 4. Shape, spacing, motion

- **Radius:** 12 for buttons and inputs, 16 for cards, 24 for big child-side tiles, full
  circles for the main play button and avatars.
- **Spacing scale:** 4, 8, 12, 16, 24, 32, 48. Generous white space; the page is never crowded.
- **Borders and shadows:** none on most things. Separate with `cream` fills and space. A 1 px
  `creamLine` border only where two white surfaces meet.
- **Buttons:**
  - Primary: `action` fill + white text, fully rounded (pill).
  - Secondary: `cream` fill + `ink` text.
  - At most one primary per screen.
- **Motion:** gentle and short (150–300 ms, ease-out). Bouncy motion is reserved for the
  companion. While Baba's voice plays, nothing on screen moves except the story
  (companion rule 4).

## 5. Illustration rules

The illustration style is the part of family.co we liked most. Rules for anyone drawing (a
designer, or Claude Code drawing SVG):

1. **Flat shapes, no outlines.** No strokes around objects.
2. **Two tones per object:** a base colour plus one darker shade of the same hue for the
   underside or stripes (see the second-tone column in §2). No gradients.
3. **Chunky and round.** Soft blob bodies, rounded corners, nothing sharp or spiky.
4. **Faces are minimal:** dot or arc eyes and a small smile. Never sad, worried or waiting
   (companion rule 1).
5. **Stubby dark limbs** (`#2B2A28`, rounded line caps) with **coloured shoes or feet**.
6. **Confetti around the hero:** small stars, dots and four-point sparkles in the accent
   colours and `creamLine`, scattered on soft `cream` circles.
7. **No text inside illustrations,** in any language (matches the wordless template rule).
8. **Original art only.** No family.co assets, no known characters, no photos of real families.

The companion follows these rules plus the rig in `docs/implementation/companion-implementation.md`.
Starting colours per pet (two tones each):

| Pet | Base | Shade |
|---|---|---|
| Parrot (Mithu) | `#34C759` | `#26A847`, beak `#FFBE4C` |
| Cat (Billi) | `#FFBE4C` | `#CA9230` |
| Sparrow (Chirya) | `#C9A27A` | `#A07B55` |
| Baby goat | `#F6F4EF` | `#E7E2D8`, patch `#848281` |
| Rabbit (Khargosh) | `#FBFAF9` | `#E7E2D8`, inner ears `#FF9DB5` |
| Teddy | `#C98B5A` | `#A56D42` |

## 6. Flutter mapping

```dart
// lib/theme/app_colors.dart
class AppColors {
  static const paper = Color(0xFFFFFFFF);
  static const paperWarm = Color(0xFFFBFAF9);
  static const cream = Color(0xFFF6F4EF);
  static const creamLine = Color(0xFFE7E2D8);
  static const ink = Color(0xFF343433);
  static const body = Color(0xFF474645);
  static const muted = Color(0xFF6F6D6A);
  static const action = Color(0xFF171717);

  static const parrot = Color(0xFF34C759);
  static const parrotShade = Color(0xFF26A847);
  static const parrotInk = Color(0xFF0B3D1A);
  static const sun = Color(0xFFFFBE4C);
  static const sunShade = Color(0xFFCA9230);
  static const sunInk = Color(0xFF3D2A06);
  static const sky = Color(0xFF5BBEF8);
  static const skyShade = Color(0xFF3784F4);
  static const coral = Color(0xFFFF5310);
  static const coralText = Color(0xFFC73E0A);
  static const linkBlue = Color(0xFF1F6FD6);

  static const night = Color(0xFF1C1B1A);
  static const nightCard = Color(0xFF2A2927);
  static const nightText = Color(0xFFFBFAF9);
  static const nightBody = Color(0xFFE9E6E0);
  static const nightMuted = Color(0xFFA8A6A2);
}
```

- Two `ThemeData`: `childTheme` (light, `paper`) and `fatherTheme` (dark, `night`). The role
  picked at setup (screen A.3) chooses which theme wraps the app.
- Fonts bundled as assets and declared in `pubspec.yaml`; avoid runtime `google_fonts` fetching.

## 7. Open questions

- Urdu script for UI: Naskh, Nastaliq or both (§3).
- Do these colours read as warm and safe to families in Faisalabad, or too "app-like"? Show the
  sample screens during fieldwork.
- Is the green parrot the default companion in marketing and onboarding art?
- Contrast and readability in bright sunlight on a budget phone: test on a real device.
