"""Rebuild assets/og-image.jpg (the link-preview image).

Edit the text in og.html (eyebrow title, name, subtitle, tags), then run from
the repo root:

    python3 tools/og-image/render.py

Needs Pillow and Playwright (pip install pillow playwright; playwright install chromium)
and the Inter font. After publishing, bump the ?v= number on og:image in index.html
and resume/index.html, then refresh LinkedIn's cache in Post Inspector.
"""
import asyncio, pathlib
from PIL import Image
from playwright.async_api import async_playwright

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent

# Photo panel: 640x630 (left part fades into the background), cropped from the About portrait around Isaac,
# keeping the waterfall and trees in frame.
W, H = 640, 630
CROP_H, CENTER_X, TOP = 709, 360, 90


def crop_photo():
    im = Image.open(ROOT / "assets/portrait.jpg").convert("RGB")
    cw = round(CROP_H * W / H)
    left = max(0, CENTER_X - cw // 2)
    im.crop((left, TOP, left + cw, TOP + CROP_H)).resize((W, H), Image.LANCZOS).save(
        HERE / "photo_crop.jpg", quality=95)


async def render():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1200, "height": 630})
        await page.goto((HERE / "og.html").as_uri())
        await page.wait_for_timeout(800)
        await page.screenshot(path=str(HERE / "og.png"))
        await browser.close()
    Image.open(HERE / "og.png").convert("RGB").save(ROOT / "assets/og-image.jpg", quality=90)
    (HERE / "og.png").unlink()


if __name__ == "__main__":
    crop_photo()
    asyncio.run(render())
    print("Wrote assets/og-image.jpg")
