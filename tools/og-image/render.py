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
    asyncio.run(render())
    print("Wrote assets/og-image.jpg")
