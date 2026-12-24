import re,json,shutil,os,sys
SRC='base/index.html'
s=open(SRC).read()
m=re.search(r'(<script type="__bundler/template"[^>]*>)(.*?)(</script>)',s,re.S)
t=json.loads(m.group(2))
def cut(a,b,new,inc=False):
    global t
    i=t.index(a); j=t.index(b,i)+(len(b) if inc else 0); t=t[:i]+new+t[j:]
def rep(a,b,n=1):
    global t
    assert t.count(a)>=1,a[:60]
    t=t.replace(a,b) if n==0 else t.replace(a,b,n)

svg=lambda d:f'<svg width="22" height="22" sc-camel-view-box="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
TRUCK=svg('<path d="M3 7h11v9H3zM14 10h4l3 3v3h-7"></path><circle cx="7" cy="17" r="1.6"></circle><circle cx="17" cy="17" r="1.6"></circle>')
BACK=svg('<path d="M4 12a8 8 0 1 0 3-6.2M4 4v4h4"></path>')
SHIELD=svg('<path d="M12 3l7 3v6c0 4-3 7-7 9-4-2-7-5-7-9V6z"></path>')
CK='<svg width="22" height="22" sc-camel-view-box="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7"></path></svg>'
PRICE='<div class="pr"><span class="num pr-now">{{priceLabel}}</span><span class="pr-side"><span class="num pr-was">{{wasLabel}}</span><span class="pr-save">חוסכים {{saveLabel}}</span></span></div>'
CTA='<button type="button" class="cta" sc-camel-on-click="{{addToCart}}">הוספה לסל</button>'
TRUST=f'<ul class="trust"><li>{TRUCK}<span><b>משלוח חינם</b> עד הבית</span></li><li>{BACK}<span><a href="#cancel"><b>ביטול</b> תוך 14 יום</a></span></li><li>{SHIELD}<span><b>שנת אחריות</b> מלאה</span></li></ul>'.replace(' מלאה','')
def checks(items): return '<ul class="ck">'+''.join(f'<li>{CK}<span>{x}</span></li>' for x in items)+'</ul>'

# ---- hero: keep the video block as is, re-order around it
i=t.index('<sc-if value="{{heroIsVideo}}"'); j=t.index('<section id="videos"')
vid=t[i:j]; vid=vid[:vid.index('</section>')].rstrip()
assert vid.endswith('</div>\n</div>'); vid=vid[:-len('</div>\n</div>')]
KIT='326938c1-d9f7-4081-9928-17eea7e10e0c'
WAVE=lambda c,cls='':f'<svg class="wave {cls}" sc-camel-view-box="0 0 390 40" preserveAspectRatio="none" aria-hidden="true"><path d="M0 22C70 2 130 4 200 20S330 40 390 14V41H0Z" fill="{c}"></path></svg>'
WAVE2=lambda c:f'<svg class="wave line" sc-camel-view-box="0 0 390 40" preserveAspectRatio="none" aria-hidden="true"><path d="M0 14C80 34 140 34 210 18S330 -2 390 18V41H0Z" fill="{c}"></path></svg>'
RINGS='<svg class="rings" sc-camel-view-box="0 0 400 400" fill="none" stroke="currentColor" aria-hidden="true"><circle cx="200" cy="200" r="70"></circle><circle cx="200" cy="200" r="105"></circle><circle cx="200" cy="200" r="145"></circle><circle cx="200" cy="200" r="190"></circle></svg>'
ico=lambda d:f'<span class="ico"><svg width="30" height="30" sc-camel-view-box="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg></span>'
I_VAC=ico('<path d="M6 25c5 0 6-3 6-7a4 4 0 0 1 8 0c0 4 1 7 6 7"></path><path d="M9 11a7 7 0 0 1 14 0"></path><path d="M16 11V4M13 7l3-3 3 3"></path>')
I_HEAT=ico('<path d="M10 26c-4-5 4-8 0-13s0-7 1-8M16 26c-4-5 4-8 0-13s0-7 1-8M22 26c-4-5 4-8 0-13s0-7 1-8"></path>')
I_LIGHT=ico('<circle cx="16" cy="16" r="5"></circle><path d="M16 4v3M16 25v3M4 16h3M25 16h3M7.5 7.5l2 2M22.5 22.5l2 2M24.5 7.5l-2 2M9.5 22.5l-2 2"></path>')
Y='<svg width="22" height="22" sc-camel-view-box="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" role="img" aria-label="כן"><path d="M5 12.5l4.5 4.5L19 7"></path></svg>'
N='<svg class="no-" width="18" height="18" sc-camel-view-box="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" role="img" aria-label="לא"><path d="M6 6l12 12M18 6L6 18"></path></svg>'
ROWS=''.join(f'<tr><th scope="row">{a}</th>'+''.join(f'<td>{Y if c=="1" else N}</td>' for c in v)+'</tr>' for a,v in [('יניקת ואקום','100'),('חימום נעים','100'),('אור אדום','100'),('בלי להתאמץ בידיים','110'),('קונים פעם אחת','101')])
hero=f'''<section id="product" class="hero"><div class="hero-g">
<div class="hero-v">{vid}{WAVE('#F3FAFE','over')}</div>
<div class="hero-t">
<h1><span class="hook">נמאס מהצלוליט?</span>בלי זריקות.<br>בלי כימיקלים.</h1>
<p class="sub"><b>מכשיר ואקום לאזורי הצלוליט.</b> יניקה, חום ואור אדום, לעור שנראה חלק, מתוח וצעיר יותר.</p>
{PRICE}
{CTA}
<p class="pay">ערכה מלאה: מכשיר, שמן, מברשת ומדריך.<br>אפשר לשלם <b>עד 3 תשלומים</b></p>
{TRUST}
</div></div></section>

<section class="nums"><ul>
<li><b class="num">9</b><span>עוצמות ואקום</span></li><li><b class="num">9</b><span>עוצמות חום</span></li><li><b class="num"><span dir="ltr">50°</span></b><span>חום מרבי</span></li><li><b class="num">10</b><span>דקות לאזור</span></li>
</ul></section>

<section class="sec why"><div class="w"><div class="halo">{RINGS}<img src="/media/device-cut.png" alt="מכשיר SkinLean Pro לבן-זהב"></div><div><h2>לעור שנראה חלק, מתוח וצעיר יותר</h2>
{checks(['לירכיים, לישבן ולבטן','<b>9 עוצמות</b> ואקום','<b>9 עוצמות</b> חום','<b>אור אדום</b> שעובד יחד עם העיסוי','<b>אלחוטי</b>, בלי חוט בזמן השימוש'])}</div></div></section>
{WAVE('#EDF7FD')}
<section class="sec vs">{RINGS}<div class="w"><h2>ניסית כבר כל קרם?</h2>
<dl><div><dt>קרם</dt><dd>נשאר על העור</dd></div><div><dt>זריקות</dt><dd>מכניסות חומר לגוף</dd></div></dl>
<div class="ans"><h3><span class="brand">SkinLean</span> עובד מבחוץ</h3><ul><li>בלי זריקות</li><li>בלי כימיקלים</li><li>בלי מחטים</li></ul><p>שום דבר לא נכנס לגוף. הכול עובד מבחוץ: יניקה בהשראת כוסות רוח, חום ואור אדום.</p></div>
</div></section>
{WAVE2('#FFFFFF')}
<section class="sec cmp"><div class="w"><h2><span class="brand">SkinLean</span> מול מה שכבר ניסית</h2>
<table><thead><tr><td></td><th scope="col"><span class="brand">SkinLean</span></th><th scope="col">קרם לצלוליט</th><th scope="col">עיסוי בידיים</th></tr></thead><tbody>{ROWS}</tbody></table>
<div class="dress"><h3>בלי למשוך את השמלה למטה</h3><p>כשהעור מרגיש חלק יותר, פשוט לובשים ויוצאים.</p></div></div></section>
<section class="sec tech"><div class="w"><h2>כוסות רוח, חום ואור אדום. במכשיר אחד.</h2><p class="lead">3 טכנולוגיות לעור מתוח</p><ul>
<li><div class="ph"><img src="/media/97e89319a18beb6d974419ef53536566.jpg" alt="כף יד על ראש הוואקום של המכשיר" loading="lazy">{I_VAC}</div><div><h3>יניקת ואקום</h3><p class="big">9 עוצמות</p><p>שואבת ומשחררת את העור בעיסוי קצבי, ל<b>תחושת עור מתוח</b> ומראה חלק ואחיד יותר.</p></div></li>
<li><div class="ph"><img src="/media/46ea734c28c584c383c60abcadcddf36.jpg" alt="המכשיר על העור בזמן חימום" loading="lazy">{I_HEAT}</div><div><h3>חום</h3><p class="big"><span dir="ltr">45–50°</span></p><p>מחמם את האזור בזמן העיסוי, ל<b>עור רך</b> ותחושה נעימה.</p></div></li>
<li><div class="ph"><img src="/media/d3f175eabeeaafb82d8a36bd24e5fd8b.jpg" alt="טבעת האור האדום בראש המכשיר" loading="lazy">{I_LIGHT}</div><div><h3>אור אדום</h3><p class="big">טבעת לדים</p><p>נדלקת <b>יחד עם העיסוי</b>, סביב ראש המכשיר.</p></div></li>
</ul></div></section>
{WAVE('#EDF7FD')}
'''
cut('<section id="product"','<section id="videos"',hero)

# ---- videos heading
cut('<div style="font-size: 13px; font-weight: 500; letter-spacing: 3px; color: #8A6A2F"><span class="brand">SkinLean</span> בפעולה</div>','</h2>','<h2 style="margin: 0; font-size: clamp(30px, 7vw, 40px); line-height: 1.15"><span class="brand">SkinLean</span> בפעולה</h2>',True)
rep('<div style="display: flex; gap: 10px; justify-content: center; overflow-x: auto; padding: 4px 2px">','<div class="thumbs">')
rep('style="flex: 0 0 auto; width: 72px; aspect-ratio: 9 / 16; padding: 0;','style="flex: 1 1 0; min-width: 0; max-width: 72px; aspect-ratio: 9 / 16; padding: 0;')

# ---- technology
AR=lambda d:f'<svg class="mv" sc-camel-view-box="0 0 100 100" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
UP=AR('<path d="M22 84C14 60 16 38 28 18M17 28l11-11 7 14"></path>'); SIDE=AR('<path d="M84 80H40M50 69L39 80l11 11"></path>')
def cd(n,vis,a,b): return f'<li><div class="vis">{vis}<span class="n num">{n}</span></div><div><h3>{a}</h3><p>{b}</p></div></li>'
def pic(f): return f'<img src="/media/{f}" alt="" loading="lazy">'
techs=''
def wk(a,b,c,k=''): return f'<li{k}><span>{a}</span><div><h3>{b}</h3><p>{c}</p></div></li>'
month=WAVE2('#FFFFFF')+'<section class="sec month"><div class="w"><h2>החודש הראשון עם <span class="brand">SkinLean</span></h2><p class="lead"><b>10 דקות, 3–4 פעמים בשבוע.</b> כל גוף מגיב אחרת ואין התחייבות לתוצאה. כך נראה חודש טיפוסי:</p><ol>'+\
wk('שבוע 1','עור רך וזוהר','תחושת עור חלק וחם, ומראה רענן מיד אחרי השימוש.')+\
wk('שבוע 2','עור גמיש יותר','העור מרגיש רך וגמיש, והאדמומיות אחרי השימוש קלה יותר.')+\
wk('שבוע 3','תחושת עור מתוח','העור מרגיש מתוח וחלק יותר באזורים שמטפלות בהם.')+\
wk('יום 30','מראה חלק יותר','עם שימוש קבוע העור יכול להיראות חלק ואחיד יותר, גם באזורי הצלוליט.',' class="end"')+'</ol></div></section>\n\n'
know='<section id="know" class="sec know"><div class="w"><h2>איך משתמשים</h2><ul class="facts"><li><b class="num">10</b> דקות לאזור</li><li><b class="num">3–4</b> פעמים בשבוע</li></ul><ol class="flow">'+\
cd(1,pic('step-oil.jpg'),'מורחים שמן','שכבה דקה על האזור, כדי שהמכשיר יחליק בקלות.')+\
cd(2,'<div class="lvl" aria-hidden="true">'+RINGS+'<b class="num">1</b></div>','מתחילים מרמה 1','<b>תמיד מהרמה הנמוכה.</b> עולים רק אם נעים.')+\
cd(3,pic('step-glide.jpg')+UP,'מחליקים מלמטה למעלה','עם שמן, בתנועה רציפה, בלי להישאר במקום אחד.')+\
cd(4,pic('step-release.jpg')+SIDE,'משחררים הצידה','<b>לא מרימים ישר למעלה.</b> מושכים קלות לצד, האוויר נכנס והיניקה משתחררת מיד.')+\
'</ol><div class="notes"><div class="ok"><h3>המכשיר חזק, אין סיבה להיבהל</h3><p>ברגע הראשון היניקה מפתיעה: העור נמשך פנימה לתוך ראש המכשיר. ככה זה אמור להרגיש, זה סימן שהוואקום עובד. לא נעים? <b>מורידים עוצמה.</b></p><p>אחרי העיסוי עלולים להופיע <b>סימנים אדומים זמניים</b> שנעלמים בדרך כלל תוך כמה ימים. בעוצמה נמוכה הם קלים יותר.</p></div><div class="stop"><h3>לא מתאים ל:</h3><ul><li>הריון</li><li>קוצב לב</li><li>עור פצוע או מגורה</li><li>ורידים בולטים</li><li>מדללי דם</li></ul><p>בכל ספק – להתייעץ עם רופא.</p></div></div></div></section>\n\n<!--CUST-->'+WAVE('#EDF7FD')+'''<section class="sec cust"><div class="w"><h2>לקוחות משתפות</h2><p class="draft">דוגמת מבנה, לא יופיע באתר. ייפתח רק עם תמונות והודעות אמיתיות של לקוחות שאישרו בכתב.</p>
<div class="ba"><div><span>לפני</span><i>תמונה של לקוחה</i></div><div><span>אחרי</span><i>אותה לקוחה, אותה תאורה וזווית</i></div></div>
<p class="fine">השם הפרטי, כמה זמן השתמשה, והערה שהתוצאות משתנות מאדם לאדם.</p>
<div class="msgs"><div class="msg"><i>צילום מסך של הודעה אמיתית מוואטסאפ</i></div><div class="msg alt"><i>תגובה אמיתית מאינסטגרם</i></div></div></div></section>'''+WAVE2('#FFFFFF')+'<!--/CUST-->'
a='<section class="m-sec" style="padding: 80px 16px">'
i=t.index(a); j=t.index('<!-- "המכשיר מקרוב"'); assert '</section></div>' in t[i:j]
t=t[:i]+techs+month+know+t[j:]       # also drops the stray </div> that broke the font
k=t.index('</x-dc>'); t=t[:k]+'</div>\n'+t[k:]

# ---- FAQ
rep('<h2 style="margin: 0 0 24px; font-size: 32px; text-align: center">שאלות נפוצות על המכשיר לצלוליט ולעור מתוח</h2>','<h2 style="margin: 0 0 20px; font-size: clamp(27px, 7vw, 40px); line-height: 1.2; text-align: center; text-wrap: balance">שאלות נפוצות על המכשיר לצלוליט ולעור מתוח</h2>')
for x in ['ואינו מבטיח תוצאה מסוימת','לא מבטיח להעלים צלוליט','כן, אין סיבה להיבהל.','9 עוצמות יניקה ו-9 עוצמות חום','ביטול תוך 14 יום']:
    i=t.index(x,t.index('<section id="faq"')); t=t[:i]+'<b>'+x+'</b>'+t[i+len(x):]
rep('ו-שנת אחריות על תקלות','ו<b>שנת אחריות</b> על תקלות')
# ---- order
why=f'''<section class="sec us"><div class="w"><h2>לא רק מכשיר, גם ליווי</h2><ul>
<li>{TRUCK}<div><h3>נשלח מהארץ</h3><p>7–14 ימי עסקים, עם מספר מעקב ב-SMS</p></div></li>
<li>{svg('<path d="M4 20l1.3-4A8 8 0 1 1 8.3 19z"></path><path d="M9 11h6M9 14h4"></path>')}<div><h3>שירות בוואטסאפ</h3><p>תשובה בעברית, א'–ה' 9:00–18:00</p></div></li>
<li>{svg('<path d="M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3z"></path><path d="M9 9h6M9 13h6"></path>')}<div><h3>מדריך בעברית</h3><p>איך מתחילים, באיזו עוצמה ובאיזה כיוון</p></div></li>
<li>{SHIELD}<div><h3>שנת אחריות</h3><p>על כל תקלה, ו-14 יום לביטול</p></div></li>
</ul></div></section>'''
order=f'''{WAVE('#CDE8F7')}<section id="order" class="sec order">{RINGS}<div class="w">
<div class="pic"><img src="/media/step-kit.jpg" alt="SkinLean Pro עם בקבוקון שמן ומברשת עיסוי"></div>
<div class="order-t"><h2>הערכה המלאה של <span class="brand">SkinLean</span></h2><p>לצלוליט ולעור חלק. מה מקבלים בערכה:</p>
{checks(['מכשיר <b>SkinLean Pro</b> אלחוטי','שמן טהור, רכיב אחד, בלי בישום','מברשת עיסוי','כבל USB-C ומדריך בעברית','שנת אחריות'])}
{PRICE}{CTA}
{TRUST}<small>נשלח מהארץ, 7–14 ימי עסקים. משלוח חינם עד הבית או לנקודת איסוף. השמן מגיע בבקבוקון ללא מיתוג; התמונה להמחשה.</small></div></div></section>

'''
cut('<section id="order"','<section id="legal"',order)
rep('<div style="max-width: 820px; margin: 0 auto; display: flex; flex-direction: column; gap: 28px">\n<details id="cancel"','<div class="legal" style="max-width: 820px; margin: 0 auto; display: flex; flex-direction: column">\n<details id="cancel"')
rep('font-size: 26px; font-weight: 300; line-height: 1">+</span></summary>','font-size: 26px; font-weight: 300; line-height: 1; color: #4FA9DE">+</span></summary>',0)
i=t.index('<svg class="wave " sc-camel-view-box="0 0 390 40" preserveAspectRatio="none" aria-hidden="true"><path d="M0 22C70 2 130 4 200 20S330 40 390 14V41H0Z" fill="#CDE8F7"'); j=t.index('<section id="legal"'); o=t[i:j]; t=t[:i]+t[j:]; i=t.index('<section id="faq"'); t=t[:i]+o+why+t[i:]
# ---- contact card
WA='<svg width="26" height="26" sc-camel-view-box="0 0 24 24" fill="#FFFFFF" aria-hidden="true"><path d="'+re.search(r'fill="#25D366" aria-hidden="true"><path d="([^"]+)"',t)[1]+'"></path></svg>'
IG='<svg width="25" height="25" sc-camel-view-box="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="1.6" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"></rect><circle cx="12" cy="12" r="4"></circle><circle cx="17.3" cy="6.7" r="1" fill="#FFFFFF" stroke="none"></circle></svg>'
CH='<svg class="go" width="20" height="20" sc-camel-view-box="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"></path></svg>'
i=t.index('<div style="margin-top: 28px; align-self: center;',t.index('<section id="faq"')); j=t.index('</section>',i)
t=t[:i]+f"""<div class="ask">{RINGS}<h3>עוד שאלה?</h3><p>עונים לך בימים א'–ה', 9:00–18:00</p>
<a href="{{{{waHref}}}}" target="_blank" rel="noopener"><span class="bub wa">{WA}</span><span><b>כתבו לנו בוואטסאפ</b><small dir="ltr">054-8194446</small></span>{CH}</a>
<a href="{{{{igHref}}}}" target="_blank" rel="noopener"><span class="bub ig">{IG}</span><span><b>כתבו לנו באינסטגרם</b><small dir="ltr">@skinlean.il</small></span>{CH}</a>
</div></div>
"""+t[j:]
# sticky bar button + cart buttons
t=re.sub(r'(<button type="button" sc-camel-on-click="\{\{(?:addToCart|goCheckout|checkout)\}\}" style=")([^"]*)"',lambda m:m.group(1)+m.group(2)+'; border-radius: 14px"',t)
rep('font-size: 16px; letter-spacing: 2px; border-radius: 14px">הוספה לסל','font-size: 18px; border-radius: 14px">הוספה לסל')
rep('margin: 12px 16px 16px; background: {{accent}};','margin: 12px 16px 16px; border-radius: 14px; background: {{accent}};')

# ---- colours: cold green/grey -> brand brown / terracotta / blush
C={'#1F2A27':'#1C2B5A','#2F3A37':'#34426E','#4A5451':'#3F4C75','#5C6461':'#56628A','#2F4A45':'#1C2B5A','#E8EEEC':'#EDF7FD','#D8E4DF':'#CDE8F7','#F2F1EF':'#FFFFFF','#DCD9D5':'#D3E7F3','#E5E2DE':'#E1EFF8','#F7F3EE':'#EDF7FD','#3C3F3E':'#1C2B5A','#C9D3CF':'#BFDDEE','#C9C6C1':'#A9C6DA','#B08D57':'#4FA9DE','#B4533F':'#D31F1F','#A9502C':'#D31F1F','rgba(31,42,39':'rgba(28,43,90','rgba(20,28,26':'rgba(28,43,90','rgba(15,20,19':'rgba(15,22,48'}
for a,b in C.items(): t=t.replace(a,b)
t=t.replace('{&quot;editor&quot;:&quot;color&quot;,&quot;default&quot;:&quot;#1C2B5A&quot;','{&quot;editor&quot;:&quot;color&quot;,&quot;default&quot;:&quot;#1C2B5A&quot;')
rep("this.props.accent ?? '#141414'","'#1C2B5A'")
s=s.replace('<meta name="theme-color" content="#F6F3EE">','<meta name="theme-color" content="#FFFFFF">').replace('body { background: #faf9f5;','body { background: #FFFFFF;')
t=t.replace('<meta name="theme-color" content="#F6F3EE">','<meta name="theme-color" content="#FFFFFF">')

# charset must be in the first 1024 bytes
s=s.replace('  <meta charset="utf-8">\n','',1).replace('<head>\n','<head>\n  <meta charset="utf-8">\n',1)
# ---- logo in blue
t=t.replace('color: #3B2A22"><span>skin</span><span style="color: #B5694A">','color: #1C2B5A"><span>skin</span><span style="color: #2F86BD">')
# ---- facts, as on the live shop
def sub(a,b,where='t'):
    global t,s
    if where=='t': assert a in t,a; t=t.replace(a,b)
    else: assert a in s,a; s=s.replace(a,b)
sub('משלוח לנקודת איסוף במתנה!','משלוח חינם עד הבית!')
i=t.index('3–5 ימי עסקים',t.index('<section id="faq"')); j=t.index('</div>',i)
t=t[:i]+'<b>7–14 ימי עסקים</b> עם זיג זג, משלוח חינם עד הבית או לנקודת איסוף. מספר מעקב נשלח ב-SMS.'+t[j:]
sub('<strong>שליח עד הבית – 20 ₪.</strong>','<strong>שליח עד הבית – חינם.</strong>')
sub('</strong> 3–5 ימי עסקים מאישור ההזמנה','</strong> 7–14 ימי עסקים מאישור ההזמנה')
sub('דמי המשלוח מוצגים בסל לפני התשלום.','המשלוח חינם.')
sub('האתר לא משתמש כרגע בעוגיות פרסום או בפיקסלים. אם זה ישתנה, נעדכן כאן.','האתר משתמש בפיקסל של Meta כדי למדוד מודעות ולהתאים אותן. הפיקסל עשוי לשמור עוגיות ולהעביר ל-Meta מידע על הצפייה באתר ועל שליחת הזמנה. אפשר לחסום עוגיות בהגדרות הדפדפן.')
sub('<span>שליח עד הבית</span><span style="color: #1F2A27">20 ₪</span>','<span>שליח עד הבית</span><span style="color: #2E7D4F">חינם</span>') if '<span>שליח עד הבית</span><span style="color: #1F2A27">20 ₪</span>' in t else sub('<span>שליח עד הבית</span><span style="color: #1C2B5A">20 ₪</span>','<span>שליח עד הבית</span><span style="color: #2E7D4F">חינם</span>')
sub('const HOME_FEE = 20','const HOME_FEE = 0')
t=re.sub(r"const GROW_URL_HOME = '[^']*'","const GROW_URL_HOME = GROW_URL_PICKUP",t)
sub('אחד לנקודת איסוף ואחד לעד הבית (כולל 20 ₪ משלוח)','המשלוח חינם, לכן אותו דף תשלום (289.90) לבית ולנקודת איסוף')
for w in 'ts':
    sub('משלוח לנקודת איסוף חינם','משלוח חינם',w)
k=s.index('3–5 ימי עסקים'); s=s[:k]+'7–14 ימי עסקים עם זיג זג, משלוח חינם עד הבית או לנקודת איסוף. מספר מעקב נשלח ב-SMS.'+s[s.index('"',k):]
k=t.find('3–5 ימי עסקים')
if k>=0: t=t[:k]+'7–14 ימי עסקים עם זיג זג, משלוח חינם עד הבית או לנקודת איסוף. מספר מעקב נשלח ב-SMS.'+t[t.index('"',k):]
assert '20 ₪' not in t.replace('120 ₪',''),t[t.index('20 ₪')-80:t.index('20 ₪')+40]
_r=[t[m.start()-50:m.start()+40] for m in re.finditer('3–5',t)]+[s[m.start()-50:m.start()+40] for m in re.finditer('3–5',s[:20000])]
assert not _r,_r
# ---- css
rep('.m-sec{padding:84px 24px !important}','.m-sec{padding:52px 20px !important}')
rep('.m-sec:not(#faq) > div{gap:48px !important}','.m-sec:not(#faq):not(#legal) > div{gap:22px !important}')
rep('html{scroll-padding-top:110px}','html{scroll-padding-top:100px}')
from store import store,CSS
css=re.sub(r'border-radius:(2[0-9]|3[0-9])px','border-radius:14px',open('blue4.css').read()+CSS)
i=t.index('</helmet>'); i=t.rindex('</style>',0,i); t=t[:i]+css+t[i:]
# גווני תכלת קרירים ועמוקים יותר (במקום התכלת הבהיר)
LUX={'#EDF7FD':'#EAF2F7','#F3FAFE':'#F1F6F9','#E3F1FA':'#DFEAF1','#CDE8F7':'#C9DCE8','#D3E7F3':'#D3E0E9','#C3E1F2':'#C4D7E3','#B9DDF1':'#B9D0DE','#9CD0EE':'#9FC1D6','#A9DAF5':'#BCD8E8','#A9D3EC':'#A9C6D8','#4FA9DE':'#6A9FC0','#2F86BD':'#3F7799','#2878AC':'#356C8E','#1F78AE':'#356C8E','#1C2B5A':'#1F2733','#34426E':'#474F5C','#56628A':'#626A76','#2A3D78':'#323C4B','#3F4C75':'#474F5C','#2B4B86':'#323C4B'}
def lux(x):
    for a,c in LUX.items(): x=x.replace(a,c).replace(a.lower(),c)
    return x
def out(path,tpl,shell):
    tpl=lux(tpl); shell=lux(shell)
    js=json.dumps(tpl,ensure_ascii=False).replace('</','<\\u002F')
    mm=re.search(r'(<script type="__bundler/template"[^>]*>)(.*?)(</script>)',shell,re.S)
    open(path,'w').write(shell[:mm.start(2)]+js+shell[mm.end(2):])

# ================= split: home page + product page =================
reg0=t.index('<section id="product"'); reg1=t.index('<section id="legal"')
R=t[reg0:reg1]; head,tail=t[:reg0],t[reg1:]
def sec(k):
    m=re.search(r'<section [^>]*'+re.escape(k)+r'[^>]*>.*?</section>',R,re.S); assert m,k; return m[0]
S={k:sec(k) for k in ['id="product"','class="nums"','sec why','sec vs','sec cmp','sec tech','id="videos"','sec month','id="know"','sec us','class="sec order"','id="faq"']}
def ch(k,*prs):
    for a,b in prs: assert a in S[k],(k,a); S[k]=S[k].replace(a,b,1)
P='/product'
L=lambda txt,cls='cta',h=P:f'<a class="{cls}" href="{h}">{txt}</a>'
PALE,SKY='#EDF7FD','#CDE8F7'
A='https://cdn.shopify.com/s/files/1/0887/9351/4341/t/1/assets/skinlean-'
IM=lambda n,w=900:f'{A}{n}_{w}x.jpg'
FILM=A+'film.mp4'
WA_I=svg('<path d="M4 20l1.3-4A8 8 0 1 1 8.3 19z"></path><path d="M9 11h6M9 14h4"></path>')
HOME_I=svg('<path d="M4 11l8-7 8 7"></path><path d="M6 10v10h12V10M10 20v-6h4v6"></path>')
def filmbg(inner,cls=''): return f'<section class="sec filmbg {cls}"><video src="{FILM}" poster="{A}film.jpg" autoplay="" muted="" loop="" playsinline="" preload="metadata" aria-hidden="true" tabindex="-1"></video><div class="w">{inner}</div></section>'
# photos from the live shop in place of the supplier ones
def swap(k,*prs): ch(k,*prs)
swap('sec tech',('/media/97e89319a18beb6d974419ef53536566.jpg',IM('l-vacuum')),('/media/46ea734c28c584c383c60abcadcddf36.jpg',IM('l-tv')),('/media/d3f175eabeeaafb82d8a36bd24e5fd8b.jpg',IM('redlight')))
swap('id="know"',('/media/step-oil.jpg',IM('oil-1',500)),('/media/step-glide.jpg',IM('l-vacuum',600)),('/media/step-release.jpg',IM('g-vacuum',600)))
swap('class="sec order"',('/media/step-kit.jpg',IM('b-kit')),('שמן טהור, רכיב אחד, בלי בישום','שמן טהור בבקבוקון 30 מ״ל עם טפטפת'),(' השמן מגיע בבקבוקון ללא מיתוג; התמונה להמחשה.',''))
# --- home
h=S['id="product"']; i=h.index('<div class="hero-t">')
STRIP=f"""<section class="strip"><ul><li>{TRUCK}<span><b>נשלח מהארץ</b>7–14 ימי עסקים</span></li><li>{HOME_I}<span><b>משלוח חינם</b>עד הבית</span></li><li>{WA_I}<span><b>שירות בוואטסאפ</b>בעברית, א׳–ה׳</span></li><li>{SHIELD}<span><b>ביטול תוך 14 יום</b>ושנת אחריות על מכשירים</span></li></ul></section>"""
home_hero=h[:i]+f"""<div class="hero-t">
<h1><span class="hook">נמאס מהצלוליט?</span>בלי זריקות.<br>בלי כימיקלים.</h1>
<p class="sub"><b>עור שמרגיש חלק ומתוח יותר. 10 דקות בערב, על הספה.</b></p>
<p class="sub">יניקת ואקום, חום ואור אדום במכשיר אלחוטי אחד, לירכיים, ישבן ובטן. עם מדריך בעברית, שירות בוואטסאפ ומשלוח מהארץ.</p>
{L('להזמנת SkinLean Pro')}{L('איך זה עובד','cta2',P+'#how')}
</div></div></section>"""+STRIP
wt=S['sec why']; wt=wt[wt.index('<h2>'):wt.rindex('</div></div>')]
why=filmbg(wt,'fw')
card=f"""<section class="sec card"><div class="w"><a class="cimg blue" href="{P}"><img src="{IM('g-kit')}" alt="SkinLean Pro עם בקבוקון שמן ומברשת עיסוי"></a><div class="ct"><p class="small">שגרת הטיפוח שחסרה לך</p><h2><span class="brand">SkinLean Pro</span></h2><h3>הערכה המלאה לטיפוח אזורי צלוליט</h3><p>יניקת ואקום, חום ואור אדום במכשיר אלחוטי אחד. 10 דקות, 3–4 פעמים בשבוע, לעור חלק ומתוח יותר.</p>
{checks(['9 רמות ואקום ו-9 רמות חום — מתחילים עדין ומתקדמים','בערכה: מכשיר, שמן טהור ומברשת עיסוי','שנת אחריות, מדריך בעברית ותמיכה בוואטסאפ'])}{PRICE}{L('לפרטים ולהזמנה')}</div>
<a class="oilc" href="/oil"><span class="blue"><img src="{IM('oil-1',500)}" alt=""></span><span><b>שמן העיסוי הטהור של <span class="brand">SkinLean</span></b>כמה טיפות לפני העיסוי — כדי שהמכשיר יחליק בקלות. במארזים של 1, 2 או 3 בקבוקונים.<em>מ-59.90 ₪, לפרטים</em></span></a></div></section>"""
about=f"""<section class="sec about"><div class="w"><img src="{IM('about',1200)}" alt="SkinLean Pro עם אור אדום על הרגל" loading="lazy"><div><p class="small">עלינו</p><h2>טיפוח שבחרנו בקפידה, ושירות שעומד מאחוריו.</h2><p><span class="brand">SkinLean</span> מביא טיפוח גוף שאפשר לעשות בבית, בלי תורים, בלי מחירי קליניקה ובלי הבטחות ריקות. עונים לכל שאלה בוואטסאפ.</p><p>עם אחריות לשנה וזמינות בוואטסאפ, שירות אמיתי ומשלוח מהארץ.</p></div></div></section>"""
ch('id="videos"',('בפעולה</h2>','בפעולה</h2><p style="margin: 0; font-size: 18px; color: #34426E">ככה זה נראה בבית</p>'))
f=S['id="faq"']; ask=f[f.index('<div class="ask">'):f.rindex('</div>',0,f.rindex('</section>'))]
spot=home_hero.replace(STRIP,'').replace('<h1>','<h2>').replace('</h1>','</h2>'); assert STRIP not in spot
oilc=re.search(r'<a class="oilc".*?</a>',card,re.S)[0]
home=store(IM,L,STRIP,SHIELD,TRUCK,WA_I)+f'<section class="sec contact"><div class="w">{ask}</div></section></div>'
# --- gallery: the shop's info images, redrawn in blue
def ic(d): return f'<i>{svg(d)}</i>'
ICO={'vac':'<path d="M4 19c4 0 5-2 5-5a3 3 0 0 1 6 0c0 3 1 5 5 5"></path><path d="M12 9V3M9.500 5.500L12 3l2.500 2.500"></path>','heat':'<path d="M8 20c-3-4 3-6 0-10s0-5 1-6M12 20c-3-4 3-6 0-10s0-5 1-6M16 20c-3-4 3-6 0-10s0-5 1-6"></path>','light':'<circle cx="12" cy="12" r="4"></circle><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.600 5.600L7 7M17 17l1.400 1.400M18.400 5.600L17 7M7 17l-1.400 1.400"></path>','wl':'<path d="M4 10a12 12 0 0 1 16 0M7 13.500a7.500 7.500 0 0 1 10 0M10 17a3 3 0 0 1 4 0"></path>','ctl':'<path d="M4 7h10M18 7h2M4 12h3M11 12h9M4 17h11M19 17h1"></path><circle cx="16" cy="7" r="2"></circle><circle cx="9" cy="12" r="2"></circle><circle cx="17" cy="17" r="2"></circle>','moon':'<path d="M19 14.500A8 8 0 1 1 10 4.500a6.500 6.500 0 0 0 9 10z"></path>','book':'<path d="M12 6c-2-1.500-5-2-8-2v14c3 0 6 .5 8 2 2-1.500 5-2 8-2V4c-3 0-6 .5-8 2zM12 6v14"></path>'}
DEV='<img class="dv" src="/media/device-cut.png" alt="">'
sl=lambda t,b,sub='',c='':f'<div class="sl {c}"><h3>{t}</h3>{f"<p>{sub}</p>" if sub else ""}{b}</div>'
GI=[('m-kit','הערכה: מכשיר SkinLean Pro, שמן ומברשת עיסוי'),('m-features','כל מה שצריך לרגע שלך: עיסוי ואקום, חימום מתכוונן, אור אדום ושימוש אלחוטי'),('m-specs','9 עוצמות ואקום, 9 דרגות חימום, תצוגה דיגיטלית וטעינת USB-C'),('m-warmth','חימום בקצב שלך: 9 דרגות חימום ושליטה נוחה בעוצמה'),('m-vacuum','איך עובד עיסוי ואקום'),('m-areas','אזורי העיסוי: ירכיים, ישבן, זרועות ובטן'),('m-brush','מברשת העיסוי'),('m-guide','מדריך בעברית: טעינה, הכנת השמן, בחירת עוצמה, עיסוי בתנועה וניקוי'),('m-routine','השגרה בקצרה: מכינים את השמן, מתחילים בעוצמה נמוכה ומעסים בתנועה עדינה'),('m-care','מתחילים בעדינות: עוצמה נמוכה בהתחלה, תנועה רציפה ושימוש לפי המדריך'),('m-compare','SkinLean Pro מול עיסוי ידני: ואקום מתכוונן, חימום מובנה ואור אדום')]
OI=[('oil-1','בקבוקון שמן העיסוי של SkinLean'),('oil-texture','טיפת שמן על העור'),('oil-use','מריחת שמן על הירך לפני העיסוי'),('oil-2','שני בקבוקוני שמן'),('oil-3','שלושה בקבוקוני שמן')]
def gallery(L): return '<div class="gw"><div class="gal" tabindex="0" aria-label="תמונות המוצר, אפשר להחליק הצידה">'+''.join(f'<img id="g{i}" src="{IM(a,1200)}" alt="{b}"'+(' loading="lazy"' if i>1 else '')+'>' for i,(a,b) in enumerate(L))+'</div><div class="th"><sc-for list="{{thumbs}}" as="g" hint-placeholder-count="5"><button type="button" sc-camel-on-click="{{g.go}}" aria-label="{{g.l}}" aria-pressed="{{g.on}}"><img src="{{g.src}}" alt=""></button></sc-for></div></div>'
OPT="""<h3 class="ot">{ttl}</h3><div class="opts" role="group" aria-label="{ttl}"><sc-for list="{{{{kits}}}}" as="k" hint-placeholder-count="3"><button type="button" class="opt" sc-camel-on-click="{{{{k.pick}}}}" aria-pressed="{{{{k.on}}}}"><span class="blue"><img src="{{{{k.img}}}}" alt=""></span><span class="on"><b>{{{{k.name}}}}</b><small>{{{{k.desc}}}}</small><sc-if value="{{{{k.badge}}}}" hint-placeholder-val="{{{{ false }}}}"><em>{{{{k.badge}}}}</em></sc-if></span><span class="op"><b class="num">{{{{k.priceL}}}}</b><s class="num">{{{{k.wasL}}}}</s></span></button></sc-for></div>"""
CTAP='<button type="button" class="cta" sc-camel-on-click="{{addToCart}}">הוספה לסל · {{priceLabel}}</button>'
MINI='<ul class="mini"><li><b>נשלח מהארץ</b>7–14 ימי עסקים</li><li><b>משלוח חינם</b>עד הבית</li><li><a href="#cancel"><b>ביטול</b>תוך 14 יום</a></li><li><b>שנת אחריות</b>ומדריך בעברית</li></ul>'
buy=f"""<section id="order" class="sec buy"><div class="w">{gallery(GI)}
<div class="bt"><h1><span class="brand">SkinLean Pro</span></h1><p class="lead2">מכשיר ואקום לאזורי צלוליט</p><p class="kl">הערכה שלך לרגע של טיפוח: מכשיר, שמן ומברשת עיסוי.</p><p>לירכיים, ישבן ובטן — לעור שמרגיש חלק ומתוח ונראה זוהר יותר. עיסוי של 10 דקות, בבית.</p><p class="pill">{SHIELD}שנת אחריות · 14 יום לביטול · משלוח מהארץ</p>
{checks(['<b>ואקום, חום ואור אדום</b> — 3 טכנולוגיות במכשיר אחד','<b>10 דקות, 3–4 פעמים בשבוע</b> — על הספה, מול הטלוויזיה','<b>אלחוטי</b> — ובערכה המלאה גם שמן טהור ומברשת עיסוי'])}
{OPT.format(ttl='בחרי את הערכה שלך')}
<p class="small">הכל מוכן לשימוש מהיום הראשון: כבל טעינה, מדריך בעברית ושמן טהור.</p>
{CTAP}<p class="pay">אפשר לשלם <b>עד 3 תשלומים</b></p>{MINI}</div></div></section>"""
ease=f"""<section class="sec ease"><div class="w"><p class="small">למה <span class="brand">SkinLean</span></p><h2>הטיפוח הכי קל שתעשי השבוע</h2><p class="lead">מדליקים, מחליקים מלמטה למעלה, וממשיכים בסדרה. עשר דקות, וזהו.</p><ul>
<li><img src="{IM('l-confidence')}" alt="אישה בשמלת קיץ בבית" loading="lazy"><h3>בלי למשוך את השמלה למטה</h3><p>כשהעור מרגיש חלק יותר, פשוט לובשים ויוצאים.</p></li><li><img src="{IM('l-vacuum')}" alt="המכשיר על הירך בזמן עיסוי ואקום" loading="lazy"><h3>מרגישים שזה עובד</h3><p>היניקה שואבת ומשחררת את העור בקצב, והחום הופך את העיסוי לנעים.</p></li><li><img src="{IM('l-tv')}" alt="שימוש במכשיר בישיבה על הספה" loading="lazy"><h3>הזמן שלך, בתנאים שלך</h3><p>בערב על הספה או בבוקר לפני המקלחת. 10 דקות, 3–4 פעמים בשבוע.</p></li></ul></div></section>"""
ch('sec tech',('<section class="sec tech"','<section class="sec tech"'),('<h2>כוסות רוח, חום ואור אדום. במכשיר אחד.</h2><p class="lead">3 טכנולוגיות לעור מתוח</p>',''),
 ('9 עוצמות</p><p>','9 עוצמות</p><p><b>העיסוי שעושה את ההבדל.</b> היניקה מרימה את העור ומעסה אותו בתנועה, למראה חלק ואחיד יותר. '),
 ('</span></p><p>מחמם','</span></p><p><b>חם, רך, נעים.</b> החום עוזר להרגיש בנוח עם הוואקום, במיוחד בהתחלה. מחמם'),
 ('טבעת לדים</p><p>','טבעת לדים</p><p>טבעת לדים באור אדום שנדלקת בזמן העיסוי. '),('נדלקת <b>יחד עם העיסוי</b>, סביב ראש המכשיר.','עובדת <b>יחד עם העיסוי</b>, סביב ראש המכשיר.'))
how=filmbg('<h2>כוסות רוח, חום ואור אדום. במכשיר אחד.</h2><p>3 טכנולוגיות לעור מתוח. ואקום, חום ואור אדום עובדים יחד, ואת הוואקום והחום מכוונים בנפרד.</p><p><b>עם שגרה קבועה — עור שמרגיש חלק ומתוח יותר.</b></p>','fh').replace('<section ','<section id="how" ',1)
ch('sec cmp',('</h2>','</h2><p class="lead">ואקום, חום ואור אדום, מול קרם ועיסוי בידיים.</p>'))
S['sec cmp']=re.sub(r'<div class="dress">.*?</div>','',S['sec cmp'],flags=re.S)
ch('sec month',('</h2>','</h2><p class="big2">ההבדל מגיע עם ההתמדה</p>'),('<b>10 דקות, 3–4 פעמים בשבוע.</b>','<b>שגרה של 10 דקות, 3–4 פעמים בשבוע.</b> ככה זה נראה בדרך כלל.'))
ch('id="know"',('</h2>','</h2><p class="lead">ככה מתחילים נכון: 4 צעדים לעיסוי נעים ובטוח.</p>'),('<b>תמיד מהרמה הנמוכה.</b> עולים רק אם נעים.','<b>המכשיר חזק, וזה תקין.</b> מתחילים ברמה 1 עם חימום, ומעלים בהדרגה רק אם נעים.'),
 ('עם שמן, בתנועה רציפה, בלי להישאר במקום אחד.','תנועה איטית בכיוון אחד, לאורך הירך, עם שמן. לא נשארים במקום אחד.'),('משתחררת מיד.','משתחררת מיד. עוברים לאזור הבא.'),
 ('<h3>המכשיר חזק, אין סיבה להיבהל</h3>','<p class="small">חשוב לדעת</p><h3>הפעם הראשונה מפתיעה</h3><p>היניקה חזקה יותר ממה שמצפים. זה תקין, ובגלל זה מתחילים תמיד ברמה הנמוכה. אין סיבה להיבהל.</p>'))
XI=svg('<circle cx="12" cy="12" r="9"></circle><path d="M9 9l6 6M15 9l-6 6"></path>')
S['id="know"']=re.sub(r'<div class="stop">.*?</div>','<div class="stop"><h3>לא מתאים ל:</h3><ul>'+''.join(f'<li>{XI}{x}</li>' for x in ['הריון או הנקה','קוצב לב או מכשיר רפואי מושתל','קרישי דם, דליות או מדללי דם','עור פצוע, דלקת או מחלת עור פעילה','ניתוח או טיפול אסתטי באזור בחצי השנה האחרונה','סרטן או טיפול אונקולוגי','סוכרת עם ירידה בתחושה','רגישות לחום או לאור','מתחת לגיל 18'])+'</ul><p>לא להשתמש על הפנים, הצוואר, החזה, איברי המין או ורידים בולטים. בכל ספק – להתייעץ עם רופא. <a href="#warranty" style="color:inherit">כל הוראות הבטיחות</a></p></div>',S['id="know"'],flags=re.S)
ch('sec us',('</li>\n</ul>',f'</li>\n<li>{svg("<path d=\"M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.500C5 14.800 12 21 12 21z\"></path><circle cx=\"12\" cy=\"9.500\" r=\"2.500\"></circle>")}<div><h3>עסק ישראלי</h3><p>עם כתובת וטלפון — חולון</p></div></li>\n</ul>'))
ch('class="sec order"',(' id="order"',''),('</h2><p>לצלוליט ולעור חלק. מה מקבלים בערכה:</p>','</h2><p class="big2">מוכנה להתחיל את החודש הראשון?</p><p>לצלוליט ולעור חלק. מה מקבלים בערכה:</p>'),('הוספה לסל','להזמנה עם משלוח במתנה'))
S['id="faq"']=S['id="faq"'].replace('בקבוקון שמן טהור (רכיב אחד, בלי בישום)','בקבוקון שמן עיסוי')
assert 'בלי בישום' not in S['id="faq"']
S['id="faq"']=S['id="faq"'].replace('ומדריך שימוש בעברית.','ומדריך שימוש בעברית. אפשר להוסיף לערכה בקבוקון שמן נוסף אחד או שניים.')
guar="""<section class="sec guar"><div class="w"><h2>14 יום לביטול ושנת אחריות</h2><p>14 יום לביטול לפי חוק הגנת הצרכן, ושנת אחריות מלאה על כל תקלה. שאלות? וואטסאפ בעברית, א׳–ה׳ 9:00–18:00.</p></div></section>"""
spot=spot.replace(L('להזמנת SkinLean Pro'),L('להזמנת SkinLean Pro','cta','#order')).replace(P+'#how','#how')
prod=buy+spot+S['class="nums"']+ease+how+S['sec tech']+WAVE(PALE)+S['id="know"']+WAVE2('#FFFFFF')+S['sec vs']+S['sec cmp']+WAVE(PALE)+S['id="videos"']+why+S['sec month']+S['sec us']+guar+WAVE(SKY)+S['class="sec order"']+card.replace(oilc,'').replace(L('לפרטים ולהזמנה'),CTAP).replace('class="sec card"','class="sec card star"')+f'<section class="sec oilsec"><div class="w">{oilc}</div></section>'+S['id="faq"']
prod=prod.replace('class="sec know"','class="sec know tint"')
REV=['אחרי שנים של התמודדות עם צלוליט, סוף סוף מצאתי שגרת טיפוח שמתאימה לי. מאז שהתחלתי להשתמש במכשיר, העור שלי נראה אחיד יותר, חלק יותר ומטופח יותר.','תמיד הפריע לי שהעור ברגליים נראה פחות מוצק. אחרי כמה שבועות של שימוש במכשיר, אני מרגישה שהעור נראה חלק יותר ומוצק יותר. הטיפול כבר הפך לחלק משגרת הטיפוח שלי.','הצלוליט בירכיים תמיד גרם לי להרגיש פחות בנוח. מאז שהכנסתי את המכשיר לשגרת הטיפוח שלי, אני מרגישה שהעור נראה חלק יותר ושאני מרגישה יותר בנוח עם עצמי.','אחרי 3 שימושים אני כבר רואה הבדל. אפילו בעלי אמר, בלי שביקשתי, שהוא רואה הבדל במיצוק העור. רמה 1 בינתיים מספיקה לי. ממליצה.','התחלתי להשתמש אתמול, והיום הרגליים כבר הרגישו קלות יותר. התחלתי בעוצמה העדינה עד שארגיש בטוחה יותר. אני ממש מרוצה, וממליצה לכולן!','המכשיר עובד טוב, גם בעוצמה 1 הוא מותח את העור יפה. בהחלט ממליצה!','מכשיר מעולה, ממש כמו כוסות רוח אמיתיות. מוצר איכותי מאוד.']
HL=['סוף סוף מצאתי שגרת טיפוח שמתאימה לי','העור נראה חלק יותר ומוצק יותר','אני מרגישה יותר בנוח עם עצמי','אחרי 3 שימושים אני כבר רואה הבדל','הרגליים כבר הרגישו קלות יותר','הוא מותח את העור יפה','ממש כמו כוסות רוח אמיתיות']
for x,y in zip(REV,HL): assert y in x,y
AW=lambda d:svg(f'<path d="{d}"></path>')
rev=WAVE('#1C2B5A')+f"""<section id="reviews" class="sec rev">{RINGS}<div class="w rh"><h2>מה אומרות רוכשות המוצר</h2><div class="ra"><button type="button" sc-camel-on-click="{{{{revPrev}}}}" aria-label="התגובה הקודמת">{AW('M9 5l7 7-7 7')}</button><button type="button" sc-camel-on-click="{{{{revNext}}}}" aria-label="התגובה הבאה">{AW('M15 5l-7 7 7 7')}</button></div></div><ul class="revs" tabindex="0" aria-label="תגובות של רוכשות, אפשר להחליק הצידה">"""+''.join(f'<li><h3>״{y}״</h3><p>{x}</p><div class="by"><span><svg width="18" height="14" sc-camel-view-box="0 0 34 26" fill="currentColor" aria-hidden="true"><path d="M0 26V14C0 6 5 1 13 0v5c-4 1-6 3-6 7h6v14zM19 26V14c0-8 5-13 13-14v5c-4 1-6 3-6 7h6v14z"></path></svg></span>רוכשת המוצר</div></li>' for x,y in zip(REV,HL))+'</ul><div class="w"><p class="rn">התוצאות אישיות ומשתנות מאדם לאדם, ותלויות בשגרה קבועה.</p></div></section>'
prod=prod.replace(guar,rev+guar); assert 'sec rev' in prod
# --- oil page
def qa(a,b): return f'<details style="border-top: 1px solid #D3E7F3;"><summary style="display: flex; justify-content: space-between; align-items: center; gap: 12px; min-height: 60px; font-weight: 700; font-size: 17px">{a}<span class="faq-plus" aria-hidden="true" style="font-size: 26px; font-weight: 300; line-height: 1; color: #4FA9DE">+</span></summary><div style="padding: 0 0 20px; font-size: 16px; line-height: 1.7; color: #3F4C75">{b}</div></details>'
ost=lambda n,img,a,b:f'<li><div class="vis"><img src="{IM(img,600)}" alt="" loading="lazy"><span class="n num">{n}</span></div><div><h3>{a}</h3><p>{b}</p></div></li>'
OGAL=''.join(f'<div class="sl ph1 {c}"><img class="fill" src="{IM(a,1000)}" alt="{b}"></div>' for a,b,c in [('oil-1','בקבוקון שמן העיסוי של SkinLean','bl'),('oil-texture','טיפת שמן על העור',''),('oil-use','מריחת שמן על הירך לפני העיסוי',''),('oil-2','שני בקבוקוני שמן','bl'),('oil-3','שלושה בקבוקוני שמן','bl')])
oil=f"""<section id="order" class="sec buy"><div class="w">{gallery(OI)}<div class="bt"><h1>שמן עיסוי טהור</h1><p class="lead2">להחלקה נוחה עם <span class="brand">SkinLean Pro</span></p><p>כמה טיפות לפני העיסוי, והמכשיר זז על העור בתנועה רציפה.</p>
{checks(['<b>המכשיר מחליק ולא נתקע</b> — הוואקום משתחרר בקלות','<b>שכבה דקה מספיקה</b> — להחלקה רציפה של המכשיר','<b>גם לעיסוי בידיים</b> — לא רק עם המכשיר'])}
{OPT.format(ttl='בחירת מארז')}{CTAP}<ul class="mini"><li><b>נשלח מהארץ</b>7–14 ימי עסקים</li><li><b>משלוח חינם</b>עד הבית</li><li><b>שירות</b>בוואטסאפ</li></ul></div></div></section>
{WAVE(PALE)}<section class="sec ease"><div class="w"><p class="small">למה שמן</p><h2>המכשיר מחליק. העיסוי נעים יותר.</h2><p class="lead">עיסוי ואקום על עור יבש נתקע ומושך. שכבה דקה של שמן עושה את כל ההבדל.</p><ul><li><h3>החלקה רציפה</h3><p>המכשיר זז בתנועה אחת, בלי להיתקע על העור.</p></li><li><h3>שחרור קל של הוואקום</h3><p>כשמושכים קלות הצידה — היניקה משתחררת בנוחות.</p></li><li><h3>בקבוקון 30 מ״ל עם טפטפת</h3><p>למינון של כמה טיפות בכל פעם. כמו כל מוצר לעור — בודקים קודם על אזור קטן.</p></li></ul></div></section>{WAVE2('#FFFFFF')}
<section id="know" class="sec know"><div class="w"><h2>מהטיפה הראשונה ועד העיסוי</h2><ol class="flow f3">{ost(1,'oil-texture','כמה טיפות','מטפטפים מעט שמן על כף היד או ישירות על האזור.')}{ost(2,'oil-use','מורחים בשכבה דקה','שכבה דקה מספיקה — העור צריך להיות חלקלק, לא רטוב.')}{ost(3,'l-vacuum','מעסים עם SkinLean Pro','מתחילים ברמה 1, ומחליקים לאט מלמטה למעלה.')}</ol></div></section>
<section class="sec card"><div class="w"><a class="cimg blue" href="{P}"><img src="{IM('g-kit')}" alt="הערכה המלאה של SkinLean Pro" loading="lazy"></a><div class="ct"><h2>עוד אין לך את המכשיר?</h2><p><span class="brand">SkinLean Pro</span> — ואקום, חום ואור אדום במכשיר אלחוטי אחד. השמן כבר בערכה.</p>{L('לערכה המלאה')}</div></div></section>
<section id="faq" class="m-sec" style="padding: 56px 16px"><div style="max-width: 820px; margin: 0 auto"><h2 style="margin: 0 0 20px; font-size: clamp(27px, 7vw, 40px); text-align: center">שאלות נפוצות</h2>
{qa('מה יש בשמן?','שמן אשכולית בבקבוקון של 30 מ״ל עם טפטפת. הרכיבים מופיעים על הבקבוקון. כמו כל מוצר לעור, מומלץ לבדוק קודם על אזור קטן.')}{qa('אפשר להשתמש בלי המכשיר?','כן. השמן מתאים גם לעיסוי בידיים. עם SkinLean Pro הוא עוזר למכשיר להחליק בקלות ולשחרר את הוואקום בנוחות.')}{qa('כמה שמן צריך בכל שימוש?','שכבה דקה מספיקה — העור צריך להיות חלקלק, לא רטוב. מתחילים בכמה טיפות ומוסיפים רק אם המכשיר נתקע.')}{qa('כמה זמן המשלוח?','7–14 ימי עסקים עם זיג זג, משלוח חינם עד הבית. מספר מעקב נשלח ב-SMS.')}{qa('לא מתאים לי?','ביטול עסקה לפי חוק הגנת הצרכן. לכל שאלה — כתבו לנו בוואטסאפ.')}{ask}</div></section>"""
# --- header links
def nav(x,page):
    x=x.replace('<a href="#product" aria-label="SkinLean"','<a href="/" aria-label="SkinLean"')
    x=re.sub(r'<a href="#know"([^>]*)>חשוב לדעת</a>',r'<a href="/#shop"\1>כל המוצרים</a><a href="/oil"\1>שמן עיסוי</a>',x)
    if page=='h': x=re.sub(r'<a href="#(?:product|order)"([^>]*)>(?:המכשיר|להזמנה)</a>','',x); x=re.sub(r'(<a href="#know"[^>]*>איך משתמשים</a>)','',x).replace('>שמן עיסוי</a>','>שמנים</a>'); x=re.sub(r'(<a href="/#shop"([^>]*)>כל המוצרים</a>)',r'\1<a href="/product"\2>מכשירים</a>',x)
    own=page in('p','o'); pre='' if own else P
    x=x.replace('href="#product"','href="#order"' if page=='p' else f'href="{P}"').replace('href="#know"',f'href="{pre}#know"').replace('href="#faq"',f'href="{pre}#faq"').replace('href="#order"','href="#order"' if own else f'href="{P}"')
    return x
# --- app: kits, cart, payment
def tr(a,b,n=1):
    global tail
    assert tail.count(a)==n,(tail.count(a),a[:80]); tail=tail.replace(a,b)
tr('cart: {}, cartOpen: false',"cart: (() => { try { return JSON.parse(sessionStorage.getItem('sl_cart') || '{}') || {}; } catch (e) { return {}; } })(), cartOpen: false")
tr('componentDidUpdate(pp, ps) {',"componentDidUpdate(pp, ps) {\n    try { sessionStorage.setItem('sl_cart', JSON.stringify(this.state.done ? {} : this.state.cart)); } catch (e) {}")
tr('componentDidMount() {',"componentDidMount() {\n    // קישור לחלק בדף (כמו /product#know) – גוללים אליו אחרי שהתמונות נטענו\n    const jump = () => { try { const el = location.hash.length > 1 && document.getElementById(location.hash.slice(1)); if (el) { if (el.tagName === 'DETAILS') el.open = true; el.scrollIntoView({ behavior: 'instant' }); } } catch (e) {} };\n    window.addEventListener('hashchange', jump);\n    document.addEventListener('click', (e) => { const a = e.target.closest && e.target.closest('a'); const h = (a && a.getAttribute('href')) || ''; const d = h[0] === '#' && document.getElementById(h.slice(1)); if (d && d.tagName === 'DETAILS') d.open = true; });\n    setTimeout(jump, 300); setTimeout(jump, 1100);\n    setTimeout(() => { const box = document.querySelector('.gal'); if (!box) return; let t = 0; box.addEventListener('scroll', () => { clearTimeout(t); t = setTimeout(() => { const mid = box.getBoundingClientRect().left + box.clientWidth / 2; let bi = 0, bd = 1e9; [...box.children].forEach((e, i) => { const r = e.getBoundingClientRect(); const d = Math.abs(r.left + r.width / 2 - mid); if (d < bd) { bd = d; bi = i; } }); if (bi !== (this.state.gIdx || 0)) this.setState({ gIdx: bi }); }, 120); }, { passive: true }); }, 600);")
KJS=f"""// מוצרים: שלוש ערכות ושלושה מארזי שמן (מחיר, מחיר לפני, תמונה)
    const IMG = '{A}';
    const KITS = [
      {{ id: 'pro', name: 'הערכה המלאה', desc: 'מכשיר + שמן טהור + מברשת עיסוי', badge: '', price: 289.9, was: 349.9, img: IMG + 'b-kit_500x.jpg', tier: 'Pro' }},
      {{ id: 'pro2', name: 'הערכה + שמן נוסף', desc: 'הערכה המלאה + בקבוקון שמן נוסף', badge: '', price: 329.9, was: 409.8, img: IMG + 'b-kit-oil2_500x.jpg', tier: 'Pro' }},
      {{ id: 'pro3', name: 'הערכה + 2 שמנים נוספים', desc: 'הערכה המלאה + 2 בקבוקוני שמן נוספים', badge: 'הכי משתלם', price: 359.9, was: 469.7, img: IMG + 'b-kit-oil3_500x.jpg', tier: 'Pro' }},
      {{ id: 'oil1', name: 'בקבוקון אחד', desc: 'בקבוקון אחד של שמן טהור', badge: '', price: 59.9, was: 0, img: IMG + 'oil-1_500x.jpg', tier: 'שמן עיסוי טהור' }},
      {{ id: 'oil2', name: '2 בקבוקונים', desc: 'חוסכים 19.90 ₪', badge: '', price: 99.9, was: 119.8, img: IMG + 'oil-2_500x.jpg', tier: 'שמן עיסוי טהור' }},
      {{ id: 'oil3', name: '3 בקבוקונים', desc: 'חוסכים 49.80 ₪', badge: 'הכי משתלם', price: 129.9, was: 179.7, img: IMG + 'oil-3_500x.jpg', tier: 'שמן עיסוי טהור' }}
    ];
    const PAGE = 'pro';
    const GAL = __GALLERY__;
    const kitSel = KITS.find((k) => k.id === this.state.kit) || KITS.find((k) => k.id.indexOf(PAGE) === 0);
    // ערכה + שמן בסל = מחיר הערכה המשולבת (כמו בעמוד המוצר), וכך גם יש דף תשלום לסכום
    const bundle = (c) => {{ const to = (a, o, k) => {{ if (c[a] && c[o]) {{ delete c[a]; delete c[o]; c[k] = 1; }} }}; to('pro', 'oil1', 'pro2'); to('pro', 'oil2', 'pro3'); to('pro2', 'oil1', 'pro3'); return c; }};
    const pricePro = kitSel.price;
    const proWas = kitSel.was || kitSel.price;"""
tr("const pricePro = 289.9;",KJS); tr("const proWas = 349.9;","")
tr(".concat([{ key: 'pro', tier: 'Pro', label: 'לבן-זהב', img: '/media/4fe128bd8622863ae9982f9babf992a3.jpg', price: pricePro }])",".concat(KITS.map((k) => ({ key: k.id, tier: k.tier, label: k.name, img: k.img, price: k.price })))")
m=re.search(r"addToCart: \(\) => \{ const k = .*?coStep: 0 \}\); \}",tail); assert m
tail=tail.replace(m[0],"""addToCart: () => { const c = { ...this.state.cart }; const fam = kitSel.id.slice(0, 3); KITS.forEach((k) => { if (k.id.indexOf(fam) === 0) delete c[k.id]; }); c[kitSel.id] = 1; this.setState({ cart: this.state.done ? { [kitSel.id]: 1 } : bundle(c), cartOpen: true, done: '', coStep: 0 }); },
      addPro: () => { const c = this.state.done ? {} : { ...this.state.cart }; if (!c.pro && !c.pro2 && !c.pro3) c.pro = 1; this.setState({ cart: bundle(c), cartOpen: true, done: '', coStep: 0 }); },
      addOil: () => { const c = this.state.done ? {} : { ...this.state.cart }; if (!c.oil1 && !c.oil2 && !c.oil3) c.oil1 = 1; this.setState({ cart: bundle(c), cartOpen: true, done: '', coStep: 0 }); },
      revNext: () => { const b = document.querySelector('.revs'); if (b) b.scrollBy({ left: -(b.children[0].clientWidth + 14), behavior: 'smooth' }); },
      revPrev: () => { const b = document.querySelector('.revs'); if (b) b.scrollBy({ left: b.children[0].clientWidth + 14, behavior: 'smooth' }); },
      thumbs: GAL.map((n, i) => ({ src: IMG + n + '_200x200.jpg', l: 'תמונה ' + (i + 1), on: i === (this.state.gIdx || 0) ? 'true' : 'false', go: () => { const el = document.getElementById('g' + i); const box = el && el.parentNode; if (box) box.scrollTo({ left: el.offsetLeft - box.offsetLeft - (box.clientWidth - el.clientWidth) / 2, behavior: 'smooth' }); this.setState({ gIdx: i }); } })),
      kits: KITS.filter((k) => k.id.indexOf(PAGE) === 0).map((k) => ({ ...k, priceL: fmt(k.price), wasL: k.was ? fmt(k.was) : '', on: k.id === kitSel.id ? 'true' : 'false', pick: () => this.setState({ kit: k.id }) })),
      showUp: !!cart.pro && !cart.oil1 && !cart.oil2 && !cart.oil3 && !this.state.done && this.state.coStep !== 1, upImg: IMG + 'oil-1_500x.jpg',
      addUp: () => { const c = { ...this.state.cart }; delete c.pro; c.pro2 = 1; this.setState({ cart: c, kit: 'pro2' }); }""")
tr("const payUrl = ship === 'home' ? GROW_URL_HOME : GROW_URL_PICKUP;","""// דף תשלום קבוע ב-Grow לכל סכום. סכום בלי דף – ההזמנה נשמרת והקישור נשלח ללקוחה בוואטסאפ
      const PAY = { '289.90': GROW_URL_PICKUP, '329.90': 'https://pay.grow.link/MTA4NDY5~df277e68b131da87605f694875ceb14a-NDUwNzY4MA', '359.90': 'https://pay.grow.link/MTA4NDY5~3cd3ef69694d9f089789fcdb622f69f6-NDUwNzY4MQ', '59.90': '', '99.90': '', '129.90': '' };
      const payUrl = PAY[(itemsTotal + shipFee).toFixed(2)] || '';""")
tr("this.setState({ sending: false, done: orderId });","this.setState({ sending: false, done: orderId, payLater: !payUrl });")
tr("doneNote: 'שלחנו את הפרטים. ' +","doneNote: this.state.payLater ? 'ההזמנה נשמרה. נשלח לך בוואטסאפ קישור מאובטח לתשלום על ' + fmt(itemsTotal + shipFee) + ', והמשלוח יוצא אחרי התשלום.' : 'שלחנו את הפרטים. ' +")
# videos: the live shop's clips
m=re.search(r"const videos = \[.*?\n    \];",tail,re.S); V=[('ugc-hook','נמאס לך מהצלוליט?'),('ugc-livingroom','SkinLean בסלון'),('ugc-window','SkinLean מול החלון'),('ugc-standing','SkinLean בעמידה'),('ugc-redlight','SkinLean עם אור אדום'),('ugc-wood','SkinLean על הרגל'),('ugc-wow','SkinLean בשימוש')]
tail=tail.replace(m[0],"const videos = [\n"+",\n".join(f"      {{ src: '{A}{a}.mp4', poster: '{A}{a}.jpg', title: '{b}' }}" for a,b in V[1:])+"\n    ];")
m=re.search(r"const srcs = \[.*?\];",tail,re.S); tail=tail.replace(m[0],"const srcs = document.querySelector('.hero') ? ['/media/ce582aacdbb02cd36990ea9bb66ba804.mp4'] : [];")
m=re.search(r"\['/media/9f62a50dfac0dbfd1eff66e180b0fde9\.jpg'[^\]]*\]\.forEach",tail); tail=tail.replace(m[0],"[].forEach")
# cart drawer
m=re.search(r'<div style="display: inline-flex; align-items: center; border: 1px solid [^"]*">\s*<button type="button" sc-camel-on-click="\{\{ln\.inc\}\}".*?</div>',tail,re.S); tail=tail.replace(m[0],'')
tr('צבע: {{ln.label}}','{{ln.label}}')
k=tail.index('<sc-if value="{{showForm}}"')
tail=tail[:k]+'''<sc-if value="{{showUp}}" hint-placeholder-val="{{ false }}"><button type="button" class="up" sc-camel-on-click="{{addUp}}"><img src="{{upImg}}" alt=""><span><b>להוסיף בקבוקון שמן?</b><small>רק עוד 40 ₪ לערכה</small></span><i>הוספה</i></button></sc-if>
'''+tail[k:]
tr('<aside aria-label="סל הקניות"','<aside class="drawer" aria-label="סל הקניות"')
k=tail.index('<div style="flex: 1 1 auto; overflow-y: auto; padding: 20px;'); tail=tail[:k]+'<div class="free">'+TRUCK+'<span><b>משלוח חינם עד הבית</b>, 7–14 ימי עסקים</span></div>\n'+tail[k:]
tail=tail.replace('הסל ריק כרגע.</div>','הסל ריק כרגע.<br><a class="cta" href="/product" style="margin-top: 18px">לערכות SkinLean Pro</a></div>')
sb=re.search(r'<button type="button" sc-camel-on-click="\{\{addToCart\}\}" style="flex: 1 1 auto[^"]*">הוספה לסל</button>',tail)[0]
home_t=nav(head,'h')+'<style>.m-sticky{display:none !important}</style>'+home+'\n'+nav(tail.replace(sb,L('להזמנה','cta sb')),'h')
prod_t=nav(head,'p')+prod+'\n'+nav(tail,'p')
_g=lambda L:json.dumps([a for a,_ in L])
base_tail=tail; prod_t=prod_t.replace('__GALLERY__',_g(GI)); home_t=home_t.replace('__GALLERY__','[]')
oil_t=nav(head,'o')+oil+'\n'+nav(tail.replace("const PAGE = 'pro'","const PAGE = 'oil'").replace('SkinLean {{tierName}}','{{kitName}}').replace("tierName: tier","kitName: kitSel.name, tierName: tier"),'o')
oil_t=oil_t.replace('__GALLERY__',_g(OI))
def meta(x,T,u):
    x=re.sub(r'<title>.*?</title>',f'<title>{T}</title>',x,count=1,flags=re.S)
    return x.replace('<link rel="canonical" href="https://skinlean.co.il/">',f'<link rel="canonical" href="https://skinlean.co.il/{u}">').replace('<meta property="og:url" content="https://skinlean.co.il/">',f'<meta property="og:url" content="https://skinlean.co.il/{u}">')
os.makedirs('site2',exist_ok=True); shutil.rmtree('site2'); shutil.copytree('base','site2')
for x,y in [('st1.jpg','step-oil.jpg'),('st3.jpg','step-glide.jpg'),('st4.jpg','step-release.jpg'),('skinlean-site/media/4fe128bd8622863ae9982f9babf992a3.jpg','step-kit.jpg'),('d/up/glow.jpg','glow.jpg'),('device-cut.png','device-cut.png'),('rubik-he.woff2','rubik-he.woff2'),('rubik-la.woff2','rubik-la.woff2'),('frl-he-400.woff2','frl-he-400.woff2'),('frl-la-400.woff2','frl-la-400.woff2')]: shutil.copy(x,'site2/media/'+y)
def nopick(x,app=True):
    def q(a,b):
        nonlocal x
        assert a in x,a; x=x.replace(a,b)
    x=x.replace('משלוח חינם עד הבית או לנקודת איסוף','משלוח חינם עד הבית')
    if app:
        i=x.index('<div style="font-size: 18px; font-weight: 700">שלב 1'); j=x.index('<sc-if value="{{hasShip}}"',i); x=x[:i]+x[j:]
        q('שלב 2 · {{addrTitle}}','{{addrTitle}}'); q("'כתובת למשלוח' : 'פרטים ואיתור נקודה'","'לאן לשלוח?' : 'לאן לשלוח?'")
        q("'לאן השליח מגיע.' : 'לפי הכתובת נשלח לנקודת האיסוף הכי קרובה אלייך.'","'שליח מביא את החבילה עד הדלת, בחינם.' : ''")
        q("'השליח יתאם איתך מסירה עד הבית.' : 'נעדכן ב-SMS כשהחבילה תחכה בנקודת האיסוף הקרובה אלייך.'","'השליח יתאם איתך מסירה עד הבית.' : ''")
        q("const ship = this.state.ship || '';","const ship = 'home'; // רק משלוח עד הבית")
        q('gap: 14px; border-top: 1px solid #E1EFF8; padding-top: 18px">','gap: 14px">')
        x,n=re.subn(r'<p style="margin: 0"><strong>איסוף מנקודת חלוקה.*?</p>\s*','',x,flags=re.S); assert n==1
        x=re.sub(r"\n\s*isPickup: ship === 'pickup', isHome:.*?homeBorder:[^\n]*",'',x,count=1,flags=re.S)
        q('לבית ולנקודת איסוף','לכל ההזמנות')
        x,n=re.subn(r'<div style="[^"]*"><span>מוצרים</span>.*?</div>\s*<div style="[^"]*"><span>משלוח</span>.*?</div>\s*','',x,flags=re.S); assert n==1
        i=x.index('{{grandTotal}}'); k=x.rindex('<span>סה"כ</span>',0,i); x=x[:k]+'<span>סה"כ <small style="font-size: 14px; font-weight: 400; color: #56628A">כולל משלוח</small></span>'+x[k+len('<span>סה"כ</span>'):]
    assert not re.search('איסוף|נקודת חלוקה',x),x[re.search('איסוף|נקודת חלוקה',x).start()-60:][:120]
    return x
def oilfee(x,page):
    def q(a,b,n=1):
        nonlocal x
        assert x.count(a)==n,(x.count(a),a); x=x.replace(a,b)
    q('const HOME_FEE = 0;','const OIL_FEE = 30; // משלוח להזמנת שמן בלבד. עם ערכה בסל – חינם')
    q("const shipFee = ship === 'home' ? HOME_FEE : 0;","const hasKit = Object.keys(cart).some((k) => cart[k] > 0 && k.indexOf('oil') !== 0);\n    const shipFee = lines.length && !hasKit ? OIL_FEE : 0;")
    q("'שליח מביא את החבילה עד הדלת, בחינם.'","shipFee ? 'שליח מביא את החבילה עד הדלת.' : 'שליח מביא את החבילה עד הדלת, בחינם.'")
    q("shipLabel: !ship ? 'יש לבחור' : (shipFee ? fmt(shipFee) : 'חינם'),","shipHead: shipFee ? 'משלוח עד הבית ' + OIL_FEE + ' ₪' : (lines.length ? 'משלוח חינם עד הבית' : 'משלוח חינם לערכות'), shipTail: shipFee ? ', חינם בהזמנה עם ערכה' : ', 7–14 ימי עסקים',\n      totalNote: shipFee ? 'כולל משלוח ' + OIL_FEE + ' ₪' : 'כולל משלוח',")
    q('<b>משלוח חינם עד הבית</b>, 7–14 ימי עסקים</span>','<b>{{shipHead}}</b>{{shipTail}}</span>')
    q('color: #56628A">כולל משלוח</small>','color: #56628A">{{totalNote}}</small>')
    q("'59.90': '', '99.90': '', '129.90': ''","'89.90': 'https://pay.grow.link/MTA4NDY5~b8dfdd87b94526020d2e48eaecdd1b87-NDUwNzY4Mg', '129.90': 'https://pay.grow.link/MTA4NDY5~b36d86fa2a5759fc5f9cc94afa968674-NDUwNzY4Mw', '159.90': 'https://pay.grow.link/MTA4NDY5~edd2d64f4e8d1a15ee677bef11c9b34e-NDUwNzY4NQ'")
    q('משלוח חינם עד הבית!','משלוח חינם לערכות, עד הבית!')
    q('<strong>שליח עד הבית – חינם.</strong> מסירה לכתובת שמסרת בהזמנה.','<strong>שליח עד הבית.</strong> חינם בכל הזמנה שיש בה ערכת SkinLean Pro. בהזמנה של שמן בלבד: 30 ₪. מסירה לכתובת שמסרת בהזמנה.')
    q('(עוסק פטור – ללא מע"מ). המשלוח חינם.','(עוסק פטור – ללא מע"מ). המשלוח חינם בהזמנה הכוללת ערכה, ו-30 ₪ בהזמנה של שמן בלבד. דמי המשלוח מוצגים בסל לפני התשלום.')
    x,n=re.subn(r'<span>סה"כ</span>(<span[^>]*>)\{\{(?!grandTotal)\w+\}\}</span>',r'<span>סה"כ <small style="font-size: 14px; font-weight: 400; color: #56628A">{{totalNote}}</small></span>\1{{grandTotal}}</span>',x); assert n==1,n
    q("const itemsTotal = lines.reduce((a, l) => a + l.qty * (variants.find((v) => v.tier === l.tier && v.label === l.label).price), 0);","const itemsTotal = Math.round(lines.reduce((a, l) => a + l.qty * (variants.find((v) => v.tier === l.tier && v.label === l.label).price), 0) * 100) / 100;")
    q("total: itemsTotal + shipFee\n","total: Math.round((itemsTotal + shipFee) * 100) / 100\n")
    if page=='o':
        q('<li><b>משלוח חינם</b>עד הבית</li>','<li><b>משלוח 30 ₪</b>חינם עם ערכה</li>')
        q('עם זיג זג, משלוח חינם עד הבית. מספר מעקב נשלח ב-SMS.</div>','עם זיג זג, עד הבית. משלוח של שמן בלבד עולה 30 ₪, ובהזמנה עם ערכת SkinLean Pro המשלוח חינם. מספר מעקב נשלח ב-SMS.</div>')
    return x
home_t,prod_t,oil_t=map(nopick,(home_t,prod_t,oil_t)); s=nopick(s[:s.index('<script type="__bundler/template"')],False)+s[s.index('<script type="__bundler/template"'):]
home_t,prod_t,oil_t=oilfee(home_t,'h'),oilfee(prod_t,'p'),oilfee(oil_t,'o')
from legal_text import legal
home_t,prod_t,oil_t=map(legal,(home_t,prod_t,oil_t))
TH='SkinLean | טיפוח גוף בבית'
out('site2/index.html',meta(home_t,TH,''),meta(s,TH,''))
for tt,T,u in [(prod_t,'SkinLean Pro — מכשיר ואקום לאזורי צלוליט','product'),(oil_t,'שמן עיסוי טהור — SkinLean','oil')]: out(f'site2/{u}.html',meta(tt,T,u),meta(s,T,u))
shutil.copy('skinlean-site/thanks.html','site2/thanks.html'); q=open('site2/thanks.html').read().replace('href="/#know"','href="/product#know"'); open('site2/thanks.html','w').write(q)
q=open('site2/sitemap.xml').read(); print(q); 
if '/product' not in q: open('site2/sitemap.xml','w').write(q.replace('</urlset>','<url><loc>https://skinlean.co.il/product</loc></url><url><loc>https://skinlean.co.il/oil</loc></url></urlset>'))
