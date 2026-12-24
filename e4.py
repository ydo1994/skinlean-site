from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    def h(r):
        u=r.request.url
        if 'localhost' in u or u.startswith(('data','blob')): return r.continue_()
        if 'script.google' in u or 'pay.grow' in u: print('REQ',u[:95],(r.request.post_data or '')[-150:]); return r.fulfill(status=200,body='ok')
        r.abort()
    U='http://localhost:8031'
    def new():
        pg=b.new_context(viewport={'width':360,'height':740},is_mobile=True).new_page();pg.on('pageerror',lambda e:print('ERR',e));pg.route('**/*',h);return pg
    def pay(pg,i):
        pg.locator('.cart').get_by_role('button',name='המשך לתשלום').click();pg.wait_for_timeout(200);pg.wait_for_timeout(300)
        for k,v in [('name','בדיקה'),('tel','0501234567'),('email','a@b.co'),('address-level2','חולון'),('address-line1','רחוב')]: pg.locator(f'input[autocomplete={k}]').fill(v)
        pg.locator('input[inputmode=numeric]').first.fill('1');pg.locator('.cart').screenshot(path='ck_'+i+'.png');pg.locator('.cart').get_by_role('button',name='המשך לתשלום').click();pg.wait_for_timeout(1200);print(i,pg.url[:45]);
        if 'localhost' in pg.url: print(pg.locator('.cart').inner_text()[-260:].replace('\n',' | '))
    for u in ('/','/product','/oil'):
        pg=new();pg.goto(U+u);pg.wait_for_timeout(1500);print(u,pg.title(),pg.evaluate('document.documentElement.scrollWidth'),'{{' in pg.inner_text('body'))
    pg=new();pg.goto(U+'/product');pg.wait_for_timeout(1500);print(pg.locator('.opts').inner_text().replace('\n',' | '))
    pg.locator('.bt .cta').click();pg.wait_for_timeout(400);print(pg.locator('.cart').inner_text().replace('\n',' | '));pay(pg,'kit1')
    pg=new();pg.goto(U+'/product');pg.wait_for_timeout(1500);pg.locator('.bt .cta').click();pg.wait_for_timeout(300);pg.locator('.up').click();pg.wait_for_timeout(300);print(pg.locator('.cart').inner_text().replace('\n',' | ')[:160]);pay(pg,'kit2')
    pg=new();pg.goto(U+'/oil');pg.wait_for_timeout(1500);pg.locator('.opt').nth(2).click();print(pg.locator('.bt .cta').inner_text());pg.locator('.bt .cta').click();pg.wait_for_timeout(300);print(pg.locator('.cart').inner_text().replace('\n',' | ')[:160]);print(pg.locator('.m-sticky').count())
    pay(pg,'oil3')
    pg=new();pg.goto(U+'/oil');pg.wait_for_timeout(1500);pg.locator('.bt').screenshot(path='oilbuy.png');pg.locator('.bt .cta').click();pg.wait_for_timeout(300);pg.locator('.cart').screenshot(path='oilcart.png')
    pg.goto(U+'/product');pg.wait_for_timeout(1500);pg.locator('.bt .cta').click();pg.wait_for_timeout(300);print('MIX',pg.locator('.cart').inner_text().replace('\n',' | '));pay(pg,'mix')

    pg=new();pg.goto(U+'/');pg.wait_for_timeout(1500);pg.get_by_role('button',name='הוספה לסל: שמן עיסוי').click();pg.wait_for_timeout(300);print('HOMEADD',pg.locator('.cart').inner_text().replace('\n',' | ')[:150])
    pg.keyboard.press('Escape');pg.reload();pg.wait_for_timeout(1500);pg.get_by_role('button',name='הוספה לסל: SkinLean Pro').click();pg.wait_for_timeout(300);print(pg.locator('.cart').inner_text().replace('\n',' | ')[:150]);pay(pg,'homeboth')
