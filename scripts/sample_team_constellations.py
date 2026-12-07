"""Sample the four maintained team marks (Playwright/Edge required)."""
import argparse
import base64
import json
import math
import random
import re
from pathlib import Path
from playwright.sync_api import sync_playwright
from trace_constellations import trace

ROOT = Path(__file__).resolve().parents[1]
# Bounds in the homepage SVG coordinate system, enclosing the original animals.
REGIONS = {'stallion': (234, 244, 299, 316), 'snake': (603, 244, 672, 316)}


def noise(x, y, seed):
    value = (round(x * 100) * 374761393 + round(y * 100) * 668265263 + seed) & 0xffffffff
    value = ((value ^ (value >> 13)) * 1274126177) & 0xffffffff
    return (value ^ (value >> 16)) / 4294967296


def sample_banner_animals():
    banner = json.loads((ROOT / 'assets/constellations/banner-stars-dense.json').read_text())
    image = base64.b64encode((ROOT / 'assets/uploads/zodiac-banner.png').read_bytes()).decode()
    # Sample the same artwork at team-page resolution instead of enlarging the
    # sparse homepage samples. White gaps and internal features remain empty.
    with sync_playwright() as p:
        browser = p.chromium.launch(channel='msedge', headless=True)
        page = browser.new_page()
        pixels = page.evaluate('''async ({image, regions}) => {
            const source = new Image(); source.src = 'data:image/png;base64,' + image;
            await source.decode();
            const result = {};
            for (const [name, [left, top, right, bottom]] of Object.entries(regions)) {
                const canvas = document.createElement('canvas');
                canvas.width = canvas.height = 400;
                const ctx = canvas.getContext('2d');
                ctx.drawImage(source, 510 + (left - 230) / .88, (top - 60) / .88,
                    (right - left) / .88, (bottom - top) / .88, 0, 0, 400, 400);
                const {data} = ctx.getImageData(0, 0, 400, 400);
                result[name] = [];
                for (let y = 0; y < 400; y++) for (let x = 0; x < 400; x++) {
                    const i = (y * 400 + x) * 4;
                    if (data[i+3] > 100 && Math.max(...data.slice(i, i+3)) - Math.min(...data.slice(i, i+3)) > 40)
                        result[name].push([left + (x + .5) / 400 * (right - left), top + (y + .5) / 400 * (bottom - top)]);
                }
            }
            return result;
        }''', {'image': image, 'regions': REGIONS})
        browser.close()
    result = {}
    for name, (left, top, right, bottom) in REGIONS.items():
        source = [(x, y) for x, y, _ in banner if left <= x <= right and top <= y <= bottom]
        xs, ys = zip(*source)
        cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
        scale = 330 / max(max(xs) - min(xs), max(ys) - min(ys))
        stars = []
        for x, y in source:
            size = noise(x, y, 17)
            # Keep the banner's natural gaps and fine facial/mane strokes.
            radius = .8 + size ** 2 * 1.45
            opacity = .6 if size < .3 else .8 if size < .7 else 1
            stars.append([round(450 + (x - cx) * scale, 2), round(280 + (y - cy) * scale, 2), round(radius, 2), opacity])
        rng = random.Random(417)
        candidates = pixels[name]
        rng.shuffle(candidates)
        for x, y in candidates:
            x, y = 450 + (x - cx) * scale, 280 + (y - cy) * scale
            radius = .65 + rng.random() ** 2 * 1.35
            # Irregular, separated stars complete thin strokes without a grid
            # or overlapping dots turning the constellation into a solid logo.
            if all(math.hypot(x - a, y - b) > max(4.5, (radius + r) * 1.2) for a, b, r, _ in stars):
                stars.append([round(x, 2), round(y, 2), round(radius, 2), round(rng.uniform(.65, 1), 2)])
        print(f'{name}: {len(source)} homepage stars -> {len(stars)} team-page stars')
        result[name] = stars
    return result


def sample_mark(shape):
    monkey = shape == 'monkey'
    source_path = 'assets/uploads/zodiac-banner.png' if monkey else 'assets/constellations/dragon.png'
    source = base64.b64encode((ROOT / source_path).read_bytes()).decode()
    with sync_playwright() as p:
        browser = p.chromium.launch(channel='msedge', headless=True)
        page = browser.new_page()
        pixels = page.evaluate("""async ({source, monkey}) => {
            const image = new Image();
            image.src = 'data:image/png;base64,' + source; await image.decode();
            const size = monkey ? 160 : 240;
            const canvas = document.createElement('canvas');
            canvas.width = canvas.height = size;
            const ctx = canvas.getContext('2d');
            if (monkey) ctx.drawImage(image, 840, 382, 80, 80, 0, 0, size, size);
            else ctx.drawImage(image, 0, 0, size, size);
            const {data} = ctx.getImageData(0, 0, size, size), pixels = [];
            for (let y = 0; y < size; y++) for (let x = 0; x < size; x++) {
                const i = (y * size + x) * 4;
                if (data[i+3] > 100 && Math.max(...data.slice(i, i+3)) - Math.min(...data.slice(i, i+3)) > (monkey ? 40 : 15))
                    pixels.push([x, y]);
            }
            return pixels;
        }""", {'source': source, 'monkey': monkey})
        browser.close()
    xs, ys = zip(*pixels)
    extent = 330 if monkey else 360
    scale = extent / max(max(xs) - min(xs), max(ys) - min(ys))
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    rng = random.Random(73)
    concentrations = ([(48, 35, 21), (89, 74, 18), (112, 125, 24)] if monkey
                      else [(72, 52, 31), (133, 111, 27), (168, 187, 36)])
    def density(x, y):
        return 0.35 + sum(math.exp(-((x-a)**2 + (y-b)**2) / (2 * spread**2))
                          for a, b, spread in concentrations)
    weighted = sorted(pixels, key=lambda p: -math.log(max(rng.random(), 1e-12)) / density(*p))
    points = [[round(450 + (x-cx)*scale, 1), round(280 + (y-cy)*scale, 1),
               round(rng.uniform(0.5, 1.8), 2)] for x, y in weighted[:850]]
    contour = trace(pixels)
    if not monkey:
        contour = re.sub(r'(-?[\d.]+),(-?[\d.]+)',
                         lambda m: f'{450 + (float(m[1]) - 450) * 360 / 330:.1f},{280 + (float(m[2]) - 280) * 360 / 330:.1f}',
                         contour)
    return points, contour


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('shapes', nargs='*', choices=['monkey', 'dragon', 'snake', 'stallion'])
    args = parser.parse_args()
    shapes = args.shapes or ['monkey', 'dragon', 'snake', 'stallion']
    directory = ROOT / 'assets/constellations'
    points = json.loads((directory / 'points.json').read_text())
    contours = json.loads((directory / 'contours.json').read_text())
    banner_animals = sample_banner_animals() if any(shape in REGIONS for shape in shapes) else {}
    for shape in shapes:
        if shape in REGIONS:
            points[shape] = banner_animals[shape]
        else:
            points[shape], contours[shape] = sample_mark(shape)
    (directory / 'points.json').write_text(json.dumps(points, separators=(',', ':')) + '\n', encoding='utf-8')
    if any(shape not in REGIONS for shape in shapes):
        (directory / 'contours.json').write_text(json.dumps(contours, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
