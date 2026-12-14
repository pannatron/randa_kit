#!/usr/bin/env python3
"""
Render an HTML design (poster, card detail page, banner) to PNG at exact size, optionally also PDF.

  python3 render_html.py design.html out.png --width 1080 --height 1350 [--scale 2] [--pdf out.pdf]

Thai text: put the font in the page (@font-face with a local .ttf/.woff2, or a Google Fonts <link>
such as Kanit / Prompt / Noto Sans Thai) and give text a line-height of 1.3 or more so tone marks
and upper vowels are not clipped. The script waits for fonts to load before taking the picture.
Needs: pip install playwright && playwright install chromium
"""
import argparse, asyncio, pathlib
from playwright.async_api import async_playwright


async def main(a):
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": a.width, "height": a.height}, device_scale_factor=a.scale)
        await page.goto(pathlib.Path(a.html).resolve().as_uri())
        await page.evaluate("document.fonts.ready")
        await page.wait_for_timeout(300)
        await page.screenshot(path=a.out, clip={"x": 0, "y": 0, "width": a.width, "height": a.height})
        if a.pdf:
            await page.pdf(path=a.pdf, width=f"{a.width}px", height=f"{a.height}px", print_background=True)
        await browser.close()
    print(f"{a.out}: {a.width * a.scale}x{a.height * a.scale}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("html"); ap.add_argument("out")
    ap.add_argument("--width", type=int, default=1080); ap.add_argument("--height", type=int, default=1350)
    ap.add_argument("--scale", type=float, default=2); ap.add_argument("--pdf")
    asyncio.run(main(ap.parse_args()))
