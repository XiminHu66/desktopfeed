"""Run the public demo at a repository subpath in a fresh Chromium context."""
import functools
import os
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

root=Path(sys.argv[1]).resolve()
server=ThreadingHTTPServer(("127.0.0.1",0),functools.partial(SimpleHTTPRequestHandler,directory=root.parent))
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f"http://127.0.0.1:{server.server_port}/{root.name}/"
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get("CHROMIUM"),args=["--no-sandbox"])
    for width in (1280,390):
        page=browser.new_page(viewport={"width":width,"height":900})
        errors=[]
        page.on("pageerror",lambda error: errors.append(str(error)))
        page.on("response",lambda r: errors.append(r.url) if r.status>=400 else None)
        page.goto(url)
        expect(page.locator("#quotes tr")).to_have_count(6)
        before=page.locator("#quotes").inner_text()
        page.locator("#offline").check()
        expect(page.locator("#status")).to_contain_text("已断网")
        assert page.locator("#quotes").inner_text()==before
        page.locator("#memo").fill("中文测试便签")
        page.locator("#task").fill("复查日历")
        page.locator("#add button").click()
        page.get_by_label("复查日历").check()
        page.locator("#width").select_option("300")
        page.reload()
        expect(page.get_by_label("复查日历")).to_be_checked()
        expect(page.locator("#memo")).to_have_value("中文测试便签")
        expect(page.locator("#width")).to_have_value("300")
        page.locator("#reset").click()
        expect(page.locator("#tasks label")).to_have_count(1)
        expect(page.locator("#offline")).not_to_be_checked()
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        assert not errors, errors
        Path("evidence").mkdir(exist_ok=True)
        page.screenshot(path=f"evidence/demo-{width}.png",full_page=True)
        page.context.close()
    browser.close()
server.shutdown()
