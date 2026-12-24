# תמונות וסרטונים מהחנות -> media/shop ; הפניות מכתובות Shopify
import re,os,sys,glob
from PIL import Image,ImageOps
SRC=sys.argv[1]; P='https://cdn.shopify.com/s/files/1/0887/9351/4341/t/1/assets/skinlean-'; O='site2/media/shop/'
os.makedirs(O,exist_ok=True); need=set()
for f in('index','product','oil'):
    p=f'site2/{f}.html'; s=open(p).read()
    need|=set(re.findall(re.escape(P)+r'([\w.-]+\.(?:jpg|mp4))',s))
    need|=set(re.findall(r"IMG \+ '([\w-]+\.jpg)'",s))
    g=re.search(r'const GAL = \[(.*?)\]',s)[1]; need|={n+'_200x200.jpg' for n in re.findall(r'[\w-]+',g)}
    s=s.replace(P,'/media/shop/'); assert 'cdn.shopify' not in s; open(p,'w').write(s)
for n in sorted(need):
    m=re.match(r'(.+?)_(\d+)x(\d*)\.jpg$',n)
    if not m: open(O+n,'wb').write(open(f'{SRC}/{n}','rb').read()); continue
    im=ImageOps.exif_transpose(Image.open(f'{SRC}/{m[1]}.jpg')); icc=im.info.get('icc_profile'); im=im.convert('RGB')
    im.thumbnail((int(m[2]),int(m[3] or 99999)),Image.LANCZOS); im.save(O+n,quality=86,progressive=True,icc_profile=icc)
R=[('/products/skinlean-pro','/product'),('/products/skinlean-oil','/oil'),('/products/*','/product'),('/collections/*','/product'),('/cart','/product'),('/pages/contact','/'),('/pages/%D7%90%D7%97%D7%A8%D7%99%D7%95%D7%AA-%D7%95%D7%A9%D7%99%D7%A8%D7%95%D7%AA','/#warranty'),('/pages/%D7%94%D7%A6%D7%94%D7%A8%D7%AA-%D7%A0%D7%92%D7%99%D7%A9%D7%95%D7%AA','/#a11y'),('/pages/*','/'),('/policies/refund-policy','/#cancel'),('/policies/shipping-policy','/#shipping'),('/policies/*','/')]
open('site2/_redirects','w').write(''.join(f'{a} {b} 301\n' for a,b in R))
print(len(need),'files',sum(os.path.getsize(f) for f in glob.glob(O+'*'))//1024,'KB')
