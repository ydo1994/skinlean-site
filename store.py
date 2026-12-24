import urllib.parse
from catalog import PRODUCTS
def store(IM,L,STRIP,SHIELD,TRUCK,WA_I):
    c=''
    for p in PRODUCTS:
        soon=p['status']!='in'
        im=f'<img src="{IM(*p["img"])}" alt="{p["name"]}" loading="lazy">' if p['img'] else '<span class="lph" aria-hidden="true">skinlean</span>'
        tag='<em class="tg">בקרוב</em>' if soon else ''
        if soon:
            wa='https://wa.me/972548194446?text='+urllib.parse.quote(f'היי SkinLean, אשמח לעדכון כש{p["name"]} מגיע למלאי')
            act=f'<p class="pp st">עוד לא במלאי</p><a class="nt" href="{wa}" target="_blank" rel="noopener">עדכנו אותי כשמגיע</a>'
            media=f'<div class="pi">{im}{tag}</div>'
        else:
            was=f' <s class="num">{p["was"]}</s>' if p.get('was') else ''
            act=f'<p class="pp"><span class="num">{p["price"]}</span>{was}</p><button type="button" class="nt" sc-camel-on-click="{{{{{p["add"]}}}}}" aria-label="הוספה לסל: {p["name"]}">הוספה לסל</button>'
            media=f'<a class="pi" href="{p["href"]}" tabindex="-1">{im}</a>'
        nm=p['name'] if soon else f'<a href="{p["href"]}">{p["name"]}</a>'
        c+=f'<li class="{"soon" if soon else ""}">{media}<div class="pd"><h3>{nm}</h3><p class="pk">{p["kind"]}</p><p>{p["line"]}</p>{act}</div></li>'
    hero=f'''<section class="hh"><picture><source media="(min-width: 761px)" srcset="{IM('home-hero',2000)}"><img src="{IM('home-hero-m',940)}" alt="אישה בחלוק לבן יושבת על כורסה ליד חלון גדול" fetchpriority="high"></picture><div class="hp"><em>נשלח מהארץ</em><h1>טיפוח גוף בבית. בלי תורים ובלי מחירי קליניקה.</h1><p>מוצרים שבחרנו בקפידה, משלוח מהארץ ומענה בעברית בוואטסאפ.</p>{L('לכל המוצרים','cta','#shop')}</div></section>'''
    news='https://wa.me/972548194446?text='+urllib.parse.quote('היי SkinLean, אשמח לעדכון כשמגיעים מוצרים חדשים')
    def tile(img,alt,h,t,b,u,ic,n): return f'<li><div class="tp"><img src="{IM(img,792)}" alt="{alt}" loading="lazy"><div class="tt"><h3>{h}</h3><p>{t}</p><a href="{u}">{b}</a></div></div><p class="tn">{ic}<span>{n}</span></p></li>'
    tiles=f'''<section class="hs"><div class="hw"><h2>לבחור לפי סוג הטיפוח</h2><p class="hl">מכשירים, שמנים ומוצרים חדשים שמצטרפים.</p><ul class="tl">{tile('home-window','אישה בחלוק לבן ליד חלון','מכשירי טיפוח לגוף','לשגרה קצרה בבית, בזמן שנוח לך.','למכשירים','/product',SHIELD,'<b>שנת אחריות</b> על מכשירים')}{tile('home-oil','קערית זכוכית עם שמן על משטח אבן','שמני גוף','לעיסוי נעים ולהחלקה נוחה על העור.','לשמנים','/oil',TRUCK,'<b>עד הבית</b>, 7–14 ימי עסקים')}{tile('home-care','ידיים מורחות קרם על הזרוע','מוצרים חדשים בדרך','כתבו לנו ונעדכן כשמשהו חדש מגיע.','עדכנו אותי',news,WA_I,'<b>שירות בוואטסאפ</b> בעברית')}</ul></div></section>'''
    ab=f'''<section class="hs"><div class="hw ha"><img src="{IM('home-still',1480)}" alt="מגבות לבנות, קערת אבן וענף אקליפטוס" loading="lazy"><div><h2>טיפוח שבחרנו בקפידה, ושירות שעומד מאחוריו.</h2><p><span class="brand">SkinLean</span> מביא טיפוח גוף שאפשר לעשות בבית, בלי תורים, בלי מחירי קליניקה ובלי הבטחות ריקות. עונים לכל שאלה בוואטסאפ.</p><p>עם אחריות לשנה וזמינות בוואטסאפ, שירות אמיתי ומשלוח מהארץ.</p></div></div></section>'''
    shop=f'<section id="shop" class="hs"><div class="hw"><h2>המוצרים שלנו</h2><ul class="grid">{c}</ul></div></section>'
    return '<div class="hm">'+hero+shop+tiles+'<div class="hs hb"><div class="hw">'+STRIP.replace('<b>משלוח חינם</b>עד הבית','<b>משלוח חינם</b>לערכות, עד הבית')+'</div></div>'+ab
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
/* ===== מראה יוקרתי: כותרות סריף, תכלת קריר, לוגו מחובר ===== */
@font-face{font-family:'FrankR';font-weight:400;font-display:swap;src:url(/media/frl-he-400.woff2) format('woff2');unicode-range:U+0307-0308,U+0590-05FF,U+200C-2010,U+20AA,U+25CC,U+FB1D-FB4F}
@font-face{font-family:'FrankR';font-weight:400;font-display:swap;src:url(/media/frl-la-400.woff2) format('woff2');unicode-range:U+0000-00FF,U+2000-200B,U+2011-206F,U+20AC,U+2122}
h1,h2,h1 *,h2 *{font-family:'FrankR','Frank Ruhl Libre',Georgia,serif !important;font-weight:400 !important;letter-spacing:0 !important}
.sec h2,.hero-t h1,.hero-t h2{font-size:clamp(33px,8.8vw,50px);line-height:1.1}
.cta,.cta:hover{box-shadow:none}
.cta,.cta2,.nt{border-radius:10px !important}
h1 .brand,h2 .brand{font-family:'FrankR',Georgia,serif !important;font-weight:400 !important}
/* כותרת עליונה: לוגו קטן בצד, אייקונים מולו */
header>div:first-child{padding:8px 20px !important;gap:4px !important;min-height:44px}
header>div:first-child>div{width:auto !important;gap:2px !important}
header>div:first-child>a{order:0}header>div:first-child>div:first-child{order:2}header>div:first-child>div:last-child{order:1;margin-inline-start:auto}
header .sl-logo{font-size:25px !important}
@media (min-width:1000px){header>div:first-child{min-height:56px}header .sl-logo{font-size:28px !important}.nav-desktop{position:absolute;left:0;right:0;top:0;height:72px;align-items:center;padding:0 !important;gap:30px !important;letter-spacing:0 !important;font-weight:400 !important;pointer-events:none}.nav-desktop a{pointer-events:auto}}
/* דף הבית */
.hm{background:#fff;color:#1C2B5A;font-family:'RubikV','Rubik',sans-serif}.hm p{margin:0}.hm ul{list-style:none;margin:0;padding:0}
.hw{max-width:1160px;margin:0 auto;padding:0 20px}.hs{padding:52px 0 0}.hm h2{margin:0;font-size:clamp(33px,8.6vw,46px);line-height:1.12;text-wrap:balance}
.hl{margin-top:10px !important;font-size:17px;line-height:1.5;color:#56628A}
.hh{background:#F3F5F6}.hh img{display:block;width:100%;aspect-ratio:1/.86;object-fit:cover;object-position:50% 60%}
.hp{padding:20px 20px 26px;display:flex;flex-direction:column;align-items:flex-start;gap:12px}.hp em{padding:6px 14px;border:1px solid #1C2B5A;border-radius:999px;font-style:normal;font-size:14px}
.hp h1{margin:0;font-size:clamp(35px,9.4vw,44px);line-height:1.1;text-wrap:balance}.hp p{font-size:17px;line-height:1.5;color:#34426E}.hp .cta{width:100%;margin-top:6px;min-height:52px;font-size:17px}
.grid{margin-top:24px !important;gap:30px 12px}.pi{border-radius:12px;background:#F3F5F6;aspect-ratio:4/5}.pi img{object-fit:contain;mix-blend-mode:multiply}
.pd{padding-top:12px;gap:3px}.pd h3{font-size:17px;font-weight:500 !important}.pd h3 a{color:inherit;text-decoration:none}.pd p{font-size:15px;color:#56628A}.pd .pk{color:#56628A;display:none}.pd .pp{font-size:16px;color:#1C2B5A;padding-top:4px}.pd .pp.st{color:#56628A}.pd .pp s{color:#7A8290}
.nt{background:none;border:1px solid #C9D0D6;min-height:44px;font-size:15px;width:100%;box-sizing:border-box;cursor:pointer;color:#1C2B5A}
.tg{background:#fff;color:#1C2B5A}.lph{font-family:'Quicksand',sans-serif;font-size:21px;font-weight:600;color:#C3CCD3}
.tl{display:grid;gap:18px;margin-top:24px !important}.tl li{border-radius:12px;overflow:hidden;background:#F3F5F6}.tp{position:relative;display:grid}.tp>*{grid-area:1/1}.tp img{display:block;width:100%;aspect-ratio:1/1.12;object-fit:cover}
.tt{align-self:end;padding:90px 16px 16px;color:#fff;background:linear-gradient(transparent,rgba(24,28,34,.72))}.hm .tt h3{margin:0 0 6px;font:400 30px/1.12 'FrankR',serif !important}.tt p{font-size:16px;line-height:1.45}
.tt a{display:flex;align-items:center;justify-content:center;min-height:48px;margin-top:16px;border-radius:10px;background:#fff;color:#1C2B5A;text-decoration:none;font-weight:500}
.tn{display:flex;align-items:center;gap:12px;padding:14px 16px;font-size:16px;color:#34426E}.tn svg{flex:none;color:#1C2B5A}.tn b{color:#1C2B5A}
.hb .strip{border:0;padding:22px 8px;border-radius:12px;background:#F3F5F6}
.ha{display:grid;gap:20px}.ha img{display:block;width:100%;aspect-ratio:3/2;object-fit:cover;border-radius:12px}.ha p{margin-top:14px;font-size:17px;line-height:1.6;color:#34426E}
.hm .contact{background:#fff;padding-top:52px}.hm .ask{background:#F3F5F6 !important;box-shadow:none}.hm .ask .rings{display:none}.hb .strip svg{color:#1C2B5A}
@media (min-width:761px){.hs{padding-top:84px}.hw{padding:0 32px}.hh{position:relative}.hh img{aspect-ratio:auto;height:min(52vw,720px);object-position:0 60%}.hp{position:absolute;inset-block:0;right:max(32px,calc(50% - 548px));width:min(40%,470px);padding:0;justify-content:center;gap:18px}.hp h1{font-size:clamp(38px,4.4vw,62px)}.hp p{font-size:19px}.hp .cta{width:auto;padding-inline:44px}.grid{gap:44px 20px}.pd h3{font-size:19px}.pd p{font-size:16px}.tl{grid-template-columns:repeat(3,1fr)}.ha{grid-template-columns:1.25fr 1fr;align-items:center;gap:56px}.hm .contact{padding-top:84px}}
'''
