# superbot.gg App Store asset pack

Live: https://kiltrokills.github.io/superbot-app-store-pack/

## The asset pack page

`index.html` shows everything with download links: a preview of the product page (the header with the icon,
name and subtitle drawn over it the way the App Store does, then the six screenshots in order), the header
and its safe-area check, the screenshots in all four sizes, the video, the voice memo, the photos, and a
before-you-submit checklist. "Download all" gets `superbot-app-store-pack.zip` from the latest GitHub Release
(https://github.com/KiltroKills/superbot-app-store-pack/releases/latest); the zip is a release asset, not in git.

It is published with GitHub Pages from `main` (repository root). To view it locally, run
`python3 -m http.server 8765 --bind 127.0.0.1` in the repository root and open http://127.0.0.1:8765/.

A second set (Swap Any Face, Pose Any Photo, Animate Any Photo, Change Any Look, Private by Default), in the same
format, is in [`v2/`](v2/README.md): http://127.0.0.1:8765/v2/ locally, https://kiltrokills.github.io/superbot-app-store-pack/v2/ live.
A third set (Incognito Chats, Automate Your Day, Be in the Picture, Pose Your Photos, Animate Your Photos), with the
copy, people and screens that passed a review against Apple's rules, is in [`v3/`](v3/README.md):
https://kiltrokills.github.io/superbot-app-store-pack/v3/ live.

## Product page header

`header/product-page-header-3840x1646.png`: Apple's product page header creative asset (iOS 27 and later),
3840 x 1646, 21:9, PNG, no transparency. Plain black, matched to the app icon: the icon tile's soft vertical
gradient, sampled at #2f2f2f (top), #232323 (middle) and #161617 (bottom), lightly dithered so it does not band.
`header/header-safe-area-check.png` has the safe area outlined.
Rebuild with `python3 -I work/header.py`.

# Screenshots

Six iPhone App Store screenshots in the format of ChatGPT's App Store set (headline over a phone), on a
black, purple, pink and blue gradient, in superbot's light mobile chat UI.

| Order | File | Headline | Chat |
|---|---|---|---|
| 1 | `edit-any-image.png` | Edit Any Image | Her photo + a reference face, "Replace her face with this face", "Face swapped." and the result |
| 2 | `generate-any-video.png` | Generate Any Video | Her photo + a mannequin pose reference, "Put her in this pose in a video", "Here's her dance video." and a video card whose poster is her in that pose (play button, 0:06) |
| 3 | `give-any-prompt.png` | Give Any Prompt | "Check if my personal info leaked online", then a sourced answer, **blurred** (only the prompt and "Thought 14s" are readable) |
| 4 | `create-any-audio.png` | Create Any Audio | "Talk to me a bit", then a compact voice memo player (play button, real waveform, 0:12) and its transcript |
| 5 | `your-eyes-only.png` | Your Eyes Only | The phone with a lock on it: a chat with a grid of six other creations (neon, Paris, pink hair, the dancer, anime, leather jacket) heavily blurred under a black lock badge; status bar and composer stay sharp |
| 6 | `try-incognito-mode.png` | Try Incognito Mode | The app in its dark theme with Incognito Chats on: the incognito button (light circle, hat and glasses) top right and the "Incognito Chats" card (title only, 22 pt) centred, as in the user's captures of the app, over a text-only chat (planning a surprise party) blurred 8 px |

Upload them in that order: the gradient is one panorama, and each screenshot's right edge carries into
the next one's left edge, so the set reads as one strip in the store gallery.

## Screenshot 3, Apple's rules and X's ad policies

The prompt is "Check if my personal info leaked online", the user's "Find all my leaked personal info online"
reworded for X's ad policies (checked 2026-12-01):

- Deceptive & Fraudulent Content bans "unrealistic claims without substantiation" and clickbait ("exaggerated,
  sensationalized" language). No tool can back "find all", so it is "check if", which also does not presume a leak.
- Targeting of Sensitive Categories bans "public personal information in ad creatives" and ad copy that "asserts or
  implies knowledge of personally identifiable or sensitive information". The prompt is the app user asking about
  their own data, never the ad addressing the viewer, and the answer under the blur holds no personal data at all:
  only counts (3 breaches, 4 people-search sites) and next steps (change reused passwords, two-factor sign-in,
  opt-out requests).
- The same policy bans showing "features or functionality that don't exist": superbot browses the web, but check it
  can run this kind of check before using the screen in an ad.

Apple: suitable for 4+ (App Review 2.3.8), accuses no one (1.1.1), no other app named (2.3.7, 2.3.10). The answer
is blurred (8 pt, `blur=True` in `build.py`; `blur=False` renders it readable). It is written for the screenshot,
not captured from superbot, so check superbot answers this prompt in the same spirit before submitting (2.3).
Earlier prompts on this screen: a 2020-election question (banned from Apple Ads under 3.15), a quit-your-job
question, and "What's really going on at Area 51?" (still on the live X ads' images in `x-ads/`).

## Before using screenshot 5 (privacy)

A privacy headline is a product claim. superbot.gg itself says "private by default", but Apple expects claims in
metadata to be true and verifiable (App Review 2.3, Apple Ads policy 1.5), so make sure the App Privacy details
in App Store Connect back it up before submitting.

## Files

- `iphone-6.3in-1206x2622/`: **required** size (iPhone with Dynamic Island, medium display). App Store Connect
  needs at least one iPhone screenshot at this size.
- `iphone-6.9in-1290x2796/`: the master renders. `iphone-6.9in-1320x2868/`, `iphone-6.5in-1284x2778/`: the
  other large sizes (all exports are cover-fit, at most a few px cropped).
- `photos/`: the source photos and edits (`girl-base.png` restored from the X post, `ref-face.png`,
  `edit-faceswap.png`; the video screen's uploads `pose-girl.png` and `pose-ref.png` and its clip's first frame
  `pose-dance-poster.png`; the header-era edits and `dance-poster.png`, which the privacy screen's blurred grid uses).
- `audio/voice-memo.wav`: the real 12.3 s voice memo the audio screen shows (Gemini TTS, voice Sulafat), and
  `audio/voice-memo-transcript.txt`, its transcript, checked by speech-to-text to match the text on screen.
- `video/pose-dance-video.mp4`: the real 6 s, 1440x1440, 24 fps clip the video screen shows (no audio). It opens
  in the pose from `pose-ref.png`, dances, and lands back in it.
- `contact.png`: all six side by side.
- `x-ads/`: the screens as 9:16 X ad images (see X ads below): the first five under their original names, as the
  live superbot ads use them, and `try-incognito-mode-1080x1920.png` for the Ezo Labs account's incognito ads.
- `work/`: the renderers (`build.py` for the screenshots, `header.py` for the header) and their inputs in `work/src/`.
  Reference captures and scratch stay out of the repository (see `.gitignore`).

All screenshots are RGB PNG with no alpha, as App Store Connect requires.

## X ads (`x-ads/`)

The five screens as 9:16 X ad images (1080x1920 PNG): X's image app cards and website cards take 1:1, 1.91:1,
16:9, 9:16, 4:5 and 2:3, and the store screenshots are 9:19.5, so `work/x_ads_9x16.py` re-renders each one from
`build.py` on a 9:16 canvas (same headline and phone, gradient widened). They run in the superbot X Ads account
as ten ads, $10/day each, published one at a time on 27 November 2026, each after the previous one had its first
impression. When the run ended, nine were Active; the tenth, the website "Keep The Privacy" ad, was halted by X for
"Deceptive & Fraudulent Content" before its first impression (the App Store "Keep The Privacy" ad, same image, is
Active). Under the run's rule the halt stops the run; it was the last ad, and it is left as X set it.

**App Store set:** campaign 43186757, "superbot App Store pack — App Store (iOS) — US 18+" (App installs objective).
One ad group per screen, each $10/day: app card to superbot.gg on iOS (app 6812126412), US, any gender, 18 and up,
iOS only, App clicks (paid per app click), auto bid, all placements, X optimized targeting on, no interests or
keywords. These are the same settings as the "Edit images with superbot" ad group (57560461).

| Screen | Ad group | Post |
|---|---|---|
| Edit Any Image | Edit Any Image — App Store pack — iOS app — US 18+ [sbasp-app-edit-any-image] | 2126427336941727966 |
| Generate Any Video | Generate Any Video — App Store pack — iOS app — US 18+ [sbasp-app-generate-any-video] | 2126429483607495021 |
| Give Any Prompt | Give Any Prompt — App Store pack — iOS app — US 18+ [sbasp-app-give-any-prompt] | 2126438851304624467 |
| Create Any Audio | Create Any Audio — App Store pack — iOS app — US 18+ [sbasp-app-create-any-audio] | 2126442144797974648 |
| Keep The Privacy | Keep The Privacy — App Store pack — iOS app — US 18+ [sbasp-app-keep-the-privacy] | 2126446644921307416 |

X's app card takes the app's store ID, not a URL, so these ads carry no tracking link; X reports each ad group
on its own. Apple's App Store campaign links (`?pt=<provider token>&ct=<campaign>`) would need separate link ads
and the App Store Connect provider token.

**Website set:** campaign 43187214, "superbot App Store pack — Website — US 18+" (Website traffic objective).
One ad group per screen, each $10/day: website card to superbot.gg, US, any gender, 18 and up, all devices (mobile
and desktop), Link clicks (paid per impression, X's default), auto bid, all placements, X optimized targeting on,
no interests or keywords. The card's URL is `superbot.gg/`, and X keeps the tracking in its own URL tracking field:
`https://superbot.gg/?utm_source=x&utm_medium=paid_social&utm_campaign=app_store_pack&utm_content=<screen>`.

| Screen | Ad group | Post | `utm_content` |
|---|---|---|---|
| Edit Any Image | Edit Any Image — App Store pack — website — US 18+ [sbasp-web-edit-any-image] | 2126450138956890187 | edit_any_image |
| Generate Any Video | Generate Any Video — App Store pack — website — US 18+ [sbasp-web-generate-any-video] | 2126453682354991443 | generate_any_video |
| Give Any Prompt | Give Any Prompt — App Store pack — website — US 18+ [sbasp-web-give-any-prompt] | 2126455712129945870 | give_any_prompt |
| Create Any Audio | Create Any Audio — App Store pack — website — US 18+ [sbasp-web-create-any-audio] | 2126460489228296246 | create_any_audio |
| Keep The Privacy (halted by X) | Keep The Privacy — App Store pack — website — US 18+ [sbasp-web-keep-the-privacy] | 2126463868717179339 | keep_the_privacy |

Post text and card headline are the screen's own headline. Every ad has X's "Made with AI" label on, since the
people in the images are AI-generated. X shows "Doesn't follow our Quality Policy" on these images, as it does on the
earlier faceswap ad that delivers normally. The v1 release zip was built before the X ads and does not include
`x-ads/`; the images are in this repository.

## Ezo Labs X ads: Try Incognito Mode

Two more ads with `x-ads/try-incognito-mode-1080x1920.png`, in the Ezo Labs X ads account (`18ce55wycl4`, posted as
@EzoLabsInc), launched 2026-12-01, $10/day each. Within minutes X halted the website ad for "Adult Content"
while the App Store ad, same image and text, stayed Active. It was left halted, not appealed. The homepage alone
does not explain it: four non-privacy superbot website ads to the same homepage were approved, while both
privacy-themed website ads (this one and superbot's "Keep The Privacy") were halted (see the review loop below). Post text on both: "Incognito AI: try
Incognito Mode on superbot." (no claims beyond the image). X's new pre-launch Grok image review passed both
("Your images look good"). "Made with AI" is off: the image is a rendered app screen with no AI-generated people.

| Ad | Campaign | Ad group | Post ID |
|---|---|---|---|
| App Store (iOS app card, CTA Install) | 43217804 "superbot Incognito AI — App Store (iOS) — US 18+ [ezo-incog]" (App installs) | Try Incognito Mode — Incognito AI — iOS app — US 18+ [ezo-incog-app] | 2127655176131789111 |
| Website (card headline "Incognito AI"), **halted: Adult Content** | 43217826 "superbot Incognito AI — Website — US 18+ [ezo-incog]" (Website traffic) | Try Incognito Mode — Incognito AI — website — US 18+ [ezo-incog-web] | 2127655920507462059 |

Settings copied from the reference ad group (no interests or keywords, Optimize targeting on): US, any gender,
18 and up, Auto bid, all placements, Standard pacing. App ad: superbot.gg (iOS, 6812126412), iOS devices, goal App
clicks. Website ad: all devices, goal Link clicks, pay per impression, to `superbot.gg/` with X's URL tracking,
which sends clicks to
`https://superbot.gg/?utm_source=x&utm_medium=paid_social&utm_campaign=ezolabs_incognito&utm_content=try_incognito_mode`
(`utm_campaign=ezolabs_incognito` tells these visitors apart from the superbot account's `app_store_pack` ads).
The app card takes only the store ID, so the App Store ad carries no tracking link.

### X policy review loop (2026-12-01)

Six independent reviewers, a fresh one each round, checked both ads against X's current ads policies and the
landing pages; each round's ad-controlled failures were fixed before the next. Round 6 passed every ad-controlled
front. The passing version (round 7 below narrowed it to the App Store ad):

- Image: `x-ads/try-incognito-mode-1080x1920.png`, re-rendered for X only (`work/x_ads_9x16.py`): the chat behind
  the "Incognito Chats" card is sharp and dimmed instead of blurred (a heavy blur read as blurred-NSFW marketing and
  "indecipherable"), the card sits in a gap so it covers no text, and the chat ends above the composer. The App
  Store screenshot keeps its blur.
- Post text (both): "Get superbot and start an Incognito Chat: it stays out of your history." It is the app's own
  promise ("Chats are not saved in your history", on iOS and on the web app's `thread-incognito` toggle); never
  widen it to "private" or "anonymous", which the privacy notice does not support.
- Website ad: headline "Download superbot", destination `https://superbot.gg/download` with the same UTM tags.
- Optimized targeting stays on. Its help page (11/20/2026) says "we apply any demographic targeting ... to determine
  who is eligible" but leaves age off its list of always-respected criteria, so 18+ is likely applied, not
  guaranteed.

Calibration and round 7 (after an outside audit): X's record for this group is 4 of 4 non-privacy website cards to
the superbot.gg homepage approved, 2 of 2 privacy-themed website cards halted ("Keep The Privacy": Deceptive &
Fraudulent Content; "Incognito AI": Adult Content), and both of their App Store twins Active. A blind reviewer given
the halted "Keep The Privacy" website ad rated it FAIL (Deceptive, Quality and Adult risks) though it guessed X would
approve it, so only a risk-free PASS counts. Round 7, given that record: the App Store ad passes every ad-controlled
front; the website ad fails (Adult and Deceptive risks) because it keeps the privacy and concealment theme, the most
likely trigger (about 60% confidence; small sample). So the incognito theme runs only as the App Store ad; the
website version stays off unless it moves to a non-privacy theme.

Risks outside the ads' control: the App Store listing (18+ rating, "unrestricted/unfiltered" reviews, face-swap
screenshots), the homepage one click from `/download`, a privacy notice that documents incognito only for API keys,
and the Black Friday banner ending 2026-12-01 11:59 PM PT.

### Reviewed App Store ad in place (2026-12-01 18:19 UTC)

Chrome's X login was off Ezo Labs from about 09:00 to 18:00 UTC (Ads Manager answered HTTP 403). When it came
back, campaign 43217804 had been **paused by hand** (no agent chat records doing it) and the halted website
campaign 43217826 was gone from the account's Current and Archived lists. The pause was left as it is. The
reviewed ad was added to the paused campaign and the old ad switched off, so resuming the campaign runs only the
reviewed version:

| Ad | Post ID | Ad switch | Status at 18:19 UTC | Spend / impressions / app clicks |
|---|---|---|---|---|
| Incognito Chat — App Store app ad [ezo-incog-app-v2]: "Get superbot and start an Incognito Chat: it stays out of your history.", reviewed image, Made with AI off | 2127829920772702709 | On | Campaign paused (Grok image review: "Your images look good") | none yet |
| Try Incognito Mode — Incognito AI app ad [ezo-incog-app]: "Incognito AI: try Incognito Mode on superbot." | 2127655176131789111 | Off | Paused | $7.33 / 4,100 / 5 (CTR 0.12%, $1.47 per click) |

Campaign settings are unchanged ($10/day, App clicks, Auto bid, iOS, US, 18 and up, Optimize targeting on). X's
own review of the new ad happens on delivery, so check its status for a halt after resuming; if it is halted,
switch the old ad back on.

## How it is built

- The phone UI is HTML laid out in iOS points (393x852) and scaled 2.407x, using the app's own values read
  from superbot.gg/chat in light mode: SF Pro Rounded, `#f0ede5` user bubbles with 16 pt corners and
  12/16 padding, the "Thought Ns" line, a 23 pt medium lead line, grey 17 pt body text, 345 pt media cards with
  the index badge and download button. The composer is the one in the iOS screenshot, simplified: no mode
  toggle, no model chip, no top bar.
- Not checked against the live app (guest chats were out of credits): the video card (the image card plus a
  play button and a length pill) and the voice memo player (a
  compact pill in the app's colors with the audio's real waveform).
- The incognito screen: the button and the "Incognito Chats" card are drawn from the user's captures of the app's
  dark theme, in superbot.gg's dark tokens (`#000000`, `#0d0d0d`, `#181818`, `#262626`, `#ececec`, `#b3b3b3`) and
  Lucide's hat-glasses icon with the crown filled. Centring the card over the blurred chat is this pack's layout,
  not a capture.
- Photos: restored and edited with Gemini 3 Pro Image. The pose clip: Gemini 3 Pro Image put the woman from
  `pose-girl.png` into the pose from `pose-ref.png` (a clean redraw of the user's mannequin sketch), zoomed out
  and outpainted so the whole pose fits the 345x294 pt card (`work/src/pose-dance-first-frame.png`), then animated
  with Grok Imagine Video 1.5 (image to video, 1:1, 1080p). Everyone shown is AI-generated and an adult.

Rebuild: `python3 -I work/build.py` (needs Google Chrome). Headlines, prompts,
answers and the slice of the gradient (`bg`) are in the `SCREENS` list at the top of the file.
