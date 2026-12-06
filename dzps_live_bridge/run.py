import json
import time
from playwright.sync_api import sync_playwright

with open('/data/options.json') as f:
    widget_id = int(json.load(f)['widget_id'])
url = f'https://widgets.volleystation.com/court/{widget_id}?side_force=home'
print(f'Test lokalny: {url}', flush=True)
try:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        try:
            page = browser.new_page(viewport={'width': 800, 'height': 600})
            response = page.goto(url, wait_until='domcontentloaded', timeout=45000)
            print('HTTP:', response.status if response else 'brak odpowiedzi')
            page.wait_for_timeout(10000)
            print('Tytul:', page.title())
            print('Rozmiar dokumentu:', page.locator('body').count())
            page.screenshot(path='/tmp/widget.png')
            print('Zrzut lokalny wykonany. Nie pobierano danych meczowych ani tokenow.')
        finally:
            browser.close()
except Exception as exc:
    print('Blad testu:', type(exc).__name__, str(exc))
print('Test zakonczony. Zatrzymaj dodatek w HA.')
while True:
    time.sleep(60)
