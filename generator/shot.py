import sys, os, threading, http.server, functools
from playwright.sync_api import sync_playwright
root = os.path.abspath("site")
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8765), functools.partial(http.server.SimpleHTTPRequestHandler, directory=root))
threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch()
    for name, url, vp in [("s_index", "/index.html", (1280, 1500)), ("s_set", "/t/podobie/index.html", (1280, 1100)), ("s_dz", "/dz/index.html", (1280, 800)), ("s_mobile", "/index.html", (390, 1400))]:
        pg = b.new_page(viewport={"width": vp[0], "height": vp[1]})
        pg.goto("http://127.0.0.1:8765" + url); pg.wait_for_timeout(500)
        pg.screenshot(path=name + ".png")
    pg = b.new_page(viewport={"width": 1280, "height": 760})
    pg.goto("http://127.0.0.1:8765/t/podobie/index.html"); pg.wait_for_timeout(300)
    pg.click(".cards button >> nth=5"); pg.wait_for_timeout(500)
    pg.screenshot(path="s_lb.png")
    b.close()
srv.shutdown()
