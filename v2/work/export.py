"""Export the v2 pack from the master renders (run work/build.py first).

- the three other iPhone sizes, cover-fit from the 1290x2796 masters (at most a few px cropped), RGB PNG
- photos/: the source photos, full size
- web/: the page's previews (screenshots, photos, the video poster) and manifest.json with every file's size
- contact.png: the five screenshots side by side
- superbot-app-store-pack-v2.zip (with --zip): everything a submission needs, for the GitHub Release
"""
import json, os, shutil, sys, zipfile
from PIL import Image

WORK = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(WORK)
sys.path.insert(0, WORK)
from build import ALTS, SCREENS  # noqa: E402

MASTER = 'iphone-6.9in-1290x2796'
SIZES = {'iphone-6.3in-1206x2622': (1206, 2622), 'iphone-6.9in-1320x2868': (1320, 2868),
         'iphone-6.5in-1284x2778': (1284, 2778)}
PHOTOS = ['face', 'swap-target', 'swap-result', 'pose-sketch', 'pose-result', 'dance-poster', 'look-result',
          'blonde-face', 'brunette-target', 'blonde-swap-result',
          'cafe-face', 'pose-sketch-seated', 'cafe-pose-result', 'yoga-still', 'yoga-poster',
          'sweater-photo', 'purple-look-result']
ZIP = 'superbot-app-store-pack-v2.zip'


def cover(im, w, h):
    s = max(w / im.width, h / im.height)
    r = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (r.width - w) // 2, (r.height - h) // 2
    return r.crop((x, y, x + w, y + h))


def main():
    web = os.path.join(OUT, 'web')
    os.makedirs(web, exist_ok=True)
    shots = []
    for sc in SCREENS + ALTS:
        im = Image.open(os.path.join(OUT, MASTER, sc['id'] + '.png')).convert('RGB')
        assert im.size == (1290, 2796), im.size
        if sc in SCREENS:   # the contact sheet is the set itself; alternates stay out of it
            shots.append(im)
        for d, (w, h) in SIZES.items():
            os.makedirs(os.path.join(OUT, d), exist_ok=True)
            cover(im, w, h).save(os.path.join(OUT, d, sc['id'] + '.png'))
        im.resize((645, 1398), Image.LANCZOS).save(os.path.join(web, f'shot-{sc["id"]}.jpg'), quality=88)

    # contact sheet: 645x1398 shots, 24 px gutters, on the pack's black
    g = 24
    sheet = Image.new('RGB', (len(shots) * 645 + (len(shots) + 1) * g, 1398 + 2 * g), (4, 3, 8))
    for i, im in enumerate(shots):
        sheet.paste(im.resize((645, 1398), Image.LANCZOS), (g + i * (645 + g), g))
    sheet.save(os.path.join(OUT, 'contact.png'))

    os.makedirs(os.path.join(OUT, 'photos'), exist_ok=True)
    for p in PHOTOS:
        im = Image.open(os.path.join(WORK, 'src', p + '.png')).convert('RGB')
        im.save(os.path.join(OUT, 'photos', p + '.png'))
        im.resize((480, round(im.height * 480 / im.width)), Image.LANCZOS).save(
            os.path.join(web, f'photo-{p}.jpg'), quality=86)
    # the video's poster: the frame the screenshot shows, at 2x the page's 360 px column
    Image.open(os.path.join(WORK, 'src', 'dance-poster.png')).convert('RGB').resize((720, 720), Image.LANCZOS).save(
        os.path.join(web, 'video-poster.jpg'), quality=88)
    Image.open(os.path.join(WORK, 'src', 'yoga-poster.png')).convert('RGB').resize((720, 720), Image.LANCZOS).save(
        os.path.join(web, 'video-poster-yoga.jpg'), quality=88)

    files = ['README.md', 'index.html', 'contact.png', 'header/product-page-header-3840x1646.png',
             'header/header-safe-area-check.png', 'video/dance-video.mp4',
             'video/yoga-video.mp4']
    files += [f'{d}/{sc["id"]}.png' for d in [MASTER, *SIZES] for sc in SCREENS + ALTS]
    files += [f'photos/{p}.png' for p in PHOTOS]
    sizes = {f: os.path.getsize(os.path.join(OUT, f)) for f in files if os.path.exists(os.path.join(OUT, f))}

    if '--zip' in sys.argv:
        zp = os.path.join(OUT, ZIP)
        with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
            for f in files:
                if f != 'index.html':
                    z.write(os.path.join(OUT, f), 'superbot-app-store-pack-v2/' + f)
        sizes[ZIP] = os.path.getsize(zp)
        print(zp, sizes[ZIP])
    json.dump({'photos': PHOTOS, 'sizes': sizes}, open(os.path.join(web, 'manifest.json'), 'w'), indent=1)
    print(len(sizes), 'files')


if __name__ == '__main__':
    main()
