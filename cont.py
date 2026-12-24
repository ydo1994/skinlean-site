from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_context(viewport={'width':390,'height':844},is_mobile=True).new_page()
    pg.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url or r.request.url.startswith(('data','blob')) else r.abort())
    def L(u):
        pg.goto('http://localhost:8031'+u);pg.wait_for_timeout(1500);pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
        return [x.strip() for x in pg.inner_text('body').split('\n') if x.strip()]
    h,q,o=L('/'),L('/product'),L('/oil'); s=set(q)|set(o)
    print('HOME ONLY:'); [print('  ',x) for x in dict.fromkeys(h) if x not in s]
    open('/tmp/'+(sys.argv[1] if len(sys.argv)>1 else 'c')+'.txt','w').write('\n'.join(dict.fromkeys(h+q+o)))
