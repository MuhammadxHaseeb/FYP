# The Car Wash Bridge — Punjabi dub

Vertical short, 1080x1920 @30, ~53s. **Punjabi audio, English captions.**

A dub test for the Voice Design voice `HMi426IyGK7aEqANcVdJ` ("Punjabi Male 01",
conversational male Punjabi speaker from Pakistan), run over the finished visuals of
`test-03-claude` so no image generation cost is incurred.

**Art style:** inherited — clean modern flat-design illustration, soft gradients, warm
cinematic lighting, semi-realistic proportions, subtle grain texture.

**Arc:** unchanged from the English cut. Casual curiosity watching a friend's video call,
through the discovery of a real business gap, landing on hopeful ambition — two friends
building a bridge between countries.

## Why this is a separate project

The images in `media/projects/test-03-claude/` are paid and non-reproducible, so this
project **references them in place** rather than copying them. `Test05Punjabi.tsx` uses
`staticFile('projects/test-03-claude/...')` paths directly. This is a deliberate exception
to the one-folder-per-video media rule in CLAUDE.md — nothing here generates new pixels.
The English cut in `shorts/test-03-claude/` is untouched.

## The caption/audio split

`text` is English (what appears on screen), `tts` is Punjabi in Shahmukhi (what is spoken).
Because these differ, the VO module is generated with `--captions-from-text`, which emits
empty word arrays so `timeWords()` in `remotion/src/lib/shorts.tsx` estimates the English
words across each line's real measured Punjabi duration.

**Consequence:** line-level sync is exact; word-level highlight timing is approximate.
That is inherent to dubbing — the spoken words and the written words are not the same words.

## Beat sheet

| # | Beat | Image (from test-03-claude) | Caption — EN (`text`) | Spoken — PA (`tts`) |
|---|---|---|---|---|
| 1 | video-call-opens | b1-video-call-opens.jpg | My friend Markus is calling from Germany. | [curious] میرا یار مارکس جرمنی توں فون کر رہیا اے۔ |
| 2 | markus-shows-bay | b2-markus-shows-bay.jpg | He walks me through his car wash in Munich. | [happy] اوہ مینوں اپنی کار واش دکھا رہیا اے، [pause] میونخ وچ۔ |
| 3 | touchscreen-payment | b3-touchscreen-payment.jpg | Customers pay and pick a wash on a bright touchscreen. | [curious] گاہک سکرین تے پیسے دیندے نے [pause] تے اپنی واش چُندے نے۔ |
| 4 | back-office-paperwork | b4-back-office-paperwork.jpg | But behind the counter, it's all paper logs and spreadsheets. | [resigned] پر کاؤنٹر دے پچھے، [sighs] سارا کم کاغذاں تے چلدا اے۔ |
| 5 | markus-explains-gap | b5-markus-explains-gap.jpg | No booking app, no shared data, everything tracked by hand. | [nervous] نہ کوئی ایپ، نہ کوئی ڈیٹا، [slowly] سب کجھ ہتھ نال لکھیا جاندا اے۔ |
| 6 | sami-idea-spark | b6-sami-idea-spark.jpg | Listening from home, I feel an idea light up. | [excited] گھر بیٹھیاں، [pause] میرے ذہن وچ اک خیال جگیا۔ |
| 7 | digital-bridge-concept | b7-digital-bridge-concept.jpg | A simple system to connect his shop straight to us. | [hopeful] اک سوکھا سسٹم، [pause] جیہڑا اوہدی دکان نوں سِدھا سانوں جوڑ دیوے۔ |
| 8 | second-call-pitch | b8-second-call-pitch.jpg | I call Markus back and pitch him the plan. | [hopeful] میں مارکس نوں واپس فون کیتا [pause] تے ساری گل دسی۔ |
| 9 | markus-agrees-smiling | b9-markus-agrees-smiling.jpg | Markus grins. "Let's build this together." | [relieved] مارکس ہسیا۔ [chuckles] "چل، رل کے بناؤنے آں۔" |
| 10 | closing-bridge-image | b10-closing-bridge-image.jpg | Two friends, two countries, one line finally connected. | [proud] دو یار، دو ملک، [softly] تے اک لائن آخر جُڑ گئی۔ |

## Production notes

- Model **must** be `eleven_v3` — `eleven_multilingual_v2` has no Punjabi.
- Script choice is **Shahmukhi** (Pakistani Punjabi), matching the voice persona. ElevenLabs
  documents `pan` support via Gurmukhi, so Shahmukhi rendering is unverified and needs a
  listening pass. A Gurmukhi variant of every line is the fallback if it reads as Urdu.
- Beat `start` times are inherited from the English cut so the VO stays locked to the image
  Sequences. Punjabi lines may run longer; `gen_voice.py` will report `OVERFLOW` per line.
- No engagement-CTA outro — the video ends on the payoff line.
