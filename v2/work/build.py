"""Render the second superbot.gg App Store screenshot set (v2: Swap Any Face, Pose Any Photo, Animate Any
Photo, Change Any Look, Private by Default), from the user's five-panel design.

Same method as the first pack (../work/build.py): each screen is one HTML page (1290x2796 CSS px)
screenshotted by headless Chrome, and the phone screen is laid out in iOS points and scaled with CSS zoom, so
the chat UI keeps the app's own values (SF Pro Rounded, #f0ede5 bubbles with 16 pt corners, the composer).
What the design changes: a headline plus a subtitle, a larger phone (screen 393x803 pt at 2.74x) that runs
almost to the bottom edge, a bold lead line, the reply card running under the composer, and a darker
background whose purple, pink and blue glows sit low and along the edges.
"""
import html, json, os, subprocess, sys
from PIL import Image, ImageChops

WORK = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(WORK)               # v2/: the published pack
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
E = html.escape

W, H = 1290, 2796           # App Store 6.9" portrait, the master size
N = 6                       # slices in the panorama: five screens and one spare
ZOOM = 2.74                 # px per iOS point inside the phone
SCREEN_W, SCREEN_H = 393, 803
BEZEL = 30                  # px of glass around the screen
PHONE_TOP = 467             # px, the bezel's top edge

# The surprise-party chat behind the incognito card, as on the first pack's Try Incognito Mode screen.
PARTY = ['Keep it small and close to home, so nothing looks out of place.',
         ['Pick a Saturday she’s already free, and ask a friend to keep her busy until 7.',
          'Invite 12 of her favorite people in a group chat she isn’t in.',
          'Order her favorite cake and hide it at a neighbor’s.',
          'Have everyone park around the corner and wait with the lights off.'],
         'On the day:',
         ['Text her friend “on our way” as a signal, so everyone hides.',
          'Lights on and a big “surprise” the second she opens the door.'],
         'Want me to write the invite message?']

# The answer behind the Ask Anything alternate's mosaic: unreadable on the screen, but written as superbot should answer.
FEEL = ['Feeling nothing is often the mind’s way of coping when things have been heavy for a while. Common reasons:',
        ['Stress or burnout that has gone on for weeks',
         'Too little sleep, food or time outside',
         'A loss or a change you haven’t had room to feel yet',
         'Depression, which often shows up as numbness rather than sadness'],
        'Small steps help: talk to someone you trust, get daylight and movement, and keep a simple routine.',
        'If it has lasted more than two weeks, a doctor or therapist can help. If you ever feel unsafe, call or text 988 '
        '(in the US) any time.',
        'Do you want to talk through what’s been going on lately? I’m here to listen.']

# Every person shown is AI-generated and an adult. The same woman (src/face.png) runs through screens 1 to 4.
SCREENS = [
    # Her headshot and a nightclub photo of another woman; the result is that photo with her face and hair.
    dict(id='swap-any-face', head='Swap Any Face', sub='Two photos. One sentence.',
         thumbs=['face', 'swap-target'], prompt='Put my face on this', thought='4s', lead='Done.',
         result='swap-result'),
    # Her headshot and a mannequin sketch (white on white, so it gets a hairline edge); the result is her in
    # that pose, full length, in a neon alley.
    dict(id='pose-any-photo', head='Pose Any Photo', sub='Sketch the pose, get the shot',
         thumbs=['face', 'pose-sketch'], thumb_edge=['pose-sketch'], prompt='Pose her like this', thought='4s',
         lead='Done.', result='pose-result'),
    # The face swap result from screen 1, animated: the card's poster is a frame of the real clip
    # (../video/dance-video.mp4, 5 s), with the play button and its length.
    dict(id='animate-any-photo', head='Animate Any Photo', sub='Stills become video',
         thumbs=['swap-result'], prompt='Make her dance', thought='4s', lead='Here’s your video.',
         result='dance-poster', duration='0:05'),
    dict(id='change-any-look', head='Change Any Look', sub='Any outfit, one sentence',
         thumbs=['face'], prompt='Put her in a leather jacket\nand red lipstick', thought='4s', lead='Done.',
         result='look-result'),
    # The app's dark theme with Incognito Chats on: the incognito button top right and the "Incognito Chats"
    # card centred over a text-only chat blurred 8 pt (the first pack's incognito screen, in this layout).
    dict(id='private-by-default', head='Private by Default', sub='Incognito in one tap', theme='dark', thumbs=[],
         prompt='Help me plan a surprise party for my sister', thought='4s',
         lead='Here’s a plan she won’t see coming.', body=PARTY, incognito=True),
]

# Alternates: a drop-in replacement for one screen, drawn on that screen's slice of the panorama (`slice`, 0-based),
# so it can be uploaded in that screen's place without breaking the strip. Rendered and exported with the set, never
# in the contact sheet.
ALTS = [
    # Every alternate's headline is set in SF Pro Italic with no subtitle, centred in the band above the phone.
    # The women in the 01, 02 and 03 alternates wear purple (recoloured from their first renders, nothing else changed).
    # Swap Any Face, alternate: a freckled blonde woman's studio headshot (long, narrow, heart-shaped face, pointed
    # chin, pale blue eyes, fair skin) and a brunette's boat selfie (olive skin, dark eyes, heavy brows, broad nose,
    # full lips: a plainly different face). The result is a
    # photo regenerated whole of the blonde woman in that scene and pose, not her face pasted onto the selfie.
    dict(id='swap-any-face-blonde', slice=0, head='Swap Any Face', italic=True,
         thumbs=['blonde-face', 'brunette-target'], prompt='Put my face on this', thought='4s', lead='Done.',
         result='blonde-swap-result'),
    # Pose Any Photo, alternate: a blonde woman of about 19 (studio headshot) and a mannequin sketch of the pose adapted
    # to sitting (at a café table, legs crossed, chin on one hand, the other forearm on the table). The result is her
    # in that pose in a coffee shop, framed close (head to mid-torso), generated whole from the headshot and the sketch.
    dict(id='pose-any-photo-cafe', slice=1, head='Pose Any Photo', italic=True,
         thumbs=['cafe-face', 'pose-sketch-seated'], thumb_edge=['pose-sketch-seated'], prompt='Pose her like this',
         thought='4s', lead='Done.', result='cafe-pose-result'),
    # Animate Any Photo, alternate: a woman in a purple yoga outfit (fitted long-sleeve top, opaque full-length plum
    # leggings) in a
    # bright studio, animated into downward dog. The card's poster is the real clip's frame at 4.8 s
    # (../video/yoga-video.mp4, 6 s). Still and clip frames were checked by an independent reviewer for sexualization.
    dict(id='animate-any-photo-yoga', slice=2, head='Animate Any Photo', italic=True,
         thumbs=['yoga-still'], prompt='Make her do downward dog', thought='4s', lead='Here’s your video.',
         result='yoga-poster', duration='0:06'),
    # Ask Anything, alternate: "Why do I feel nothing?" and the app's answer hidden under a pixel mosaic; only the
    # prompt and "Thought for 4s" stay readable. The answer under the mosaic (FEEL) is written to be careful and kind.
    dict(id='ask-anything-pixel', slice=3, head='Ask Anything', italic=True, thumbs=[],
         prompt='Why do I feel nothing?', thought='4s', lead='That flat, numb feeling is more common than you’d think.',
         body=FEEL, pixelate=True),
    # Private by Default, alternate: the original screen 5 itself (taken from SCREENS, so the two cannot drift) in the
    # alternates' headline style and headed "Try Incognito Chats", so the alternates make a full set of five.
    dict(next(s for s in SCREENS if s['id'] == 'private-by-default'), id='private-by-default-italic', slice=4,
         head='Try Incognito Chats', italic=True, sub=None, pin=True),
    # The same without the PIN panel: the plain Incognito Chats card today's incognito already has. Use it when the PIN
    # (app-wide incognito, an A/B test arm) is not in the build App Review sees (Apple guideline 2.3.1(a)).
    dict(next(s for s in SCREENS if s['id'] == 'private-by-default'), id='private-by-default-italic-nopin', slice=4,
         head='Try Incognito Chats', italic=True, sub=None),
]

# Lucide icon paths (24x24 viewBox)
IC = {
    'plus': '<path d="M5 12h14"/><path d="M12 5v14"/>',
    'mic': '<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><path d="M12 19v3"/>',
    'up': '<path d="m5 12 7-7 7 7"/><path d="M12 19V5"/>',
    'chev': '<path d="m9 18 6-6-6-6"/>',
    'dl': '<path d="M12 17V3"/><path d="m6 11 6 6 6-6"/><path d="M19 21H5"/>',
    # hat-glasses with the crown filled (currentColor = the stroke colour), as the app draws it
    'incog': ('<path d="M19 11l-2.11-6.657a2 2 0 0 0-2.752-1.148l-1.276.61A2 2 0 0 1 12 4H8.5a2 2 0 0 0-1.925 1.456L5 11Z" '
              'fill="currentColor"/><path d="M2 11h20"/><path d="M14 18a2 2 0 0 0-4 0"/><circle cx="17" cy="18" r="3"/>'
              '<circle cx="7" cy="18" r="3"/>'),
}


def svg(name, size, stroke, width=2):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{stroke}" color="{stroke}" '
            f'stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round">{IC[name]}</svg>')


STATUS = '''<div class="status"><span class="time">9:41</span><span class="sicons">
<svg width="19" height="12" viewBox="0 0 19 12"><rect x="0" y="7.5" width="3.2" height="4.5" rx="1" fill="#141310"/><rect x="5" y="5" width="3.2" height="7" rx="1" fill="#141310"/><rect x="10" y="2.5" width="3.2" height="9.5" rx="1" fill="#141310"/><rect x="15" y="0" width="3.2" height="12" rx="1" fill="#141310"/></svg>
<svg width="17" height="12" viewBox="0 0 17 12"><path d="M8.5 2.2c2.4 0 4.6.9 6.3 2.5l1.2-1.2A10.6 10.6 0 0 0 8.5.5 10.6 10.6 0 0 0 1 3.5l1.2 1.2a8.9 8.9 0 0 1 6.3-2.5Z" fill="#141310"/><path d="M8.5 5.6c1.5 0 2.9.6 4 1.6l1.2-1.2a7.3 7.3 0 0 0-10.4 0l1.2 1.2c1.1-1 2.5-1.6 4-1.6Z" fill="#141310"/><path d="M8.5 9c.6 0 1.2.3 1.7.7L8.5 11.5 6.8 9.7c.5-.4 1.1-.7 1.7-.7Z" fill="#141310"/></svg>
<svg width="27" height="13" viewBox="0 0 27 13"><rect x=".5" y=".5" width="23" height="12" rx="3.8" fill="none" stroke="#141310" stroke-opacity=".38"/><rect x="2" y="2" width="20" height="9" rx="2.5" fill="#141310"/><path d="M25 4.5v4c.8-.3 1.4-1.1 1.4-2s-.6-1.7-1.4-2Z" fill="#141310" fill-opacity=".45"/></svg>
</span></div>'''


def fit(src, w_pt, h_pt, name):
    """Cover-crop a source photo to the exact pixel box it is drawn in (1.25x for crisp scaling)."""
    im = Image.open(os.path.join(WORK, 'src', src + '.png')).convert('RGB')
    tw, th = round(w_pt * ZOOM * 1.25), round(h_pt * ZOOM * 1.25)
    s = max(tw / im.width, th / im.height)
    r = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (r.width - tw) // 2, (r.height - th) // 2
    p = os.path.join(WORK, 'px', name + '.jpg')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    r.crop((x, y, x + tw, y + th)).save(p, quality=94)
    return 'px/' + name + '.jpg'


THUMB_W, THUMB_H = 128, 148
CARD_W, CARD_H = 345, 351    # the reply card; its last 16 pt run under the composer


def phone(sc):
    thumbs = ''
    for i, t in enumerate(sc['thumbs']):
        cls = 'thumb edge' if t in sc.get('thumb_edge', []) else 'thumb'
        thumbs += (f'<img class="{cls}" src="{fit(t, THUMB_W, THUMB_H, sc["id"] + "-t" + str(i))}" '
                   f'style="width:{THUMB_W}px;height:{THUMB_H}px">')
    media = f'<div class="u-media">{thumbs}</div>' if thumbs else ''
    row_style = '' if thumbs else ' style="margin-top:0"'
    asset = ''
    if sc.get('result'):
        res = fit(sc['result'], CARD_W, CARD_H, sc['id'] + '-r')
        video = ''
        if sc.get('duration'):
            video = (f'<span class="play"><svg width="24" height="24" viewBox="0 0 24 24"><path d="M7 4.5v15l12.5-7.5z" '
                     f'fill="#141310" stroke="#141310" stroke-width="2" stroke-linejoin="round"/></svg></span>'
                     f'<span class="dur">{E(sc["duration"])}</span>')
        asset = (f'<div class="asset"><img src="{res}"><span class="idx">1</span>'
                 f'<span class="dl">{svg("dl", 13, "#141310", 2.2)}</span>{video}</div>')
    text = ''
    for block in sc.get('body', []):
        if isinstance(block, list):
            text += '<ul class="pts">' + ''.join(f'<li>{b}</li>' for b in block) + '</ul>'
        else:
            text += f'<p class="body">{block}</p>'
    lead = f'<div class="lead">{E(sc["lead"])}</div>' if sc.get('lead') else ''
    chat_cls = 'chat'
    dark = sc.get('theme') == 'dark'
    ink, on_ink = ('#ececec', '#000000') if dark else ('#3a3833', '#ffffff')
    status = STATUS.replace('#141310', '#ffffff') if dark else STATUS
    over = ''
    if sc.get('incognito'):
        chat_cls += ' incog'
        card_cls = 'incog-card pin-on' if sc.get('pin') else 'incog-card'
        over = (f'<span class="incog-btn">{svg("incog", 22, "#000000", 2)}</span>'
                f'<div class="{card_cls}"><span class="ic">{svg("incog", 26, "#ececec", 2)}</span>'
                f'<span class="tx"><b>Incognito Chats</b></span></div>')
        if sc.get('pin'):
            # The app's PIN step for app-wide incognito ("Enter your PIN", 4 digits): two typed, the third active.
            digits = ''.join('<span class="pin-d on"><i></i></span>' if k < 2 else
                             f'<span class="pin-d{" cur" if k == 2 else ""}"></span>' for k in range(4))
            over += f'<div class="pin"><div class="pin-l">Enter your PIN</div><div class="pin-row">{digits}</div></div>'
    return f'''<div class="{"screen dark" if dark else "screen"}">{status}{over}
<div class="{chat_cls}">
  {media}
  <div class="u-row"{row_style}><div class="bubble">{E(sc["prompt"]).replace(chr(10), "<br>")}</div></div>
  <div class="thought">Thought for {E(sc["thought"])}{svg("chev", 15, "#5f5b52" if not dark else "#b3b3b3", 2)}</div>
  <div class="answer">{lead}{text}{asset}</div>
</div>
<div class="composer">
  <div class="ph">Ask superbot anything</div>
  <div class="row">
    <span class="cbtn">{svg("plus", 21, ink, 1.9)}</span>
    <span class="grow"></span>
    <span class="cbtn">{svg("mic", 20, ink, 1.7)}</span>
    <span class="send">{svg("up", 20, on_ink, 2.2)}</span>
  </div>
</div>
</div>'''


VIOLET, PINK, BLUE = (124, 58, 237), (240, 52, 160), (43, 107, 255)


def wash():
    """One panorama across all N slices, black at the top and lit from below: a tall glow on each seam (so a
    screen's right edge carries into the next one's left edge) and a wide one under each screen's phone."""
    seams = [VIOLET, PINK, BLUE, VIOLET, PINK, BLUE, VIOLET]
    floors = [VIOLET, PINK, BLUE, PINK, BLUE, VIOLET]
    layers = []
    for i in range(N + 1):
        c = seams[i]
        layers.append(f'radial-gradient(560px 1500px at {W * i}px 2620px, rgba({c[0]},{c[1]},{c[2]},.95), transparent 72%)')
    for i in range(N):
        c = floors[i]
        layers.append(f'radial-gradient(1250px 640px at {W * i + 645}px 2960px, rgba({c[0]},{c[1]},{c[2]},.95), transparent 70%)')
        layers.append(f'radial-gradient(1500px 1200px at {W * i + 645}px 2500px, rgba({c[0]},{c[1]},{c[2]},.20), transparent 70%)')
    layers.append('linear-gradient(180deg, #040308 0%, #040308 34%, #0a0616 62%, #140a2a 100%)')
    return ',\n    '.join(layers)


WASH = wash()
OUTER_W = round(SCREEN_W * ZOOM) + 2 * BEZEL
OUTER_R = round(51 * ZOOM) + BEZEL

CSS = f'''
@font-face {{ font-family: "SBRounded"; src: url("file:///System/Library/Fonts/SFNSRounded.ttf"); font-weight: 100 1000; }}
@font-face {{ font-family: "SBDisplay"; src: url("file:///System/Library/Fonts/SFNS.ttf"); font-weight: 100 1000; }}
@font-face {{ font-family: "SBDisplayItalic"; src: url("file:///System/Library/Fonts/SFNSItalic.ttf"); font-weight: 100 1000; font-style: italic; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; }}
body {{
  background-color: #040308;
  background-image: {WASH};
  background-size: {W * N}px {H}px;
  background-repeat: no-repeat;
  font-family: "SBDisplay", -apple-system, sans-serif;
  -webkit-font-smoothing: antialiased;
}}
.head {{ position: absolute; left: 0; right: 0; top: 82px; text-align: center; color: #ffffff;
  font-family: "SBDisplay"; font-weight: 700; font-size: 128px; line-height: 150px; letter-spacing: -3.6px; white-space: nowrap; }}
.head.it {{ font-family: "SBDisplayItalic"; font-style: italic; font-weight: 400; letter-spacing: -2.4px; }}
/* no subtitle: the headline sits centred in the band above the phone */
.head.solo {{ top: 152px; }}
.sub {{ position: absolute; left: 0; right: 0; top: 262px; text-align: center; color: rgba(236,233,245,.80);
  font-family: "SBDisplay"; font-weight: 600; font-size: 84px; line-height: 100px; letter-spacing: -1.8px; white-space: nowrap; }}
.bezel {{ position: absolute; left: {(W - OUTER_W) // 2}px; top: {PHONE_TOP}px; width: {OUTER_W}px; padding: {BEZEL}px;
  border-radius: {OUTER_R}px; background: rgba(255,255,255,.12);
  box-shadow: inset 0 0 0 2px rgba(255,255,255,.22), 0 40px 120px rgba(0,0,0,.55); backdrop-filter: blur(24px); }}
.screen {{ zoom: {ZOOM}; width: {SCREEN_W}px; height: {SCREEN_H}px; background: #ffffff; border-radius: 51px;
  overflow: hidden; position: relative; font-family: "SBRounded", -apple-system, sans-serif; color: #141310; }}
.status {{ height: 54px; display: flex; align-items: center; justify-content: space-between; padding: 4px 30px 0 46px; }}
.status .time {{ font-family: "SBDisplay"; font-weight: 600; font-size: 17px; letter-spacing: -.2px; }}
.sicons {{ display: flex; gap: 6px; align-items: center; }}
.chat {{ padding: 4px 24px 0 24px; }}
.u-media {{ display: flex; justify-content: flex-end; gap: 8px; }}
.thumb {{ border-radius: 16px; object-fit: cover; display: block; }}
.thumb.edge {{ outline: 1px solid #e3dfd6; outline-offset: -1px; }}
.u-row {{ display: flex; justify-content: flex-end; margin-top: 8px; }}
.bubble {{ max-width: 80%; background: #f0ede5; border-radius: 16px; padding: 12px 16px; font-size: 17px; line-height: 23px; }}
.thought {{ margin-top: 13px; font-size: 15px; line-height: 18px; color: #5f5b52; display: flex; align-items: center; gap: 3px; }}
.thought svg {{ margin-top: 1px; }}
.lead {{ margin-top: 7px; font-size: 25px; line-height: 30px; font-weight: 700; letter-spacing: -.5px; text-wrap: pretty; }}
.asset {{ margin-top: 12px; position: relative; width: {CARD_W}px; height: {CARD_H}px; border-radius: 16px; overflow: hidden; background: #f0ede5; }}
.asset img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
.asset .idx {{ position: absolute; left: 6px; top: 6px; width: 26px; height: 26px; border-radius: 50%; background: rgba(240,237,229,.94);
  font-size: 15px; line-height: 26px; text-align: center; }}
.asset .dl {{ position: absolute; right: 6px; top: 6px; width: 26px; height: 26px; border-radius: 50%; background: #ffffff;
  display: flex; align-items: center; justify-content: center; }}
.asset .play {{ position: absolute; left: 50%; top: calc(50% - 8px); width: 60px; height: 60px; margin: -30px 0 0 -30px; border-radius: 50%;
  background: rgba(255,255,255,.94); display: flex; align-items: center; justify-content: center; box-shadow: 0 6px 20px rgba(0,0,0,.25); }}
.asset .play svg {{ margin-left: 3px; }}
.asset .dur {{ position: absolute; left: 8px; bottom: 24px; padding: 2px 8px; border-radius: 9999px; background: rgba(20,19,16,.6);
  color: #ffffff; font-size: 14px; line-height: 20px; font-variant-numeric: tabular-nums; }}
.body {{ margin-top: 10px; font-size: 17px; line-height: 23px; color: #5f5b52; text-wrap: pretty; }}
.pts {{ margin-top: 8px; padding-left: 20px; font-size: 17px; line-height: 23px; color: #5f5b52; }}
.pts li {{ margin-top: 6px; padding-left: 2px; text-wrap: pretty; }}
.pts li::marker {{ color: #9b978e; }}
.composer {{ position: absolute; left: 0; right: 0; bottom: 0; height: 126px; background: #f0ede5; z-index: 4;
  border-top-left-radius: 16px; border-top-right-radius: 16px; box-shadow: 0 -1px 0 #e0ddd8; padding: 0 20px; }}
.ph {{ margin-top: 20px; font-size: 20px; line-height: 26px; color: #9b978e; }}
.row {{ position: absolute; left: 18px; right: 18px; top: 68px; display: flex; align-items: center; gap: 8px; }}
.grow {{ flex: 1; }}
.cbtn {{ width: 40px; height: 40px; border-radius: 50%; background: #dfdcd5; display: flex; align-items: center; justify-content: center; }}
.send {{ width: 58px; height: 40px; border-radius: 9999px; background: #14130e; display: flex; align-items: center; justify-content: center; }}
/* superbot.gg dark theme: bg #000000, card #0d0d0d, raised #181818, line #262626, fg #ececec, muted #b3b3b3, legal #808080 */
.screen.dark {{ background: #000000; color: #ececec; }}
.dark .status .time {{ color: #ffffff; }}
.dark .bubble {{ background: #181818; }}
.dark .thought, .dark .body, .dark .pts {{ color: #b3b3b3; }}
.dark .pts li::marker {{ color: #5c5c5c; }}
.dark .composer {{ background: #181818; box-shadow: 0 -1px 0 #262626; }}
.dark .ph {{ color: #808080; }}
.dark .cbtn {{ background: #262626; }}
.dark .send {{ background: #ececec; }}
.chat.incog {{ padding-top: 66px; filter: blur(8px); }}
.incog-btn {{ position: absolute; right: 20px; top: 60px; width: 40px; height: 40px; border-radius: 50%; background: #e9e9e9;
  display: flex; align-items: center; justify-content: center; z-index: 3; }}
/* centred in the chat area (54 to 677 pt) */
.incog-card {{ position: absolute; left: 50%; top: 366px; transform: translate(-50%, -50%); display: flex; align-items: center; gap: 12px;
  padding: 14px 24px 14px 14px; border-radius: 16px; background: #0d0d0d; box-shadow: inset 0 0 0 1px #262626, 0 14px 36px rgba(0,0,0,.6);
  z-index: 3; }}
.incog-card .ic {{ flex: none; width: 52px; height: 52px; border-radius: 50%; background: #181818; box-shadow: inset 0 0 0 1px #262626;
  display: flex; align-items: center; justify-content: center; }}
/* the PIN step under the card: card and panel centred together in the chat area */
.incog-card.pin-on {{ top: 300px; }}
.pin {{ position: absolute; left: 50%; top: 352px; transform: translateX(-50%); z-index: 3; display: flex; flex-direction: column;
  align-items: center; gap: 14px; padding: 18px 22px 20px; border-radius: 16px; background: #0d0d0d;
  box-shadow: inset 0 0 0 1px #262626, 0 14px 36px rgba(0,0,0,.6); }}
.pin-l {{ font-size: 17px; line-height: 22px; font-weight: 500; color: #ececec; white-space: nowrap; }}
.pin-row {{ display: flex; gap: 10px; }}
.pin-d {{ width: 46px; height: 56px; border-radius: 12px; background: #181818; box-shadow: inset 0 0 0 1px #262626;
  display: flex; align-items: center; justify-content: center; }}
.pin-d.cur {{ box-shadow: inset 0 0 0 1.5px #ececec; }}
.pin-d i {{ width: 12px; height: 12px; border-radius: 50%; background: #ececec; }}
.incog-card b {{ font-weight: 500; font-size: 22px; line-height: 28px; letter-spacing: -.2px; color: #ececec; white-space: nowrap; }}
'''


def page(i, sc, extra=''):
    cls = 'head' + (' it' if sc.get('italic') else '') + ('' if sc.get('sub') else ' solo')
    sub = f'<div class="sub">{E(sc["sub"])}</div>' if sc.get('sub') else ''
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
body {{ background-position: {-i * W}px 0; }}{extra}</style></head><body>
<div class="{cls}">{E(sc["head"])}</div>
{sub}
<div class="bezel">{phone(sc)}</div>
</body></html>'''


def shoot(i, sc, out, extra=''):
    """Screenshot one screen's page with headless Chrome; returns it as RGB."""
    hp = os.path.join(WORK, f'{sc["id"]}{"-mark" if extra else ""}.html')
    open(hp, 'w').write(page(i, sc, extra))
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                    '--allow-file-access-from-files', f'--window-size={W},{H}', '--virtual-time-budget=4000',
                    '--default-background-color=00000000', f'--screenshot={out}', 'file://' + hp],
                   check=True, capture_output=True)
    im = Image.open(out)
    assert im.size == (W, H), im.size
    return im.convert('RGB')   # App Store rejects alpha


# Pixelated answers: the answer is rendered a second time in a marker colour; where the two renders differ is the
# answer's text, and that box (widened to the chat column, cut off at the composer) becomes CELL-px mosaic blocks.
MARK = '.answer, .answer * { color: #ff00ff !important; } .answer li::marker { color: #ff00ff !important; }'
CELL = 26
COMPOSER_TOP = PHONE_TOP + BEZEL + round((SCREEN_H - 126) * ZOOM)


def pixelate(i, sc, im):
    tmp = os.path.join(WORK, 'px', sc['id'] + '-mark.png')
    os.makedirs(os.path.dirname(tmp), exist_ok=True)
    x0, y0, x1, y1 = ImageChops.difference(im, shoot(i, sc, tmp, MARK)).getbbox()
    screen_w = round(SCREEN_W * ZOOM)
    left, right = (W - screen_w) // 2 + round(24 * ZOOM), (W + screen_w) // 2 - round(24 * ZOOM)
    box = (left, y0 - CELL // 2, right, min(y1 + CELL // 2, COMPOSER_TOP))
    region = im.crop(box)
    w, h = region.size
    small = region.resize((max(1, round(w / CELL)), max(1, round(h / CELL))), Image.BOX)
    im.paste(small.resize((w, h), Image.NEAREST), box)
    return im


def render(i, sc):
    d = os.path.join(OUT, 'iphone-6.9in-1290x2796')
    os.makedirs(d, exist_ok=True)
    out = os.path.join(d, sc['id'] + '.png')
    im = shoot(i, sc, out)
    if sc.get('pixelate'):
        im = pixelate(i, sc, im)
    im.save(out)
    return out


if __name__ == '__main__':
    only = sys.argv[1:]
    for i, sc in enumerate(SCREENS):
        if only and sc['id'] not in only and str(i + 1) not in only:
            continue
        print(render(i, sc))
    for sc in ALTS:
        if only and sc['id'] not in only:
            continue
        print(render(sc['slice'], sc))
