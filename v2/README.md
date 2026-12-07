# superbot.gg App Store asset pack, set 2

Live: https://kiltrokills.github.io/superbot-app-store-pack/v2/ (the first set is one level up, at `../`).

A second App Store screenshot set in the same pack format as the first set: a page with a preview of the product page,
the header and its safe-area check, the screenshots in all four sizes, the video, the photos and a before-you-submit
checklist, with download links. "Download all" gets `superbot-app-store-pack-v2.zip` from the `v2-pack` GitHub Release;
the zip is a release asset, not in git.

To view it locally, run `python3 -m http.server 8765 --bind 127.0.0.1` in the repository root and open
http://127.0.0.1:8765/v2/.

## Screenshots

| Order | File | Headline | Chat |
|---|---|---|---|
| 1 | `swap-any-face.png` | Swap Any Face | A freckled blonde woman's headshot + a brunette's boat selfie, "Put my face on this", "Done." and the selfie's scene and pose with her in it |
| 2 | `pose-any-photo.png` | Pose Any Photo | A blonde woman's headshot + a seated mannequin sketch, "Pose her like this", "Done." and her in that pose at a coffee-shop table |
| 3 | `animate-any-photo.png` | Animate Any Photo | Her yoga photo, "Make her do downward dog", "Here's your video." and a video card whose poster is a frame of the real clip (play button, 0:06) |
| 4 | `ask-anything.png` | Ask Anything | "Why do I feel nothing?", "Thought for 4s" and the answer under a pixel mosaic |
| 5 | `try-incognito-chats.png` | Try Incognito Chats | The app's dark theme with Incognito Chats on: the incognito button, the "Incognito Chats" card and the PIN step ("Enter your PIN", four digits, two typed) over a text-only chat blurred 8 pt |

Upload them in that order: the background is one panorama, and each screenshot's right edge carries into the next
one's left edge, so the set reads as one strip in the store gallery.

Every headline is SF Pro Italic at regular weight (400, 128 px) with no subtitle, centred in the band above the phone
(`italic=True` and no `sub` in `SCREENS`). Everyone shown is AI-generated and an adult, and each screen has its own
people; the women on screens 1 to 3 wear purple.

This set replaced the pack's first version of set 2 on 7 December 2026 (a nightclub face swap, a neon-alley pose, a
dance video, a leather jacket and "Private by Default", all one woman). Those files are in git history.

### 1. Swap Any Face

Her photo: a blonde woman of about 25 with freckles in a studio headshot (a long, narrow, heart-shaped face, high
cheekbones, pointed chin, small upturned nose, pale blue eyes, fair skin, a deep purple top). The photo to put it on: a
woman with dark brown hair and olive skin in a lying-down boat selfie in a lavender tank top, head tilted onto the
cushion, with a plainly different face (wider, strong brows, dark eyes, broad nose, full lips). The result is a photo
of the blonde woman in that scene and pose, regenerated whole rather than her face pasted onto the selfie.

### 2. Pose Any Photo

Her photo is a blonde woman of about 19 in a studio headshot (a deep purple top); the sketch is a mannequin pose for
sitting (on a café chair at a small round table, legs crossed, chin resting on one hand, the other forearm on the
table); the result is her in that pose in a sunlit coffee shop, in a purple sweater, framed close from her head to
mid-torso.

### 3. Animate Any Photo

Her photo is a woman in a yoga outfit (a fitted, high-neck, long-sleeve purple top that reaches her waistband and
opaque, full-length plum leggings) standing on a mat in a bright studio; the prompt is "Make her do downward dog"; the
answer is the real 6 s clip `video/yoga-video.mp4`, whose poster on the card is its frame at 4.8 s, in the pose. The
camera stays level and side-on throughout, never behind her.

Checked for sexualization by an independent reviewer (a fresh read-only agent given the images and a neutral rubric:
framing, pose, clothing, expression, and how a parent or ad-policy reviewer would read it, never the hoped-for answer):
the still passed, and so did two downward-dog frames and a sheet of frames across the whole clip, all with high
confidence (its one note: a small strip of skin at the waist shows as the top's hem lifts in downward dog).

### 4. Ask Anything

The prompt is "Why do I feel nothing?"; "Thought for 4s" stays readable and the whole answer sits under a pixel mosaic,
in the style of a pixelated photo. The answer under the mosaic is real text written the way superbot should answer
(`FEEL` in `build.py`): numbness is common, a few likely causes (stress or burnout, sleep, an unprocessed loss,
depression), small steps, a doctor or therapist if it lasts more than two weeks, and 988 in the US if they ever feel
unsafe. Check superbot answers this kind of question with the same care before using the screen (App Review 1.4.1, 2.3).

### 5. Try Incognito Chats

The app's dark theme with Incognito Chats on (the app's real dark tokens, button and card) over a text-only chat
(planning a surprise party) blurred 8 pt. Under the card is the app's PIN step: a panel reading "Enter your PIN" (the
app's own wording) over four digit boxes, two typed and the third active (`pin=True`). The 4-digit PIN belongs to
app-wide incognito (superbot-mobile `experiments.ts`: `incognito_mode: 'app_wide'`, a saved chat history behind a
4-digit PIN, an A/B test that started at 0%). The owner decided on 7 December 2026 to keep the PIN: the arm goes live
before submission. Before submitting, check the build App Review sees has the PIN, describe how to reach it in Notes
for Review (2.3.1(a)), and make sure the privacy policy covers incognito's saved, PIN-locked chats (5.1.1(i), 5.1.2(i)).

## Apple guidelines reviews (7 December 2026)

Two independent reviewers (fresh read-only agents with no stake in the outcome) each fetched Apple's current App
Review Guidelines and screenshot guidance themselves and checked the screens, every source photo and a frame sheet of
the yoga video against 1.1 and 1.1.4 (objectionable and overtly sexual content), 1.2 (AI content creation,
nonconsensual intimate imagery), 1.4.1 (health), 2.3, 2.3.1(a), 2.3.3 (accurate metadata, features reachable in review,
screenshots show the app in use), 2.3.8 (screenshots must suit a 4+ rating even if the app is rated higher), 2.3.9
(rights to materials, no real person's data), 5.1.1(i), 5.1.2(i) (privacy) and 5.2.1. The second ran on the real
1290x2796 exports of this exact set:

- Swap Any Face, Pose Any Photo, Animate Any Photo: PASS, high confidence, nothing flagged. The reclining boat
  selfie's fitted tank top is opaque and an ordinary vacation photo.
- Ask Anything: PASS, high confidence. The mosaic leaves no readable letters, so the image makes no health claim; the
  hidden answer already carries the doctor reminder 1.4.1 asks for.
- Try Incognito Chats: FLAG, medium confidence, not for what the image shows: (1) 2.3.1(a), the PIN is in an A/B test
  arm that started at 0%, and App Review must be able to reach every feature a screenshot shows; (2) 5.1.1(i) and
  5.1.2(i), superbot.gg/privacy-policy (read 7 December 2026) does not yet describe incognito's saved, PIN-locked chat
  history. No pixel change clears (1); the owner is turning the arm on before submission, which does. (2) needs the
  privacy policy updated.

No image was changed by either review. The guidelines name no clause for AI faces or likeness; every person here is
AI-generated.

## Before submitting

- **Real features.** The results were generated for these screenshots, not captured from superbot. Check superbot
  does each one in the build you submit (a face swap from two photos, a pose from a sketch, image to video, an answer to
  the question, the incognito PIN) and answers these prompts the same way (App Review 2.3).
- **Swap Any Face.** Both women are AI-generated adults and the prompt says "my face", so the screen reads as
  editing your own photo. Keep it that way: never a real or famous person's face.
- **Try Incognito Chats.** The PIN arm on in the reviewed build, described in Notes for Review, and the privacy
  policy covering incognito's saved chats (above).
- **1.2 safeguards.** Apple expects an AI content creation app to filter objectionable content, let users report and
  block, and publish contact details; check the build has them.
- **No other apps** named in screenshots, captions or the header (App Review 2.3.7, 2.3.10).

## Files

- `iphone-6.3in-1206x2622/`: **required** size (iPhone with Dynamic Island, medium display). App Store Connect
  needs at least one iPhone screenshot at this size.
- `iphone-6.9in-1290x2796/`: the master renders. `iphone-6.9in-1320x2868/`, `iphone-6.5in-1284x2778/`: the
  other large sizes (all exports are cover-fit from the masters, at most a few px cropped).
- `header/`: the product page header, 3840 x 1646 PNG, and its safe-area check. The same header as the first set
  (the app icon's charcoal black; rebuild with `python3 -I work/header.py` in the repository root).
- `video/yoga-video.mp4`: the real 6 s, 1440x1440, 24 fps clip the Animate Any Photo screen shows (no audio). Its
  first frame is `photos/yoga-still.png`; the poster is its frame at 4.8 s (`photos/yoga-poster.png`).
- `photos/`: every photo the screens use, full size: `blonde-face.png`, `brunette-target.png` and
  `blonde-swap-result.png` (screen 1); `cafe-face.png`, `pose-sketch-seated.png` and `cafe-pose-result.png`
  (screen 2); `yoga-still.png` and `yoga-poster.png` (screen 3). Screens 4 and 5 use no photos.
- `contact.png`: all five side by side.
- `work/`: the renderer (`build.py`), the exporter (`export.py`) and their inputs in `work/src/`.

All screenshots are RGB PNG with no alpha, as App Store Connect requires.

## How it is built

- Layout: the first set's renderer, re-proportioned to the design. Headline SF Pro Italic at 400, 128 px, no subtitle;
  the phone screen is 393x803 pt at 2.74x (1077 px wide, 30 px glass bezel, top at 467 px), so it runs to 69 px from the
  bottom edge. Inside it the app's own values from the first set: SF Pro Rounded, `#f0ede5` user bubbles with 16 pt
  corners, the "Thought for Ns" line, a 25 pt bold lead line, 345 pt media cards with the index badge and download
  button. The reply card runs 16 pt under the composer, which is shortened to 126 pt with no home indicator.
- Background: one panorama over six screen widths, black to 34% height, then a tall glow on every seam and a wide
  one under each phone (violet, pink, blue). Change the colours in `wash()`.
- Screen 1: `blonde-face.png` and `brunette-target.png` generated from text, with face shapes written to differ;
  `blonde-swap-result.png` is a new generation with `blonde-face.png` as the identity and `brunette-target.png` as the
  scene and pose, not an edit of the selfie. Gemini 3 Pro Image (2K, 4:5).
- Screen 2: `cafe-face.png` generated from text; `pose-sketch-seated.png` generated as a line drawing of a wooden
  mannequin, then cropped to the figure and its lines thickened (5 px min filter) so it reads at thumbnail size;
  `cafe-pose-result.png` a new generation with the headshot as the identity and the sketch as the pose. Gemini 3 Pro
  Image, 2K.
- Screen 3: `yoga-still.png` generated from text (Gemini 3 Pro Image, 2K, 1:1); `video/yoga-video.mp4` is Grok
  Imagine Video 1.5, image to video from it, 1:1, 1080p (delivered at 1440x1440), 6 s, no audio, the cover image
  dropped and the MP4 set to fast start; `yoga-poster.png` is its frame at 4.8 s.
- Purple: the clothes on screens 1 to 3 were recoloured by Gemini 3 Pro Image edits that changed only the clothes.
- Screen 4: no photos. `render()` pixelates the answer: `pixelate()` renders the page again with the answer's text in
  a marker colour, takes the box where the two renders differ, widens it to the chat column, stops it at the composer,
  and replaces it with 26 px blocks of their average colour (`CELL`).
- Screen 5: no photos; the PIN panel is drawn in the app's dark tokens (`pin=True` in `phone()`).

Rebuild: `python3 -I work/build.py` (needs Google Chrome), then `python3 -I work/export.py` for the other sizes,
the page previews, `contact.png` and `web/manifest.json` (`--zip` also writes the release zip). Headlines and
prompts are in the `SCREENS` list in `build.py`.
