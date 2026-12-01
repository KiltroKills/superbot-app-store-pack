"""Render the screenshots as 9:16 X ad images (1080x1920), from the same build.py.

X image app cards and website cards take 1:1, 1.91:1, 16:9, 9:16, 4:5 and 2:3 (help.x.com creative specs,
read 2026-11-27); the App Store screenshots are 9:19.5, so they are re-rendered on a 9:16 canvas: the same
page, 1575 x 2800 CSS px (exactly 9:16), the phone and headline centred, the gradient slice centred with the
neighbouring slices' colour filling the extra width, then scaled to 1080 x 1920 and saved as PNG under 5 MB.

usage: python3 -I work/x_ads_9x16.py work x-ads   (from the repository root)
"""
import os, subprocess, sys
from PIL import Image

work, out = sys.argv[1], sys.argv[2]
sys.path.insert(0, work)
# One spare gradient slice past the last screen: the 9:16 canvas is 285 px wider than a screenshot, and without
# it the last screen's ad ends in a flat black strip on the right.
os.environ['SB_PANORAMA_SLICES'] = '10'
import build  # noqa: E402

CW, CH = 1575, 2800
os.makedirs(out, exist_ok=True)
for sc in build.SCREENS:
    i = sc.get('bg', 0)
    html = build.page(i, sc)
    html = html.replace(f'html, body {{ width: {build.W}px; height: {build.H}px;', f'html, body {{ width: {CW}px; height: {CH}px;')
    html = html.replace('.bezel { position: absolute; left: 144px;', f'.bezel {{ position: absolute; left: {(CW - 1002) // 2}px;'.replace('{{', '{'))
    html = html.replace(f'body {{ background-position: {-i * build.W}px 0; }}',
                        f'body {{ background-position: {-i * build.W + (CW - build.W) // 2}px 0; }}')
    assert f'width: {CW}px' in html and f'left: {(CW - 1002) // 2}px' in html, sc['id']
    if sc.get('incognito'):
        # X ad only (the App Store screenshot keeps its blur): an independent X-policy review read a heavy blur next to
        # "Incognito Chats" as possible blurred-NSFW marketing and "blurry/indecipherable" (Quality policy), so the ad
        # shows the same benign chat sharp and dimmed behind the card instead.
        old = '.chat.incog { padding-top: 66px; filter: blur(8px); }'
        assert old in html, 'incognito blur rule moved'
        html = html.replace(old, '.chat.incog { padding-top: 66px; opacity: .72; }')
        # and a gap in the chat where the card sits (centred at 364 pt), so the card covers no line of text
        first = '<p class="body">Keep it small and close to home, so nothing looks out of place.</p>'
        assert first in html, 'incognito chat text moved'
        html = html.replace(first, first + '<div style="height:96px"></div>')
        # end the chat above the composer: no half-hidden last line (Quality: text must not be cut off)
        cut = html.index('<p class="body">On the day:</p>')
        end = html.index('</div>', html.index('Want me to write the invite message?'))
        html = html[:cut] + html[end:]
    hp = os.path.join(work, f'x9x16-{sc["id"]}.html')
    open(hp, 'w').write(html)
    raw = os.path.join(out, f'{sc["id"]}-raw.png')
    subprocess.run([build.CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                    '--allow-file-access-from-files', f'--window-size={CW},{CH}', '--virtual-time-budget=4000',
                    f'--screenshot={raw}', 'file://' + hp], check=True, capture_output=True)
    im = Image.open(raw).convert('RGB')
    assert im.size == (CW, CH), im.size
    dst = os.path.join(out, f'{sc["id"]}-1080x1920.png')
    im.resize((1080, 1920), Image.LANCZOS).save(dst, optimize=True)
    os.remove(raw)
    size = os.path.getsize(dst)
    assert size < 5 * 1024 * 1024, (dst, size)
    print(dst, f'{size / 1048576:.2f} MB')
