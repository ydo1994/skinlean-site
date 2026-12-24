import shutil,re,subprocess
shutil.rmtree('site5',ignore_errors=True); shutil.copytree('site2','site5')
L='https://pay.grow.link/MTA4NDY5~0cca2aa4e3b93c92209f6e1128f383d9-NDUxMzA5Mw'
for n in('index','product','oil'):
    p=f'site5/{n}.html'; s=open(p).read()
    def r(a,b):
        global s
        assert s.count(a)==1,(n,s.count(a),a); s=s.replace(a,b)
    r("const itemsTotal = Math.round(","const itemsTotal = lines.length ? 5 : Math.round(")
    r("const shipFee = lines.length && !hasKit ? OIL_FEE : 0;","const shipFee = 0;")
    r("const PAY = {",f"const PAY = {{ '5.00': '{L}',")
    r("items: lines.map(","items: 'בדיקה, לא לשלוח: ' + lines.map(")
    r("const fmt = (n) => (","const fmt = (n) => '5 ₪' || (")
    r("משלוח חינם לערכות, עד הבית!","אתר בדיקה: כל הזמנה 5 ₪, בלי מוצר")
    s=s.replace('289.90 ₪','5 ₪').replace('מ-59.90 ₪','5 ₪').replace('<head>','<head><meta name="robots" content="noindex">',1)
    open(p,'w').write(s)
