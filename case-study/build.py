"""Render the CryptoBot case study: python3 build.py [screens|boards|all]

Writes screens.html / boards.html next to this file and exports PNGs to out/screens (1170 x 2532, @3x)
and out/boards (3200 px wide)."""
import sys, os, asyncio
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from ui import BASE_CSS
import screens

def page(css, body):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{body}</body></html>'

async def shoot(html_name, selector, outdir, names, scale):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": 3400, "height": 2600}, device_scale_factor=scale)
        await pg.goto("file://" + os.path.join(HERE, html_name)); await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(400)
        els = await pg.query_selector_all(selector)
        for el, n in zip(els, names):
            await el.screenshot(path=os.path.join(HERE, outdir, n + ".png"))
        await b.close()

def build_screens():
    body = '<div style="display:flex;flex-wrap:wrap;gap:30px;padding:30px">' + "".join(f() for _, f in screens.SCREENS) + "</div>"
    open(os.path.join(HERE, "screens.html"), "w").write(page(BASE_CSS, body))
    asyncio.run(shoot("screens.html", "section.screen", "out/screens", [n for n, _ in screens.SCREENS], 3))

def build_boards():
    import boards
    body = "".join(f() for _, f in boards.BOARDS)
    open(os.path.join(HERE, "boards.html"), "w").write(page(BASE_CSS + boards.CSS, body))
    asyncio.run(shoot("boards.html", "section.board", "out/boards", [n for n, _ in boards.BOARDS], 1))

if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("screens", "all"): build_screens()
    if what in ("boards", "all"): build_boards()
