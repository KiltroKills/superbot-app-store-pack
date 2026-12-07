"""Render the third superbot.gg App Store screenshot set (v3: Incognito Chats, Automate Your Day, Be in the
Picture, Pose Your Photos, Animate Your Photos): the v2 layout with the copy, people and screens that passed an
Apple App Review Guidelines review (Oct 16, 2026 edition) in the superbot repo's mockup run of 2026-12-07.

Same method as v2 (../../v2/work/build.py): each screen is one HTML page (1290x2796 CSS px) screenshotted by
headless Chrome, and the phone screen is laid out in iOS points and scaled with CSS zoom, so the chat UI keeps the
app's own values. What v3 adds: a third caption line (the in-app purchase disclosure, App Review 2.3.2), headlines
that shrink to fit, a sharp incognito chat (receipt photos and a file card) instead of a blurred one, and a
schedule card for the automation screen.
"""
import html, json, os, subprocess, sys
from PIL import Image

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

# Under every subtitle: the in-app purchase disclosure (App Review 2.3.2), with no price and no "free" (2.3.7).
NOTE = 'Uses credits · Subscription available'

# Every person shown is AI-generated and an adult: one man (src/face.png) runs through screens 3 to 5, and every
# prompt is first person, so each edit reads as the user editing their own photo.
SCREENS = [
    # The app's dark theme with Incognito Chats on: the incognito button top right, the "Incognito Chats" pill, and
    # a task the phone does on its own (three receipt photos to a CSV). Sharp, not blurred (App Review 2.3.3).
    dict(id='incognito-chats', head='Incognito Chats', sub='Kept out of chat history', theme='dark',
         thumbs=['receipt-1', 'receipt-2', 'receipt-3'], thumb_size=(104, 124),
         prompt='Turn these receipts into an expense sheet', thought='4s', lead='Done. Here’s your expense sheet.',
         file=('Expenses.csv', 'Spreadsheet'), incognito=True),
    # An automation set up from chat (Settings, then Automations, lists it); no photos.
    dict(id='automate-your-day', head='Automate Your Day', sub='Ask once, it runs daily', thumbs=[],
         prompt='Every morning at 8, send me the weather', thought='4s',
         lead='Done. I’ll send it every day at 8:00 AM.', schedule=('Morning weather', 'Every day · 8:00 AM')),
    # His selfie and an empty summit photo; the result is him in that scene.
    dict(id='be-in-the-picture', head='Be in the Picture', sub='Your selfie, a new scene',
         thumbs=['face', 'scene'], prompt='Put me in this photo', thought='4s', lead='Done.', result='scene-result'),
    # His selfie and the v2 mannequin sketch (both hands on hips, legs crossed); the result is him in that pose.
    dict(id='pose-your-photos', head='Pose Your Photos', sub='Show a pose, get the shot',
         thumbs=['face', 'pose-sketch'], thumb_edge=['pose-sketch'], prompt='Pose me like this', thought='4s',
         lead='Done.', result='pose-result'),
    # The park still, animated: the card's poster is a frame of the real clip (../video/cheer-video.mp4, 5 s).
    dict(id='animate-your-photos', head='Animate Your Photos', sub='Stills become video',
         thumbs=['cheer-still'], prompt='Make me cheer', thought='4s', lead='Here’s your video.',
         result='cheer-poster', duration='0:05'),
]

# Lucide icon paths (24x24 viewBox)
IC = {
    'plus': '<path d="M5 12h14"/><path d="M12 5v14"/>',
    'mic': '<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><path d="M12 19v3"/>',
    'up': '<path d="m5 12 7-7 7 7"/><path d="M12 19V5"/>',
    'chev': '<path d="m9 18 6-6-6-6"/>',
    'sheet': ('<rect width="18" height="18" x="3" y="3" rx="2"/><path d="M3 9h18"/><path d="M3 15h18"/>'
              '<path d="M9 9v12"/><path d="M15 9v12"/>'),
    'clock': '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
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
    tw, th = sc.get('thumb_size', (THUMB_W, THUMB_H))
    for i, t in enumerate(sc['thumbs']):
        cls = 'thumb edge' if t in sc.get('thumb_edge', []) else 'thumb'
        thumbs += (f'<img class="{cls}" src="{fit(t, tw, th, sc["id"] + "-t" + str(i))}" '
                   f'style="width:{tw}px;height:{th}px">')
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
    dark = sc.get('theme') == 'dark'
    if sc.get('file'):
        name, kind = sc['file']
        asset += (f'<div class="card2"><span class="ci">{svg("sheet", 24, "#141310", 1.9)}</span>'
                  f'<span><b>{E(name)}</b><i>{E(kind)}</i></span></div>')
    if sc.get('schedule'):
        name, when = sc['schedule']
        asset += (f'<div class="card2"><span class="ci">{svg("clock", 24, "#141310", 1.9)}</span>'
                  f'<span><b>{E(name)}</b><i>{E(when)}</i></span></div>')
    chat_cls = 'chat'
    ink, on_ink = ('#ececec', '#000000') if dark else ('#3a3833', '#ffffff')
    status = STATUS.replace('#141310', '#ffffff') if dark else STATUS
    over = ''
    if sc.get('incognito'):
        chat_cls += ' incog'
        over = f'<span class="incog-btn">{svg("incog", 22, "#000000", 2)}</span>'
        media = (f'<div class="incog-pill"><span class="ic">{svg("incog", 18, "#ececec", 2)}</span>'
                 f'<b>Incognito Chats</b></div>') + media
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
.chat.incog {{ padding-top: 60px; }}
.incog-btn {{ position: absolute; right: 20px; top: 60px; width: 40px; height: 40px; border-radius: 50%; background: #e9e9e9;
  display: flex; align-items: center; justify-content: center; z-index: 3; }}
.incog-pill {{ width: fit-content; margin: 0 auto 16px; display: flex; align-items: center; gap: 10px; padding: 6px 18px 6px 6px;
  border-radius: 9999px; background: #0d0d0d; box-shadow: inset 0 0 0 1px #262626; }}
.incog-pill .ic {{ width: 30px; height: 30px; border-radius: 50%; background: #181818; display: flex; align-items: center; justify-content: center; }}
.incog-pill b {{ font-weight: 500; font-size: 16px; line-height: 20px; color: #ececec; white-space: nowrap; }}
.card2 {{ margin-top: 14px; display: flex; align-items: center; gap: 12px; padding: 12px 16px 12px 12px; border-radius: 16px;
  background: #ffffff; box-shadow: inset 0 0 0 1px #e3dfd6; }}
.card2 .ci {{ flex: none; width: 46px; height: 46px; border-radius: 12px; background: #f0ede5; display: flex; align-items: center; justify-content: center; }}
.card2 b {{ display: block; font-weight: 600; font-size: 18px; line-height: 23px; }}
.card2 i {{ display: block; font-style: normal; font-size: 15px; line-height: 20px; color: #5f5b52; }}
.dark .card2 {{ background: #0d0d0d; box-shadow: inset 0 0 0 1px #262626; }}
.dark .card2 .ci {{ background: #ececec; }}
.dark .card2 i {{ color: #b3b3b3; }}
.note {{ position: absolute; left: 0; right: 0; top: 372px; text-align: center; color: rgba(236,233,245,.62);
  font-family: "SBDisplay"; font-weight: 500; font-size: 46px; line-height: 56px; letter-spacing: -.6px; white-space: nowrap; }}
'''


def page(i, sc):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
body {{ background-position: {-i * W}px 0; }}</style></head><body>
<div class="head"><span>{E(sc["head"])}</span></div>
<div class="sub"><span>{E(sc["sub"])}</span></div>
<div class="note"><span>{E(sc.get("note", NOTE))}</span></div>
<div class="bezel">{phone(sc)}</div>
<script>
// a headline wider than the screenshot's safe width shrinks until it fits
for (const el of document.querySelectorAll('.head, .sub, .note')) {{
  const span = el.firstElementChild; let s = parseFloat(getComputedStyle(el).fontSize);
  while (span.getBoundingClientRect().width > {W - 100} && s > 40) {{ s -= 2; el.style.fontSize = s + 'px'; el.style.letterSpacing = (-s * .028) + 'px'; }}
}}
</script>
</body></html>'''


def render(i, sc):
    hp = os.path.join(WORK, f'{sc["id"]}.html')
    open(hp, 'w').write(page(i, sc))
    d = os.path.join(OUT, 'iphone-6.9in-1290x2796')
    os.makedirs(d, exist_ok=True)
    out = os.path.join(d, sc['id'] + '.png')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                    '--allow-file-access-from-files', f'--window-size={W},{H}', '--virtual-time-budget=4000',
                    '--default-background-color=00000000', f'--screenshot={out}', 'file://' + hp],
                   check=True, capture_output=True)
    im = Image.open(out)
    assert im.size == (W, H), im.size
    im.convert('RGB').save(out)   # App Store rejects alpha
    return out


if __name__ == '__main__':
    only = sys.argv[1:]
    for i, sc in enumerate(SCREENS):
        if only and sc['id'] not in only and str(i + 1) not in only:
            continue
        print(render(i, sc))
