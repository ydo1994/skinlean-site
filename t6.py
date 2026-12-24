from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_context(viewport={'width':390,'height':844},is_mobile=True).new_page()
    pg.on('pageerror',lambda e:print('ERR',e))
    pg.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url or r.request.url.startswith(('data','blob')) else r.abort())
    for u in('/','/product','/oil'):
        pg.goto('http://localhost:8031'+u);pg.wait_for_timeout(1500)
        print(u,pg.locator('.stop').count(),pg.locator('.stop').first.inner_text().replace('\n',' | ') if pg.locator('.stop').count() else '')
        for k in('terms','shipping','cancel','warranty','privacy','a11y'):
            pg.evaluate("k=>document.querySelector(`footer a[href='#${k}']`).click()",k);pg.wait_for_timeout(100)
            d=pg.locator('#'+k);print(' ',k,d.evaluate('e=>e.open'),len(d.inner_text()),end='')
        print(' w',pg.evaluate('document.documentElement.scrollWidth'))
    pg.goto('http://localhost:8031/product');pg.wait_for_timeout(1500)
    pg.locator('.stop').first.screenshot(path='stop.png')
    pg.evaluate("document.querySelector('#warranty').open=true");pg.wait_for_timeout(300);pg.locator('#warranty').scroll_into_view_if_needed();pg.evaluate("document.querySelector('#warranty').scrollIntoView()");pg.wait_for_timeout(300);pg.screenshot(path='war.png')
