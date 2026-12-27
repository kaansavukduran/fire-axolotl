# SPDX-License-Identifier: MPL-2.0
import os, json
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.support.ui import WebDriverWait
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'work/tools-test-artifacts'
OUT.mkdir(exist_ok=True)
passed = []

options = Options()
options.binary_location = os.environ['AION_NATIVE_BINARY']
options.add_argument('-headless')
options.accept_insecure_certs = False
options.set_preference('extensions.installDistroAddons', True)  # Undo geckodriver's test-only override.
options.set_preference('remote.prefs.recommended', False)
options.set_preference('browser.shell.checkDefaultBrowser', False)
driver = webdriver.Firefox(options=options, service=Service(os.environ['AION_GECKODRIVER'], service_args=['--allow-system-access'], log_output=str(OUT / 'geckodriver.log')))
wait = WebDriverWait(driver, 30)

def record(text):
    passed.append(text); print('PASS', text, flush=True)

from desktop_checks import check_addons, check_toolbar
try:
    driver.set_context('chrome')
    check_addons(driver, record)
    check_toolbar(driver, record, OUT)
finally:
    (OUT / 'results.json').write_text(json.dumps({'mode':'actual-compiled-fork-tools','passed':passed}, indent=2))
    driver.quit()
