import urllib.parse
from catalog import PRODUCTS
def store(IM,L,STRIP):
    c=''
    for p in PRODUCTS:
        soon=p['status']!='in'
        im=f'<img src="{IM(*p["img"])}" alt="{p["name"]}" loading="lazy">' if p['img'] else '<span class="lph" aria-hidden="true">skin<b>lean</b></span>'
        tag='<em class="tg">בקרוב</em>' if soon else ''
        if soon:
            wa='https://wa.me/972548194446?text='+urllib.parse.quote(f'היי SkinLean, אשמח לעדכון כש{p["name"]} מגיע למלאי')
            act=f'<p class="st">עוד לא במלאי</p><a class="nt" href="{wa}" target="_blank" rel="noopener">עדכנו אותי כשמגיע</a>'
            media=f'<div class="pi">{im}{tag}</div>'
        else:
            was=f' <s class="num">{p["was"]}</s>' if p.get('was') else ''
            act=f'<p class="pp"><b class="num">{p["price"]}</b>{was}</p><a class="nt go" href="{p["href"]}">לפרטים ולהזמנה</a>'
            media=f'<a class="pi" href="{p["href"]}" tabindex="-1">{im}</a>'
        c+=f'<li class="{"soon" if soon else ""}">{media}<div class="pd"><h3>{p["name"]}</h3><p class="pk">{p["kind"]}</p><p>{p["line"]}</p>{act}</div></li>'
    hero=f'''<section class="shero"><img src="{IM('l-confidence',900)}" alt="אישה יושבת על כורסה בבית, ולצידה מכשיר SkinLean Pro"><div class="sht"><h1>טיפוח גוף בבית. בלי תורים ובלי מחירי קליניקה.</h1><p>מוצרים שבחרנו בקפידה, משלוח מהארץ ומענה בעברית בוואטסאפ.</p>{L('לכל המוצרים','cta','#shop')}</div></section>'''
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
'''
