from playwright.sync_api import sync_playwright
from pathlib import Path
base = Path(__file__).parent
out = base/"assets"
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/local/bin/chromium", args=["--no-sandbox","--disable-dev-shm-usage","--disable-gpu","--font-render-hinting=none"])
    pg = b.new_page(viewport={"width":1200,"height":1500}, device_scale_factor=1)
    errs=[]
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto((base/"compare.html").as_uri())
    pg.wait_for_timeout(500)
    # 1. phone pieces for cover
    for pid, name in [("shot-home-bad","shot-home-bad.png"),("shot-home-good","shot-home-good.png"),
                      ("shot-form-bad","shot-form-bad.png"),("shot-form-good","shot-form-good.png"),
                      ("shot-empty-bad","shot-empty-bad.png"),("shot-empty-good","shot-empty-good.png")]:
        pg.locator("#"+pid).screenshot(path=str(out/name))
    # 2. full boards
    for bid, name in [("b-home","01-home.png"),("b-form","02-form.png"),("b-empty","03-empty.png"),("b-cover","00-cover.png")]:
        pg.locator("#"+bid).screenshot(path=str(out/name))
    print("errors:", errs)
    b.close()
