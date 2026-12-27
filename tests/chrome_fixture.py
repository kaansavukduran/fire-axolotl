# SPDX-License-Identifier: MPL-2.0
"""Save a real Chrome session from an isolated CI-only profile."""
from pathlib import Path
import http.server
import threading
import shutil
import tempfile
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait

folder = Path(__file__).resolve().parents[1] / 'work/chrome-fixture'
folder.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    class Page(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b'<title>Session sample</title>')
    server = http.server.ThreadingHTTPServer(('127.0.0.1',43210),Page)
    threading.Thread(target=server.serve_forever,daemon=True).start()
    options = webdriver.ChromeOptions()
    options.add_argument('--headless=new')
    options.add_argument('--user-data-dir=' + tmp)
    options.add_argument('--no-first-run')
    options.add_argument('--disable-background-networking')
    options.add_argument('--host-resolver-rules=MAP *.invalid 127.0.0.1')
    driver = webdriver.Chrome(service=Service(shutil.which('chromedriver')), options=options)
    try:
        driver.get('http://127.0.0.1:43210/first')
        driver.switch_to.new_window('tab')
        driver.get('http://127.0.0.1:43210/second')
        def saved(_):
            files = list((Path(tmp) / 'Default/Sessions').glob('Session_*'))
            if files:
                data = max(files, key=lambda f:f.stat().st_mtime).read_bytes()
                if b'/first' in data and b'/second' in data:
                    return data
                if data[:8] == b'SNSS\x05\x00\x00\x00':
                    return data[:8]
        data = WebDriverWait(driver,20).until(saved)
        (folder/'sample.bin').write_bytes(data)
        print('Chrome',driver.capabilities['browserVersion'],data[:8])
    finally:
        driver.quit()
        server.shutdown()
