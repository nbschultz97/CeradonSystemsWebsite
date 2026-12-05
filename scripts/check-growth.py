"""Isolated rendering and mocked inquiry regression; never sends a real message."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
import json

root = Path(__file__).resolve().parents[1]
out = root.parent / 'growth-evidence-20261205'
out.mkdir(exist_ok=True)
server = ThreadingHTTPServer(('127.0.0.1', 0), partial(SimpleHTTPRequestHandler, directory=str(root/'dist')))
Thread(target=server.serve_forever, daemon=True).start()
base = 'http://127.0.0.1:' + str(server.server_port)
results = []
with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    for width in [1440,390]:
        page = browser.new_page(viewport={'width':width,'height':950})
        for name in ['intelligent-systems','kestrel']:
            page.goto(base+'/'+name+'.html', wait_until='networkidle')
            assert page.locator('h1').count() == 1
            assert not page.evaluate('document.documentElement.scrollWidth > innerWidth')
            if name == 'intelligent-systems':
                assert page.locator('.capture form').count() == 0
                assert page.locator('.capture a').get_attribute('href') == '/contact.html?topic=intelligent-systems'
                assert page.locator('a[href="https://calendly.com/noah-ceradonsystems/30min"]').count() == 3
            else:
                assert page.locator('.kx-hero a[href*="intent=training-evaluation"]').count() == 1
            for element in page.locator('.reveal').all():
                element.scroll_into_view_if_needed()
            page.evaluate('window.scrollTo(0,0)')
            page.wait_for_timeout(400)
            page.screenshot(path=str(out/f'{name}-{width}-hero.png'))
            page.screenshot(path=str(out/f'{name}-{width}.png'), full_page=True)
            results.append({'page':name,'width':width,'passed':True})
        page.goto(base+'/contact.html?topic=kestrel&intent=training-evaluation')
        assert page.locator('#f-topic').input_value() == 'kestrel'
        assert 'Training objective:' in page.locator('#f-msg').input_value()
        intercepted=[]
        def intercept(route):
            intercepted.append(route.request.post_data)
            route.fulfill(status=200,content_type='application/json',body='{"ok":true}')
        page.route('https://formspree.io/**',intercept)
        page.locator('#f-name').fill('Isolated regression')
        page.locator('#f-email').fill('test@example.invalid')
        page.locator('form[data-contact] button[type=submit]').click()
        page.locator('form[data-contact] [data-status]').filter(has_text='Sent.').wait_for()
        assert len(intercepted)==1 and 'Training objective:' in intercepted[0]
        page.goto(base+'/contact.html?topic=intelligent-systems')
        assert page.locator('#f-topic').input_value() == 'intelligent-systems'
        assert page.locator('#f-msg').input_value() == ''
        page.close()
    browser.close()
server.shutdown()
(out/'regression.json').write_text(json.dumps({'results':results,'mock_inquiry_passed':True,'external_messages_sent':0},indent=2),encoding='utf-8')
print(json.dumps(results))
