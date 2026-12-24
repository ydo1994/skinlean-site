from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h in((390,844),(1280,860)):
        pg=b.new_context(viewport={'width':w,'height':h},is_mobile=w<500).new_page();pg.on('pageerror',lambda e:print('ERR',e))
        pg.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url or r.request.url.startswith(('data','blob')) else r.abort())
        pg.goto('http://localhost:8031/');pg.wait_for_timeout(2000)
        for k in range(1,14): pg.evaluate("window.scrollTo(0,%d)"%(k*800));pg.wait_for_timeout(150)
        pg.evaluate("window.scrollTo(0,0)");pg.wait_for_timeout(300);print(w,pg.evaluate('document.documentElement.scrollWidth'))
        pg.screenshot(path=f'n{w}.png',full_page=True)
a=Image.open('n390.png').convert('RGB');d=Image.open('n1280.png').convert('RGB')
c=Image.new('RGB',(1240,1500),'white')
for i in range(2): c.paste(a.crop((0,i*1500,390,(i+1)*1500)),(i*410,0))
c.paste(d.crop((0,0,1280,1900)).resize((420,623)),(820,0));c.save('c.png')
