# SPDX-License-Identifier: MPL-2.0
"""Drive an isolated virtual Android device against a local page."""
import http.server
import subprocess
import threading
import time
import xml.etree.ElementTree as ET
import re

APP = "org.fireaxolotl.browser"


def adb(*args):
    return subprocess.check_output(['adb', *args], text=True, timeout=120)


def labels():
    dump = adb('exec-out', 'uiautomator', 'dump', '/dev/tty')
    nodes = ET.fromstring(dump[:dump.index('</hierarchy>') + 12])
    return {node.get('content-desc') or node.get('text'):node.get('bounds')
            for node in nodes.iter('node') if node.get('package') == APP}


def find(text, click=False):
    data = {}
    for _ in range(10):
        time.sleep(1)
        try:
            data = labels()
        except (ValueError, ET.ParseError):
            continue
        if text in data:
            if click:
                x1,y1,x2,y2 = map(int, re.findall(r'\d+', data[text]))
                adb('shell','input','tap',str((x1+x2)//2),str((y1+y2)//2))
            print('PASS', text, flush=True)
            return
    raise AssertionError((text, data))


class Site(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type','text/html')
        self.end_headers()
        self.wfile.write(b'<title>Gecko mobile test</title><h1>Fire Axolotl</h1>')


server = http.server.ThreadingHTTPServer(('127.0.0.1', 8228), Site)
threading.Thread(target=server.serve_forever, daemon=True).start()
try:
    print(adb('install','emulator.apk'))
    adb('reverse','tcp:8228','tcp:8228')
    adb('logcat','-c')
    adb('shell','am','start','-W','-n',APP+'/.BrowserActivity')
    find('Search the web')
    adb('shell','am','start','-W','-a','android.intent.action.VIEW','-d','http://127.0.0.1:8228/',APP)
    find('Gecko mobile test')
    find('Menu',True)
    find('Save bookmark',True)
    find('Menu',True)
    find('Extensions',True)
    find('uBlock Origin')
    find('Search by Image')
    adb('shell','input','keyevent','4')
    adb('shell','am','force-stop',APP)
    adb('shell','am','start','-W','-n',APP+'/.BrowserActivity')
    find('Gecko mobile test')
    find('Menu',True)
    find('Remove bookmark')
finally:
    log=adb('logcat','-d')
    print('\n'.join(line[:260] for line in log.splitlines() if any(
        t in line for t in [' E AndroidRuntime:', ' E Axolotl:', 'GeckoView:WebExtension',' E Gecko',' F Gecko',' E AndroidRuntime']))[-3800:])
    server.shutdown()
