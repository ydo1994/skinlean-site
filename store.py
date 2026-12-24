import urllib.parse
from catalog import PRODUCTS
def store(IM,L,STRIP):
    c=''
    for p in PRODUCTS:
        soon=p['status']!='in'
        im=f'<img src="{IM(*p["img"])}" alt="{p["name"]}" loading="lazy">' if p['img'] else '<span class="lph" aria-hidden="true"><img src="/media/logo.svg" alt=""></span>'
        tag='<em class="tg">בקרוב</em>' if soon else ''
        if soon:
            wa='https://wa.me/972548194446?text='+urllib.parse.quote(f'היי SkinLean, אשמח לעדכון כש{p["name"]} מגיע למלאי')
            act=f'<p class="st">עוד לא במלאי</p><a class="nt" href="{wa}" target="_blank" rel="noopener">עדכנו אותי כשמגיע</a>'
            media=f'<div class="pi">{im}{tag}</div>'
        else:
            was=f' <s class="num">{p["was"]}</s>' if p.get('was') else ''
            act=f'<p class="pp"><b class="num">{p["price"]}</b>{was}</p><button type="button" class="nt go" sc-camel-on-click="{{{{{p["add"]}}}}}" aria-label="הוספה לסל: {p["name"]}">הוספה לסל</button><a class="mr" href="{p["href"]}">לפרטים ולהזמנה</a>'
            media=f'<a class="pi" href="{p["href"]}" tabindex="-1">{im}</a>'
        nm=p['name'] if soon else f'<a href="{p["href"]}">{p["name"]}</a>'
        c+=f'<li class="{"soon" if soon else ""}">{media}<div class="pd"><h3>{nm}</h3><p class="pk">{p["kind"]}</p><p>{p["line"]}</p>{act}</div></li>'
    hero=f'''<section class="shero"><picture><source media="(min-width: 761px)" srcset="{IM('hero-d',2400)}"><img src="{IM('hero-m',1200)}" alt="ערכת SkinLean Pro על במה תכולה: מכשיר לבן-זהב, מברשת עיסוי ובקבוקון שמן" fetchpriority="high"></picture><div class="sht"><h1>טיפוח גוף בבית. בלי תורים ובלי מחירי קליניקה.</h1><p>מוצרים שבחרנו בקפידה, משלוח מהארץ ומענה בעברית בוואטסאפ.</p>{L('לכל המוצרים','cta','#shop')}</div></section>'''
    return hero+STRIP.replace('<b>משלוח חינם</b>עד הבית','<b>משלוח חינם</b>לערכות, עד הבית')+f'<section id="shop" class="sec shop"><div class="w"><h2>המוצרים שלנו</h2><ul class="grid">{c}</ul></div></section>'
CSS='''
.shero{position:relative;background:#EDF7FD}.shero img{display:block;width:100%;aspect-ratio:1/1;object-fit:cover;object-position:50% 40%}
.sht{padding:26px 22px 34px;display:flex;flex-direction:column;gap:16px;color:#1C2B5A}.sht h1{margin:0;font-family:'RubikV','Rubik',sans-serif;font-size:clamp(33px,9.2vw,56px);line-height:1.1;font-weight:500;letter-spacing:-.01em;text-wrap:balance}.sht p{margin:0;font-size:18px;line-height:1.5;color:#34426E}
.shop{background:#fff;padding-top:44px !important;padding-bottom:52px !important}.shop h2{margin:0 0 22px}
.grid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:28px 14px}.grid li{display:flex;flex-direction:column;min-width:0}
.pi{position:relative;display:block;border-radius:22px;overflow:hidden;background:#EDF7FD;aspect-ratio:1/1}.pi img{display:block;width:100%;height:100%;object-fit:cover;mix-blend-mode:multiply}
.lph{position:absolute;inset:0;display:grid;place-content:center;grid-auto-flow:column;direction:ltr;font-family:'Quicksand','Rubik',sans-serif;font-size:24px;font-weight:600;color:#9DB4CC}.lph b{font-weight:600;color:#A9D3EC !important}
.tg{position:absolute;top:10px;right:10px;padding:4px 12px;border-radius:999px;background:#1C2B5A;color:#fff;font-style:normal;font-size:14px}
.pd{display:flex;flex-direction:column;gap:4px;flex:1;padding:12px 2px 0;color:#34426E}.pd p{margin:0;font-size:15px;line-height:1.4}.pd h3{margin:0;font-size:19px;line-height:1.25;color:#1C2B5A;font-weight:500}.pd .pk{color:#1F78AE}
.pd .pp{margin-top:auto;padding-top:8px;font-size:18px;color:#1C2B5A}.pd .pp s{font-size:14px;color:#56628A;white-space:nowrap}.pd .pp b{white-space:nowrap}.pd .st{margin-top:auto;padding-top:8px;color:#56628A}
.nt{display:flex;align-items:center;justify-content:center;min-height:46px;margin-top:8px;padding:0 8px;border:1px solid #1C2B5A;border-radius:999px;color:#1C2B5A;text-decoration:none;font-size:15px;text-align:center;line-height:1.2}.nt.go{background:#1C2B5A;color:#fff}
.nt:focus-visible{outline:3px solid #4FA9DE;outline-offset:2px}
.hero-t h2{margin:0;font-size:clamp(40px,11.8vw,60px);line-height:1.04;letter-spacing:-.015em;font-weight:500}
@media (min-width:761px){.shero{display:grid;grid-template-columns:1fr 1fr;align-items:center}.shero img{aspect-ratio:auto;height:560px}.sht{padding:40px 56px;max-width:600px}.sht .cta{align-self:flex-start;padding-inline:40px}.grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:40px 26px}.pd h3{font-size:22px}.pd p{font-size:16px}}
.star{background:#EDF7FD}.sec.oilsec{padding:20px 16px 32px}
.grid .soon:nth-child(3n) .pi{background:#E3F1FA}.grid .soon:nth-child(3n+1) .pi{background:#F1F6FB}
/* ===== מראה יוקרתי: כותרות סריף, תכלת קריר, לוגו מחובר ===== */
@font-face{font-family:'FrankR';font-weight:400;font-display:swap;src:url(/media/frl-he-400.woff2) format('woff2');unicode-range:U+0307-0308,U+0590-05FF,U+200C-2010,U+20AA,U+25CC,U+FB1D-FB4F}
@font-face{font-family:'FrankR';font-weight:400;font-display:swap;src:url(/media/frl-la-400.woff2) format('woff2');unicode-range:U+0000-00FF,U+2000-200B,U+2011-206F,U+20AC,U+2122}
h1,h2,h1 *,h2 *{font-family:'FrankR','Frank Ruhl Libre',Georgia,serif !important;font-weight:400 !important;letter-spacing:0 !important}
.sec h2,.hero-t h1,.hero-t h2{font-size:clamp(35px,9.4vw,54px);line-height:1.1}
.logo-s{display:block;height:46px;width:auto}
.cta,.cta:hover{box-shadow:none}
.shero{display:block;position:relative;overflow:hidden;background:#D5E5EF}.shero img{width:100%;height:auto;aspect-ratio:1200/2060;object-fit:cover;object-position:50% 100%}
.sht{position:absolute;inset:0;padding:30px 24px 26px;gap:12px;align-items:center;text-align:center;max-width:none}
.sht h1{font-size:clamp(34px,9.6vw,44px);line-height:1.08}.sht p{font-size:17px;line-height:1.45;max-width:21em}.sht .cta{margin-top:auto;width:100%}
h1 .brand,h2 .brand,span.brand h2{font-family:'FrankR',Georgia,serif !important;font-weight:400 !important}
.cimg,.cimg img{border-radius:8px !important}
button.nt{width:100%;cursor:pointer;border:0;font-size:16px}.pd h3 a{color:inherit;text-decoration:none}.mr{display:flex;align-items:center;justify-content:center;min-height:44px;color:#1C2B5A;font-size:15px;text-underline-offset:4px;text-decoration-color:#9CD0EE}
.shop h2{text-align:center;margin-bottom:28px}
.pi{border-radius:8px;background:#EEF4F8}.lph{background:linear-gradient(200deg,#DCE9F1,#F1F6F9)}.lph img{width:58%;height:auto;margin:auto;opacity:.32;object-fit:contain}
.tg{background:#fff;color:#1C2B5A}
.pd h3{font-family:'FrankR',serif !important;font-weight:400 !important;font-size:23px;line-height:1.15}
.pd .pk{order:-1;font-size:14px}
@media (min-width:761px){.shero{display:block}.shero img{aspect-ratio:auto;height:min(46vw,680px);min-height:520px;object-position:50% 82%}.sht{inset:0 max(5vw,calc(50% - 560px)) 0 auto;width:min(42%,500px);padding:0;justify-content:center;align-items:flex-start;text-align:start;gap:20px}.sht h1{font-size:clamp(44px,4.6vw,66px)}.sht p{font-size:20px}.sht .cta{margin-top:10px;width:auto;align-self:flex-start;padding-inline:48px}.logo-s{height:58px}.pd h3{font-size:27px}}
'''
