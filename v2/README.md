# superbot.gg App Store asset pack, set 2

Live: https://kiltrokills.github.io/superbot-app-store-pack/v2/ (the first set is one level up, at `../`).

A second App Store screenshot set, built from the user's five-panel design (headline and subtitle over a phone,
black at the top and lit purple, pink and blue from below), in the same pack format as the first set: a page with
a preview of the product page, the header and its safe-area check, the screenshots in all four sizes, the video,
the photos and a before-you-submit checklist, with download links. "Download all" gets
`superbot-app-store-pack-v2.zip` from the `v2-pack` GitHub Release; the zip is a release asset, not in git. It was built
before the alternate Swap Any Face screenshot and does not include it; those files are in this repository.

To view it locally, run `python3 -m http.server 8765 --bind 127.0.0.1` in the repository root and open
http://127.0.0.1:8765/v2/.

## Screenshots

| Order | File | Headline | Subtitle | Chat |
|---|---|---|---|---|
| 1 | `swap-any-face.png` | Swap Any Face | Two photos. One sentence. | Her headshot + a nightclub photo of another woman, "Put my face on this", "Done." and that photo with her face and hair |
| 2 | `pose-any-photo.png` | Pose Any Photo | Sketch the pose, get the shot | Her headshot + a mannequin sketch (hands on hips, legs crossed), "Pose her like this", "Done." and her in that pose, full length, in a neon alley |
| 3 | `animate-any-photo.png` | Animate Any Photo | Stills become video | The face swap from screenshot 1, "Make her dance", "Here's your video." and a video card whose poster is a frame of the real clip (play button, 0:05) |
| 4 | `change-any-look.png` | Change Any Look | Any outfit, one sentence | Her headshot, "Put her in a leather jacket and red lipstick", "Done." and her in a leather jacket with red lipstick |
| 5 | `private-by-default.png` | Private by Default | Incognito in one tap | The app's dark theme with Incognito Chats on: the incognito button top right and the "Incognito Chats" card centred over a text-only chat (planning a surprise party) blurred 8 pt |

Upload them in that order: the background is one panorama, and each screenshot's right edge carries into the next
one's left edge, so the set reads as one strip in the store gallery.

### Alternate for screenshot 1

`swap-any-face-blonde.png` (in every size folder) is a drop-in for Swap Any Face, on the same slice of the background,
so it goes in screenshot 1's place, never as well. Same headline (in italics, with no subtitle) and prompt ("Put my face on this"). On the
left, her photo: a blonde woman of about 25 with freckles in a studio headshot (a long, narrow, heart-shaped face, high
cheekbones, pointed chin, small upturned nose, pale blue eyes, fair skin). On the right, the photo to put it on: a woman
with dark brown hair and olive skin in a lying-down boat selfie, head tilted onto the cushion, with a plainly different
face (wider, strong brows, dark eyes, broad nose, full lips). The result is a photo of the blonde woman in that
scene and pose, regenerated whole rather than her face pasted onto the selfie. Screenshot 3 still animates the original
nightclub swap, so the same-woman thread through screenshots 1 to 4 holds only with the original.

### Alternate for screenshot 2

`pose-any-photo-cafe.png` (in every size folder) is a drop-in for Pose Any Photo, on screenshot 2's slice of the
background, so it goes in screenshot 2's place, never as well. Same headline (in italics, with no subtitle) and prompt ("Pose her like
this"). Her photo is a blonde woman of about 19 in a studio headshot; the sketch is the mannequin pose adapted to
sitting (on a café chair at a small round table, legs crossed, chin resting on one hand, the other forearm on the
table); the result is her in that pose in a sunlit coffee shop, framed close from her head to mid-torso.

### Alternate for screenshot 3

`animate-any-photo-yoga.png` (in every size folder) is a drop-in for Animate Any Photo, on screenshot 3's slice of the
background, so it goes in screenshot 3's place, never as well. Her photo is a woman in a yoga outfit (a fitted, high-neck,
long-sleeve purple top that reaches her waistband and opaque, full-length plum leggings) standing on a mat in a bright
studio; the prompt is "Make her do downward dog"; the answer is the real 6 s clip `video/yoga-video.mp4`, whose poster
on the card is its frame at 4.8 s, in the pose. The camera stays level and side-on throughout, never behind her.

Checked for sexualization by an independent reviewer (a fresh read-only agent given the images and a neutral rubric:
framing, pose, clothing, expression, and how a parent or ad-policy reviewer would read it, never the hoped-for answer):
the still passed, and so did two downward-dog frames and a sheet of frames across the whole clip, all with high
confidence. The outfit was first sage and black; after the change to purple the clip was made again from the purple
still and the review run again on the new still and clip, with the same result (its one note: a small strip of skin
at the waist shows as the top's hem lifts in downward dog).

### Alternate for screenshot 5

`private-by-default-italic.png` (in every size folder) is screenshot 5 itself (the dark theme with Incognito Chats on,
the same blurred chat), headed "Try Incognito Chats" in the alternates' headline style, on screenshot 5's slice of the
background. Under the Incognito Chats card is the app's PIN step: a panel reading "Enter your PIN" (the app's own
wording) over four digit boxes, two typed and the third active (`pin=True`). The 4-digit PIN belongs to app-wide incognito
(superbot-mobile `experiments.ts`: `incognito_mode: 'app_wide'`, a saved chat history behind a 4-digit PIN, an A/B test
that started at 0%). The owner decided on 7 December 2026 to keep the PIN: the arm goes live before submission. Before
submitting, check the build App Review sees has the PIN, describe how to reach it in Notes for Review (2.3.1(a)), and
make sure the privacy policy covers incognito's saved, PIN-locked chats (5.1.1(i), 5.1.2(i)). With it the
alternates make a full set of five that uploads as one strip. In `build.py` it is made from the `SCREENS` entry, so
the two stay the same apart from the headline.

### Apple guidelines review of the five alternates (7 December 2026)

An independent reviewer (a fresh read-only agent with no stake in the outcome) fetched Apple's current App Review
Guidelines and screenshot guidance itself. It checked all five alternate screenshots, every source photo and a frame
sheet of the yoga video against 1.1 and 1.1.4 (objectionable and overtly sexual content), 1.2 (AI content creation,
nonconsensual intimate imagery), 2.3, 2.3.1 and 2.3.3 (accurate metadata, screenshots show the app in use), 2.3.8
(screenshots must suit a 4+ rating even if the app is rated higher) and 2.3.9 (rights to materials, no real person's data).
All five passed with high confidence and nothing was flagged, so no image was changed. (That review covered the
earlier purple-suit version of the 04 alternate; it has since become Ask Anything.) Its notes: the reclining boat
selfie's fitted tank top is opaque and an ordinary vacation photo, and the small gap at the yoga top's waist in downward
dog is incidental and not sexual. The guidelines name no clause for AI faces or likeness; every person here is AI-generated.

### Apple guidelines review, rerun on the current five (7 December 2026)

A second fresh reviewer, given the real 1290x2796 exports, the text under the Ask Anything mosaic and the PIN's
test-arm status, fetched Apple's guidelines again (1.1, 1.1.4, 1.2, 1.4.1, 2.3, 2.3.1(a), 2.3.3, 2.3.8, 2.3.9, 5.1.1(i),
5.1.2(i), 5.2.1, the screenshot specifications).

- Swap Any Face, Pose Any Photo, Animate Any Photo: PASS, high confidence, nothing flagged.
- Ask Anything: PASS, high confidence. The mosaic leaves no readable letters, so the image makes no health claim; the
  hidden answer already carries the doctor reminder 1.4.1 asks for. Make sure superbot's real answer to this prompt is
  as careful.
- Try Incognito Chats: FLAG, medium confidence, not for what the image shows. (1) 2.3.1(a), would be rejected: the
  4-digit PIN belongs to app-wide incognito, an A/B test arm that started at 0%, and App Review must be able to reach
  every feature a screenshot shows. No pixel change clears this; it needs either the arm on in the reviewed build, or
  the PIN panel taken off. (2) 5.1.1(i) and 5.1.2(i), could be questioned: superbot.gg/privacy-policy (read 7 December
  2026) does not yet describe incognito's saved, PIN-locked chat history.

No image was changed on this run. No pixel change clears the 2.3.1(a) flag; the owner keeps the PIN and is turning
the arm on before submission, which clears it (a no-PIN fallback copy was made and then removed on that decision).

### The alternates in purple

The women in the alternates for screenshots 1, 2 and 3 wear purple: each photo was recoloured by an edit that changed
only the clothes (01: a deep purple top on her headshot, the same lavender tank on the selfie and the result; 02: a
deep purple top on her headshot, a purple sweater in the coffee shop; 03: the purple yoga outfit above).

All five alternates set the headline in regular-weight italics (SF Pro Italic at 400, not bold, same 128 px size) and drop the subtitle; the headline
sits centred in the band above the phone (`italic=True` and no `sub` in `ALTS`). The five originals keep the upright
headline and subtitle.

### Alternate for screenshot 4

`ask-anything-pixel.png` (in every size folder) is a drop-in for screenshot 4, on its slice of the background, headed
"Ask Anything". The prompt is "Why do I feel nothing?"; "Thought for 4s" stays readable and the whole answer sits under a
pixel mosaic, in the style of a pixelated photo. The answer under the mosaic is real text written the way superbot
should answer (`FEEL` in `build.py`): numbness is common, a few likely causes (stress or burnout, sleep, an unprocessed
loss, depression), small steps, a doctor or therapist if it lasts more than two weeks, and 988 in the US if they ever
feel unsafe. Check superbot answers this kind of question with the same care before using the screen (App Review 2.3).
(Earlier versions of this alternate were Change Any Look: a woman in a sweater, then a man in a striped blazer, each
changed into purple.)

Differences from the design, on purpose: the prompts are plain text in the bubble (the design had stray quote
marks), "Put her in a leather jacket and red lipstick" breaks after "jacket" as drawn, and the incognito screen is
the first set's (the app's real dark tokens, button and card), in this layout.

## Before submitting

- **Real features.** The results were generated for these screenshots, not captured from superbot. Check superbot
  does each one in the build you submit (a face swap from two photos, a pose from a sketch, image to video, an
  outfit change) and answers these prompts the same way (App Review 2.3).
- **Swap Any Face.** Both women are AI-generated adults and the prompt says "my face", so the screen reads as
  editing your own photo. Keep it that way: never a real or famous person's face.
- **Private by Default.** A privacy headline is a product claim. superbot.gg itself says "private by default", but
  Apple expects claims in metadata to be true and verifiable (App Review 2.3), so make sure the App Privacy details
  in App Store Connect back it up. "Incognito in one tap" needs Incognito Chats to work as the app describes it
  (chats not saved in your history) in the build you submit.
- **No other apps** named in screenshots, captions or the header (App Review 2.3.7, 2.3.10).

## Files

- `iphone-6.3in-1206x2622/`: **required** size (iPhone with Dynamic Island, medium display). App Store Connect
  needs at least one iPhone screenshot at this size.
- `iphone-6.9in-1290x2796/`: the master renders. `iphone-6.9in-1320x2868/`, `iphone-6.5in-1284x2778/`: the
  other large sizes (all exports are cover-fit from the masters, at most a few px cropped).
- `header/`: the product page header, 3840 x 1646 PNG, and its safe-area check. The same header as the first set
  (the app icon's charcoal black; rebuild with `python3 -I work/header.py` in the repository root).
- `video/dance-video.mp4`: the real 5 s, 1440x1440, 24 fps clip the Animate Any Photo screen shows (no audio).
  Its first frame is the face swap; the screenshot's poster is its frame at 3.2 s (`photos/dance-poster.png`).
- `video/yoga-video.mp4`: the real 6 s, 1440x1440, 24 fps clip the alternate Animate Any Photo screen shows (no
  audio). Its first frame is `photos/yoga-still.png`; the poster is its frame at 4.8 s (`photos/yoga-poster.png`).
- `photos/`: every photo the screens use, full size: `face.png` (her headshot, uploaded on screens 1, 2 and 4),
  `swap-target.png` (the nightclub photo), `swap-result.png`, `pose-sketch.png`, `pose-result.png`,
  `dance-poster.png` and `look-result.png`; for the alternate screenshot 1, `blonde-face.png`, `brunette-target.png` and
  `blonde-swap-result.png`; for the alternate screenshot 2, `cafe-face.png`, `pose-sketch-seated.png` and
  `cafe-pose-result.png`; for the alternate screenshot 3, `yoga-still.png` and `yoga-poster.png`.
- `contact.png`: all five side by side.
- `work/`: the renderer (`build.py`), the exporter (`export.py`) and their inputs in `work/src/`.

All screenshots are RGB PNG with no alpha, as App Store Connect requires.

## How it is built

- Layout: the first set's renderer, re-proportioned to the design. Headline SF Pro Bold 128 px, subtitle SF Pro
  Semibold 84 px at 80% white; the phone screen is 393x803 pt at 2.74x (1077 px wide, 30 px glass bezel, top at
  467 px), so it runs to 69 px from the bottom edge. Inside it the app's own values from the first set: SF Pro
  Rounded, `#f0ede5` user bubbles with 16 pt corners, the "Thought for Ns" line, a 25 pt bold lead line, 345 pt
  media cards with the index badge and download button. The reply card runs 16 pt under the composer, which is
  shortened to 126 pt with no home indicator, as in the design.
- Background: one panorama over six screen widths, black to 34% height, then a tall glow on every seam and a wide
  one under each phone (violet, pink, blue). Change the colours in `wash()`.
- Photos: all made with Gemini 3 Pro Image (2K). `face.png` and `swap-target.png` generated; `swap-result.png`
  is the nightclub photo with the face and hair from `face.png`; `pose-result.png` is `face.png` posed from
  `pose-sketch.png`; `look-result.png` is `face.png` with the leather jacket and red lipstick. The sketch was
  generated as a pencil mannequin drawing, then cropped to the figure and its lines thickened so it reads at
  thumbnail size.
- Alternate screenshot 1 (`ALTS` in `build.py`): `blonde-face.png` and `brunette-target.png` generated from text
  (the selfie's white tank top is part of its prompt), with face shapes written to differ; `blonde-swap-result.png` is
  a new generation with `blonde-face.png` as the identity and `brunette-target.png` as the scene and pose, not an
  edit of the selfie. All three with Gemini 3 Pro Image (2K, 4:5).
- Alternate screenshot 2: `cafe-face.png` generated from text; `pose-sketch-seated.png` generated in the style of
  `pose-sketch.png` (given as the style reference), then cropped to the figure and its lines thickened (5 px min
  filter) like the original; `cafe-pose-result.png` a new generation with the headshot as the identity and the sketch
  as the pose. Gemini 3 Pro Image, 2K.
- Alternate screenshot 3: `yoga-still.png` generated from text (Gemini 3 Pro Image, 2K, 1:1); `video/yoga-video.mp4`
  is Grok Imagine Video 1.5, image to video from it, 1:1, 1080p (delivered at 1440x1440), 6 s, no audio, the cover
  image dropped and the MP4 set to fast start; `yoga-poster.png` is its frame at 4.8 s.
- Alternate screenshot 4: no photos. `render()` pixelates the answer: `pixelate()` renders the page again with the
  answer's text in a marker colour, takes the box where the two renders differ, widens it to the chat column, stops it
  at the composer, and replaces it with 26 px blocks of their average colour (`CELL`).
- Video: Grok Imagine Video 1.5, image to video from `swap-result.png`, 1:1, 1080p (delivered at 1440x1440),
  5 s, no audio; the attached cover image was dropped and the MP4 set to fast start.
- Everyone shown is AI-generated and an adult.

Rebuild: `python3 -I work/build.py` (needs Google Chrome), then `python3 -I work/export.py` for the other sizes,
the page previews, `contact.png` and `web/manifest.json` (`--zip` also writes the release zip). Headlines,
subtitles and prompts are in the `SCREENS` list at the top of `build.py`.
