"""Render the superbot.gg App Store screenshot set.

Each screen is one HTML page (1290x2796 CSS px) screenshotted by headless Chrome.
The phone screen is laid out in iOS points (393x852) and scaled with CSS zoom, so
every UI number below is the real app's value, measured from superbot.gg/chat and
the user's screenshot of the iOS app.
"""
import html, json, os, subprocess, sys
from PIL import Image

WORK = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(WORK)               # the repo root: the published site
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
E = html.escape

W, H = 1290, 2796           # App Store 6.9" portrait
# slices in the panorama (the pack uses slices 3 to 8); x_ads_9x16.py asks for one spare slice so its wider
# canvas keeps the gradient going past the last screen's right edge
N = int(os.environ.get('SB_PANORAMA_SLICES', '9'))
ZOOM = 2.407                # px per iOS point inside the phone
SCREEN_W, SCREEN_H = 393, 852

# The user kept only the face-swap screen, retitled "Edit Any Image". `bg` pins its slice of the
# panorama (it was the 4th frame) so the gradient stays exactly as approved.
SCREENS = [
    dict(id='edit-any-image', bg=3, head=['Edit Any Image'], thumbs=['girl-base', 'ref-face'],
         prompt='Replace her face with this face', thought='4s', lead='Face swapped.', result='edit-faceswap'),
    # The next slice of the same panorama, so the pair reads as one strip in the store gallery.
    # The user attaches a photo of a woman and a mannequin pose (thumbs at the same 128x160 as the
    # face swap; the pose drawing is white on white, so it gets a hairline edge). The reply is the
    # real clip (src/pose-dance-video.mp4, 1:1, 6 s): its first frame, her in that pose, is the
    # poster. card_h 294 ends the card where the old 460 one did (649 pt), clear of the composer.
    dict(id='generate-any-video', bg=4, head=['Generate Any Video'], thumbs=['pose-girl', 'pose-ref'],
         thumb_edge=['pose-ref'],
         prompt='Put her in this pose in a video', thought='6s', lead='Here’s her dance video.',
         result='pose-dance-poster', card_h=294, duration='0:06'),
    # A personal-privacy prompt the user asked for ("Find all my leaked personal info online"), worded to
    # pass X's ad policies (checked 2026-12-01): no "all" (Deceptive & Fraudulent Content bans unrealistic
    # or unsubstantiated claims and sensational clickbait), it does not presume a leak, and it is the app
    # user asking about their own data, so the ad never implies knowledge of the viewer's personal
    # information (Targeting of Sensitive Categories). The answer under the blur holds no personal data at
    # all, only counts and next steps, so no PII appears in the creative even unblurred. Apple: 4+, true
    # to what superbot does (it browses the web), no other app named.
    dict(id='give-any-prompt', bg=5, head=['Give Any Prompt'], thumbs=[],
         # one_line: the user wants the prompt unwrapped; at 17 pt it is ~306 pt with padding, so the
         # bubble drops the 85% cap and uses up to the full 345 pt column
         prompt='Check if my personal info leaked online', one_line=True, thought='14s',
         lead='Some of it is out there. Here’s what I found.',
         body=['I checked public data breach lists, search results and people-search sites.',
               ['Your email shows up in <b>3</b> known data breaches, 2 of them with passwords.',
                'Your name and city are listed on <b>4</b> people-search sites, each with an opt-out form.',
                'Nothing turned up for your phone number.'],
               'Change any reused passwords and turn on two-factor sign-in. Want me to draft the opt-out '
               'requests?'],
         sources=['haveibeenpwned.com', 'google.com', '+4'],
         # The user asked for the answer blurred: the prompt and "Thought" row stay sharp, the reply
         # (lead line, body, bullets, source pills) reads only as shape.
         blur=True),
    # A voice memo reply. The audio is real (src/voice-memo.wav, Gemini TTS, 12.3 s): the waveform is
    # its loudness in 30 bars (src/voice-memo-bars-30.json) and the transcript below is what it says.
    # A compact player pill (the user found the full-width card too big); prompt at the top like the
    # other screens.
    dict(id='create-any-audio', bg=6, head=['Create Any Audio'], thumbs=[],
         prompt='Talk to me a bit', thought='2s', lead=None,
         voice=dict(bars='src/voice-memo-bars-30.json', time='0:12'),
         body=['Hey, okay, I’m here. Honestly, I love these little check-ins. So, tell me, what’s been the '
               'best part of your day so far? And if it’s been a rough one, that’s fine too. I’m all ears.']),
    # The phone with a lock on it: a chat of other creations (a 2-column grid of six images that runs
    # under the composer) blurred heavily, a lock badge in the app's black over it; status bar and
    # composer stay sharp so it is still visibly superbot.
    # Headline "Your Eyes Only" (was "Keep The Privacy", then "Private Media", both renamed by the user;
    # the live X ad image x-ads/keep-the-privacy-1080x1920.png keeps the first title).
    dict(id='your-eyes-only', bg=7, head=['Your Eyes Only'], thumbs=[],
         prompt='Make me a few more looks', thought='5s', lead='Here are six more.',
         grid=['edit-neon', 'edit-paris', 'edit-pinkhair', 'dance-poster', 'edit-anime', 'edit-jacket'],
         locked=True),
    # Incognito Mode, in the app's own dark theme (the user's captures of it are dark): the incognito
    # button top right (a light circle, the mode on) and the app's "Incognito Chats" card (title only, at
    # 22 pt: the user removed the "Chats are not saved in your history" subtext) centred over
    # a text-only chat (the user asked for text, not images, behind it), blurred 8 px like the answer
    # on Give Any Prompt so it reads as a chat but not its words. Icon: Lucide hat-glasses, crown
    # filled, as in the app. Colours are superbot.gg's dark tokens: bg #000000, card #0d0d0d,
    # raised #181818, line #262626, line-strong #5c5c5c, fg #ececec, muted #b3b3b3, legal #808080.
    dict(id='try-incognito-mode', bg=8, head=['Try Incognito Mode'], theme='dark', thumbs=[],
         prompt='Help me plan a surprise party for my sister', thought='4s',
         lead='Here’s a plan she won’t see coming.',
         body=['Keep it small and close to home, so nothing looks out of place.',
               ['Pick a Saturday she’s already free, and ask a friend to keep her busy until 7.',
                'Invite 12 of her favorite people in a group chat she isn’t in.',
                'Order her favorite cake and hide it at a neighbor’s.',
                'Have everyone park around the corner and wait with the lights off.'],
               'On the day:',
               ['Text her friend “on our way” as a signal, so everyone hides.',
                'Lights on and a big “surprise” the second she opens the door.'],
               'Want me to write the invite message?'],
         incognito=True),
]

# Lucide icon paths (24x24 viewBox)
IC = {
    'plus': '<path d="M5 12h14"/><path d="M12 5v14"/>',
    'mic': '<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><path d="M12 19v3"/>',
    'up': '<path d="m5 12 7-7 7 7"/><path d="M12 19V5"/>',
    'chev': '<path d="m9 18 6-6-6-6"/>',
    'dl': '<path d="M12 17V3"/><path d="m6 11 6 6 6-6"/><path d="M19 21H5"/>',
    'lock': '<rect width="18" height="11" x="3" y="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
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
    """Cover-crop a source photo to the exact pixel box it is drawn in (2x for crisp scaling)."""
    im = Image.open(os.path.join(WORK, 'src', src + '.png')).convert('RGB')
    tw, th = round(w_pt * ZOOM * 1.25), round(h_pt * ZOOM * 1.25)
    s = max(tw / im.width, th / im.height)
    r = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (r.width - tw) // 2, (r.height - th) // 2
    p = os.path.join(WORK, 'px', name + '.jpg')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    r.crop((x, y, x + tw, y + th)).save(p, quality=94)
    return 'px/' + name + '.jpg'


def phone(sc):
    thumbs = ''
    tw, th = 128, 160
    for i, t in enumerate(sc['thumbs']):
        cls = 'thumb edge' if t in sc.get('thumb_edge', []) else 'thumb'
        thumbs += f'<img class="{cls}" src="{fit(t, tw, th, sc["id"] + "-t" + str(i))}" style="width:{tw}px;height:{th}px">'
    media = f'<div class="u-media">{thumbs}</div>' if thumbs else ''
    row_style = '' if thumbs else ' style="margin-top:0"'
    asset = ''
    if sc.get('result'):
        card_h = sc.get('card_h', 431)
        res = fit(sc['result'], 345, card_h, sc['id'] + '-r')
        video = ''
        if sc.get('duration'):
            video = (f'<span class="play"><svg width="22" height="22" viewBox="0 0 24 24"><path d="M7 4.5v15l12.5-7.5z" '
                     f'fill="#141310" stroke="#141310" stroke-width="2" stroke-linejoin="round"/></svg></span>'
                     f'<span class="dur">{E(sc["duration"])}</span>')
        asset = (f'<div class="asset" style="height:{card_h}px"><img src="{res}"><span class="idx">1</span>'
                 f'<span class="dl">{svg("dl", 13, "#141310", 2.2)}</span>{video}</div>')
    if sc.get('grid'):
        # A batch of images in two columns (168.5 pt tiles, 8 pt gap, 4:5), same 16 pt corners.
        tiles = ''.join(f'<img src="{fit(g, 168.5, 210, sc["id"] + "-g" + str(i))}">' for i, g in enumerate(sc['grid']))
        asset = f'<div class="grid">{tiles}</div>'
    # A text answer: paragraphs and bullet lists (trusted HTML from SCREENS, <b> for key figures),
    # then the sources as pills.
    text = ''
    for block in sc.get('body', []):
        if isinstance(block, list):
            text += '<ul class="pts">' + ''.join(f'<li>{b}</li>' for b in block) + '</ul>'
        else:
            text += f'<p class="body">{block}</p>'
    if sc.get('sources'):
        text += '<div class="srcs">' + ''.join(f'<span class="src">{E(s)}</span>' for s in sc['sources']) + '</div>'
    # A voice memo as a compact player pill: play button, the real waveform, its length.
    memo = ''
    if sc.get('voice'):
        v = sc['voice']
        bars = json.load(open(os.path.join(WORK, v['bars'])))['bars']
        # bars json is sqrt loudness; b**1.8 brings back the contrast between loud and quiet words
        wave = ''.join(f'<i style="height:{max(4, round(b ** 1.8 * 24))}px"></i>' for b in bars)
        memo = (f'<div class="memo"><span class="mplay"><svg width="14" height="14" viewBox="0 0 24 24">'
                f'<path d="M7 4.5v15l12.5-7.5z" fill="#ffffff" stroke="#ffffff" stroke-width="2" stroke-linejoin="round"/>'
                f'</svg></span><span class="wave">{wave}</span><span class="mtime">{E(v["time"])}</span></div>')
    lead = f'<div class="lead">{E(sc["lead"])}</div>' if sc.get('lead') else ''
    today = '<div class="today">Today</div>' if sc.get('today') else ''
    chat_cls = 'chat bottom' if sc.get('anchor') == 'bottom' else 'chat'
    dark = sc.get('theme') == 'dark'
    ink, on_ink = ('#ececec', '#000000') if dark else ('#3a3833', '#ffffff')
    status = STATUS.replace('#141310', '#ffffff') if dark else STATUS
    lock = ''
    if sc.get('incognito'):
        chat_cls += ' incog'
        lock = (f'<span class="incog-btn">{svg("incog", 22, "#000000", 2)}</span>'
                f'<div class="incog-card"><span class="ic">{svg("incog", 26, "#ececec", 2)}</span>'
                f'<span class="tx"><b>Incognito Chats</b></span></div>')
    if sc.get('locked'):
        chat_cls += ' locked'
        lock = f'<div class="veil"></div><div class="lock">{svg("lock", 50, "#ffffff", 2)}</div>'
    return f'''<div class="{"screen dark" if dark else "screen"}">{status}{lock}
<div class="{chat_cls}">
  {today}{media}
  <div class="u-row"{row_style}><div class="bubble"{' style="max-width:none;white-space:nowrap"' if sc.get("one_line") else ""}>{E(sc["prompt"])}</div></div>
  <div class="thought">Thought {E(sc["thought"])}{svg("chev", 15, "#5f5b52", 2)}</div>
  <div class="{"answer blurred" if sc.get("blur") else "answer"}">{lead}{memo}
  {text}{asset}</div>
</div>
<div class="composer">
  <div class="ph">Ask superbot anything</div>
  <div class="row">
    <span class="cbtn">{svg("plus", 22, ink, 1.9)}</span>
    <span class="grow"></span>
    <span class="cbtn">{svg("mic", 21, ink, 1.7)}</span>
    <span class="send">{svg("up", 21, on_ink, 2.2)}</span>
  </div>
  <div class="home"></div>
</div>
</div>'''


def wash():
    """One panorama of colour washes across all N frames; each frame's right-hand wash spills into the next."""
    cols = [(124, 58, 237), (255, 61, 154), (43, 107, 255)]
    layers = []
    for i in range(N):
        x0 = W * i
        a, b, c = cols[i % 3], cols[(i + 1) % 3], cols[(i + 2) % 3]
        layers.append(f'radial-gradient(1500px 1250px at {x0 + 180}px 2560px, rgba({a[0]},{a[1]},{a[2]},.88), transparent 70%)')
        layers.append(f'radial-gradient(1150px 1050px at {x0 + 1150}px 1700px, rgba({b[0]},{b[1]},{b[2]},.62), transparent 70%)')
        layers.append(f'radial-gradient(1700px 820px at {x0 + 645}px 1080px, rgba({c[0]},{c[1]},{c[2]},.22), transparent 72%)')
    layers.append('linear-gradient(180deg, #07060b 0%, #07060b 18%, #100a20 55%, #1a0d33 100%)')
    return ',\n    '.join(layers)


WASH = wash()

CSS = f'''
@font-face {{ font-family: "SBRounded"; src: url("file:///System/Library/Fonts/SFNSRounded.ttf"); font-weight: 100 1000; }}
@font-face {{ font-family: "SBDisplay"; src: url("file:///System/Library/Fonts/SFNS.ttf"); font-weight: 100 1000; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; }}
body {{
  background-color: #07060b;
  background-image: {WASH};
  background-size: {W * N}px {H}px;
  background-repeat: no-repeat;
  font-family: "SBDisplay", -apple-system, sans-serif;
  -webkit-font-smoothing: antialiased;
}}
.head {{ position: absolute; left: 0; right: 0; top: 178px; text-align: center; color: #ffffff;
  font-family: "SBDisplay"; font-weight: 600; font-size: 104px; line-height: 1.04; letter-spacing: -2.4px;
  font-feature-settings: "ss01"; }}
.bezel {{ position: absolute; left: 144px; top: 492px; width: 1002px; padding: 28px; border-radius: 150px;
  background: rgba(255,255,255,.13); box-shadow: inset 0 0 0 2px rgba(255,255,255,.20), 0 40px 120px rgba(0,0,0,.45);
  backdrop-filter: blur(24px); }}
.screen {{ zoom: {ZOOM}; width: {SCREEN_W}px; height: {SCREEN_H}px; background: #ffffff; border-radius: 51px;
  overflow: hidden; position: relative; font-family: "SBRounded", -apple-system, sans-serif; color: #141310; }}
.status {{ height: 54px; display: flex; align-items: center; justify-content: space-between; padding: 4px 30px 0 46px; }}
.status .time {{ font-family: "SBDisplay"; font-weight: 600; font-size: 17px; letter-spacing: -.2px; }}
.sicons {{ display: flex; gap: 6px; align-items: center; }}
.chat {{ padding: 10px 24px 0 24px; }}
.chat.bottom {{ position: absolute; left: 0; right: 0; bottom: 193px; padding-top: 0; }}
.today {{ display: flex; align-items: center; gap: 12px; margin: 0 0 18px; font-size: 15px; line-height: 18px; color: #5f5b52; }}
.today::before, .today::after {{ content: ""; flex: 1; height: 1px; background: #e3dfd6; }}
.u-media {{ display: flex; justify-content: flex-end; gap: 8px; }}
.thumb {{ border-radius: 16px; object-fit: cover; display: block; }}
.thumb.edge {{ outline: 1px solid #e3dfd6; outline-offset: -1px; }}
.u-row {{ display: flex; justify-content: flex-end; margin-top: 6px; }}
.bubble {{ max-width: 85%; background: #f0ede5; border-radius: 16px; padding: 12px 16px; font-size: 17px; line-height: 23px; }}
.thought {{ margin-top: 13px; font-size: 15px; line-height: 18px; color: #5f5b52; display: flex; align-items: center; gap: 3px; }}
.thought svg {{ margin-top: 1px; }}
.lead {{ margin-top: 6px; font-size: 23px; line-height: 29px; font-weight: 500; letter-spacing: -.4px; text-wrap: pretty; }}
.asset {{ margin-top: 12px; position: relative; width: 345px; height: 431px; border-radius: 16px; overflow: hidden; background: #f0ede5; }}
.asset img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
.asset .idx {{ position: absolute; left: 4px; top: 4px; width: 24px; height: 24px; border-radius: 50%; background: rgba(240,237,229,.92);
  font-size: 14px; line-height: 24px; text-align: center; }}
.asset .dl {{ position: absolute; right: 6px; top: 6px; width: 24px; height: 24px; border-radius: 50%; background: #ffffff;
  display: flex; align-items: center; justify-content: center; }}
.body {{ margin-top: 10px; font-size: 17px; line-height: 23px; color: #5f5b52; text-wrap: pretty; }}
.body b, .pts b {{ color: #141310; font-weight: 600; }}
.pts {{ margin-top: 8px; padding-left: 20px; font-size: 17px; line-height: 23px; color: #5f5b52; }}
.pts li {{ margin-top: 6px; padding-left: 2px; text-wrap: pretty; }}
.pts li::marker {{ color: #9b978e; }}
.srcs {{ margin-top: 14px; display: flex; flex-wrap: wrap; gap: 6px; }}
.blurred {{ filter: blur(8px); }}
.chat.locked {{ filter: blur(22px); }}
.grid {{ margin-top: 12px; display: grid; grid-template-columns: 168.5px 168.5px; gap: 8px; }}
.grid img {{ width: 168.5px; height: 210px; object-fit: cover; border-radius: 16px; display: block; }}
.veil {{ position: absolute; left: 0; right: 0; top: 54px; bottom: 177px; background: rgba(255,255,255,.14); z-index: 2; }}
.lock {{ position: absolute; left: 50%; top: 364px; width: 112px; height: 112px; margin: -56px 0 0 -56px; border-radius: 50%;
  background: #14130e; display: flex; align-items: center; justify-content: center; z-index: 3;
  box-shadow: 0 14px 36px rgba(20,19,16,.28); }}
.memo {{ margin-top: 10px; display: inline-flex; align-items: center; gap: 12px; padding: 8px 16px 8px 8px;
  background: #f0ede5; border-radius: 9999px; }}
.memo .mplay {{ flex: none; width: 36px; height: 36px; border-radius: 50%; background: #14130e; display: flex; align-items: center; justify-content: center; }}
.memo .mplay svg {{ margin-left: 2px; }}
.memo .wave {{ display: flex; align-items: center; gap: 3px; height: 28px; }}
.memo .wave i {{ display: block; width: 2.5px; border-radius: 9999px; background: #141310; }}
.memo .mtime {{ flex: none; font-size: 15px; line-height: 18px; color: #5f5b52; font-variant-numeric: tabular-nums; }}
.src {{ background: #f0ede5; border-radius: 9999px; padding: 4px 10px; font-size: 13px; line-height: 18px; color: #5f5b52; }}
.asset .play {{ position: absolute; left: 50%; top: 50%; width: 56px; height: 56px; margin: -28px 0 0 -28px; border-radius: 50%;
  background: rgba(255,255,255,.92); display: flex; align-items: center; justify-content: center; }}
.asset .play svg {{ margin-left: 3px; }}
.asset .dur {{ position: absolute; left: 8px; bottom: 8px; padding: 2px 8px; border-radius: 9999px; background: rgba(20,19,16,.6);
  color: #ffffff; font-size: 13px; line-height: 18px; font-variant-numeric: tabular-nums; }}
.composer {{ position: absolute; left: 0; right: 0; bottom: 0; height: 177px; background: #f0ede5;
  border-top-left-radius: 16px; border-top-right-radius: 16px; box-shadow: 0 -1px 0 #e0ddd8; padding: 0 20px; }}
.ph {{ margin-top: 18px; font-size: 22px; line-height: 28px; color: #9b978e; }}
.row {{ position: absolute; left: 20px; right: 20px; top: 82px; display: flex; align-items: center; gap: 8px; }}
.grow {{ flex: 1; }}
.cbtn {{ width: 40px; height: 40px; border-radius: 50%; background: #dfdcd5; display: flex; align-items: center; justify-content: center; }}
.send {{ width: 58px; height: 40px; border-radius: 9999px; background: #14130e; display: flex; align-items: center; justify-content: center; }}
.home {{ position: absolute; left: 50%; bottom: 8px; width: 134px; height: 5px; margin-left: -67px; border-radius: 9999px; background: #000000; }}
/* superbot.gg dark theme: bg #000000, card #0d0d0d, raised #181818, line #262626, fg #ececec, muted #b3b3b3, legal #808080 */
.screen.dark {{ background: #000000; color: #ececec; }}
.dark .status .time {{ color: #ffffff; }}
.dark .bubble, .dark .asset {{ background: #181818; }}
.dark .thought, .dark .body, .dark .pts {{ color: #b3b3b3; }}
.dark .body b, .dark .pts b {{ color: #ececec; }}
.dark .pts li::marker {{ color: #5c5c5c; }}
.dark .composer {{ background: #181818; box-shadow: 0 -1px 0 #262626; }}
.dark .ph {{ color: #808080; }}
.dark .cbtn {{ background: #262626; }}
.dark .send {{ background: #ececec; }}
.dark .home {{ background: #ffffff; }}
.chat.incog {{ padding-top: 66px; filter: blur(8px); }}
.incog-btn {{ position: absolute; right: 20px; top: 60px; width: 40px; height: 40px; border-radius: 50%; background: #e9e9e9;
  display: flex; align-items: center; justify-content: center; z-index: 3; }}
/* centred where Your Eyes Only's lock sits: the middle of the chat area (54 to 675 pt) */
.incog-card {{ position: absolute; left: 50%; top: 364px; transform: translate(-50%, -50%); display: flex; align-items: center; gap: 12px;
  padding: 14px 24px 14px 14px; border-radius: 16px; background: #0d0d0d; box-shadow: inset 0 0 0 1px #262626, 0 14px 36px rgba(0,0,0,.6);
  z-index: 3; }}
.incog-card .ic {{ flex: none; width: 52px; height: 52px; border-radius: 50%; background: #181818; box-shadow: inset 0 0 0 1px #262626;
  display: flex; align-items: center; justify-content: center; }}
.incog-card .tx {{ display: flex; flex-direction: column; gap: 3px; }}
/* the title alone, larger (the user dropped the subtext): 22 pt medium, the app's title weight */
.incog-card b {{ font-weight: 500; font-size: 22px; line-height: 28px; letter-spacing: -.2px; color: #ececec; white-space: nowrap; }}
'''


def page(i, sc):
    lines = sc['head']
    # A one-line headline sits centred in the band a two-line one fills (104px x 1.04 line-height).
    top = 178 + round((2 - len(lines)) * 104 * 1.04 / 2)
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
body {{ background-position: {-i * W}px 0; }}</style></head><body>
<div class="head" style="top:{top}px">{"<br>".join(E(l) for l in lines)}</div>
<div class="bezel">{phone(sc)}</div>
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
        print(render(sc.get('bg', i), sc))
