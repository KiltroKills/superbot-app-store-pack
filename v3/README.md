# superbot.gg App Store asset pack, set 3

Live: https://kiltrokills.github.io/superbot-app-store-pack/v3/ (the first set is at `../`, the second at `../v2/`).

A third App Store screenshot set: the v2 layout (headline and subtitle over a phone, black at the top and lit
purple, pink and blue from below) with the copy, people and screens that passed an independent review against
Apple's rules. It replaces v2's nightclub styling, third-person prompts, "Any" headlines and "Private by Default"
claim. The review loop and every reviewer's report are in the superbot project's scratch run
`.tmp/mockups/app-store-screenshot-set-20261207-0156/` (variant 3, "Summit").

To view it locally, run `python3 -m http.server 8765 --bind 127.0.0.1` in the repository root and open
http://127.0.0.1:8765/v3/.

## Screenshots

Under every subtitle: "Uses credits · Subscription available" (the in-app purchase disclosure, App Review 2.3.2).

| Order | File | Headline | Subtitle | Chat |
|---|---|---|---|---|
| 1 | `incognito-chats.png` | Incognito Chats | Kept out of chat history | Dark theme, incognito button and "Incognito Chats" pill; three receipt photos, "Turn these receipts into an expense sheet", "Done. Here's your expense sheet." and an Expenses.csv file card |
| 2 | `automate-your-day.png` | Automate Your Day | Ask once, it runs daily | "Every morning at 8, send me the weather", "Done. I'll send it every day at 8:00 AM." and a "Morning weather / Every day · 8:00 AM" schedule card |
| 3 | `be-in-the-picture.png` | Be in the Picture | Your selfie, a new scene | His selfie + an empty summit photo, "Put me in this photo", "Done." and him on that summit |
| 4 | `pose-your-photos.png` | Pose Your Photos | Show a pose, get the shot | His selfie + the v2 mannequin sketch (hands on hips, legs crossed), "Pose me like this", "Done." and him in that pose in a park |
| 5 | `animate-your-photos.png` | Animate Your Photos | Stills become video | His park photo, "Make me cheer", "Here's your video." and a video card whose poster is a frame of the real clip (play button, 0:05) |

Upload them in that order: the background is one panorama, so the set reads as one strip. The first three show in
search results, and two of them show the assistant (2.3, the core experience), not photo edits.

## What the review asked for, and where it shows

- **4+ metadata (2.3.8):** one fully clothed adult in daylight scenes; no club lighting, revealing outfits or
  glamour poses.
- **Your own photo (1.2, DPLA privacy and publicity):** every prompt is first person ("Put me", "Pose me", "Make
  me"), and the scene photo has nobody else in it. No face swap onto another person.
- **No unverifiable claims (2.3.1(a), 2.3.7, Apple Ads 1.5):** no "Any" in any headline; no "Private by Default"
  (the listing says Smart Routing is on by default), only "Kept out of chat history", which is what the app's
  release notes say Incognito does.
- **Purchases (2.3.2, 2.3.7):** the credits and subscription line on every screen, with no price and no "free".
- **Show the app in use (2.3.3):** the incognito chat is sharp, not blurred, and does a task the phone does on its
  own (no desktop app needed).
- **No third-party marks (5.2.1):** plain clothes and props, a neutral table icon on the file card (not a
  spreadsheet brand's icon).

## Before submitting

- **Real features.** The results were generated for these screenshots, not captured from superbot. Check the
  iPhone build you submit does each one, with this UI: receipts to a CSV in an incognito chat, a daily automation
  from chat, a selfie put into a photo, a pose copied from a drawing, a video from a photo, the "Thought for Ns"
  line, the numbered result badge and download button (App Review 2.3, 2.3.1(a)).
- **The purchase line.** "Uses credits · Subscription available" is only true if every feature shown uses credits
  and the subscription is an in-app purchase visible to the reviewer (2.1(b), 3.1.1). If a feature needs a paid
  plan, say that on its screenshot.
- **Incognito.** Keep the wording this narrow. Check incognito chats stay out of history on every device and the
  web, and that sharing with third-party AI is disclosed with permission (5.1.2(i)).
- **Safeguards.** The photo features invite App Review to test edits of other people and revealing-outfit prompts:
  filtering, Report, blocking and contact details must work (1.2).
- **Rights.** Keep this record: the man, the summit, the park and the receipts are AI-generated; the mannequin
  sketch is v2's generated drawing (2.3.9, Apple Ads 1.4).
- **No other apps** named in screenshots, captions or the header (2.3.7, 2.3.10).

## Files

- `iphone-6.3in-1206x2622/`: **required** size (iPhone with Dynamic Island, medium display).
- `iphone-6.9in-1290x2796/`: the master renders. `iphone-6.9in-1320x2868/`, `iphone-6.5in-1284x2778/`: the
  other large sizes, cover-fit from the masters.
- `header/`: the product page header, the same as v2 and the first set.
- `video/cheer-video.mp4`: the real 5 s, 1440x1440, 24 fps clip the Animate Your Photos screen shows (no audio).
  Its first frame is `photos/cheer-still.png`; the screenshot's poster is its frame at 2.6 s
  (`photos/cheer-poster.png`).
- `photos/`: every photo the screens use, full size: the three receipts, `face.png` (his selfie), `scene.png`,
  `scene-result.png`, `pose-sketch.png`, `pose-result.png`, `cheer-still.png` and `cheer-poster.png`.
- `contact.png`: all five side by side.
- `work/`: the renderer (`build.py`), the exporter (`export.py`) and their inputs in `work/src/`.

All screenshots are RGB PNG with no alpha, as App Store Connect requires. There is no "Download all" zip for this
set yet: `python3 -I v3/work/export.py --zip` writes `superbot-app-store-pack-v3.zip` for a GitHub Release.

## How it is built

- Layout: v2's renderer, plus a third caption line (SF Pro Medium 46 px at 62% white), headlines that shrink to fit
  1190 px, a sharp dark incognito chat with the pill above the messages, and a file or schedule card under the
  answer (16 pt corners, a 46 pt icon tile, the table and clock glyphs from Lucide).
- Photos: Gemini 3 Pro Image (2K). `face.png` from the reviewed mockup's man as an identity reference; the summit,
  pose and park photos from `face.png` (the pose from `pose-sketch.png` too); the receipts generated with print
  too small to read.
- Video: Grok Imagine Video 1.5, image to video from `cheer-still.png`, 1:1, 1080p (delivered at 1440x1440), 5 s,
  no audio, MP4 set to fast start.
- Everyone shown is AI-generated and an adult.

Rebuild: `python3 -I v3/work/build.py` (needs Google Chrome), then `python3 -I v3/work/export.py`. Headlines,
subtitles, the caption line and prompts are at the top of `build.py`.
