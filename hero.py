import numpy as np,cv2
from PIL import Image
from scipy import ndimage as nd
o=np.array(Image.open('cut-isnet-general-use.png'));src=np.array(Image.open('shopmedia/b-kit.jpg').convert('RGB'))
a=o[...,3]; solid=nd.binary_fill_holes(a>110); lab,n=nd.label(solid); sz=nd.sum(solid,lab,range(1,n+1)); solid=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>4000])
inner=nd.binary_erosion(solid,iterations=3); al=np.where(inner,255,np.where(nd.binary_dilation(solid,iterations=2),a,0)).astype(np.float32)/255
al=cv2.GaussianBlur(al,(0,0),.7)
ys,xs=np.where(al>.3);y0,y1,x0,x1=ys.min()-4,ys.max()+5,xs.min()-4,xs.max()+5
P=src[y0:y1,x0:x1].astype(np.float32)/255;M=al[y0:y1,x0:x1]
P=np.clip(P*np.array([.965,.99,1.02])*1.02,0,1)  # מעט קריר יותר
def hexc(h): return np.array([int(h[i:i+2],16) for i in(1,3,5)],np.float32)/255
def scene(W,H,cx,base,pw,out):
    Y,X=np.mgrid[0:H,0:W].astype(np.float32)
    hz=base-H*.16
    t=np.clip(Y/hz,0,1)[...,None]; wall=hexc('#C3DAE8')*(1-t)+hexc('#DDEBF4')*t
    t2=np.clip((Y-hz)/(H-hz),0,1)[...,None]; floor=hexc('#E6F1F8')*(1-t2)+hexc('#CFE2EE')*t2
    k=1/(1+np.exp(-(Y-hz)/(H*.02)))[...,None]; I=wall*(1-k)+floor*k
    # אור רך מהצד
    g=np.exp(-(((X-cx-W*.1)/(W*.42))**2+((Y-base*.55)/(H*.36))**2))[...,None]; I=I+(1-I)*g*.55
    # פס אור אלכסוני של חלון
    u=(X-cx)*.86+(Y-base)*.5; b=np.zeros((H,W),np.float32); S=pw
    for c,w in((-S*.95,S*.17),(-S*.62,S*.17),(S*.86,S*.17),(S*1.19,S*.17)): b+=((abs(u-c)<w/1.25)).astype(np.float32)
    b*=(Y<hz+H*.02); b=cv2.GaussianBlur(b,(0,0),pw*.03)[...,None]; I=I+(1-I)*b*.33
    def ell(cxx,cy,rx,ry): return ((X-cxx)/rx)**2+((Y-cy)/ry)**2
    def plinth(cxx,cy,rx,ry,h,I):
        sh=cv2.GaussianBlur((ell(cxx+rx*.10,cy+h+ry*.25,rx*1.06,ry*1.15)<1).astype(np.float32),(0,0),rx*.06)[...,None]; I=I*(1-sh*np.array([.30,.24,.18],np.float32))
        side=((abs(X-cxx)<rx)&(Y>cy)&(ell(cxx,cy+h,rx,ry)<1)|((abs(X-cxx)<rx)&(Y>cy)&(Y<cy+h))).astype(np.float32); side=cv2.GaussianBlur(side,(0,0),.8)[...,None]
        q=np.clip((X-cxx)/rx,-1,1); shade=(.80+.20*np.exp(-((q-.25)/.5)**2)-.10*np.clip(-q,0,1)**2)[...,None]
        sv=np.clip((shade-.7)/.3,0,1); I=I*(1-side)+(hexc('#BCD3E2')*(1-sv)+hexc('#F1F8FC')*sv)*side
        top=cv2.GaussianBlur((ell(cxx,cy,rx,ry)<1).astype(np.float32),(0,0),.8)[...,None]; tc=hexc('#F4F9FC')*(1-.05*np.clip((X-cxx)/rx*-.5+.5,0,1))[...,None]
        I=I*(1-top)+tc*top
        rim=np.exp(-((np.sqrt(ell(cxx,cy,rx,ry))-1)/.006)**2)*(Y>cy); return I+(1-I)*rim[...,None]*.7
    s=pw/P.shape[1]; ph=int(P.shape[0]*s)
    rx=pw*.66; ry=rx*.20; h1=pw*.10
    I=plinth(cx,base+h1*1.0,rx*1.28,ry*1.28,h1*1.05,I); I=plinth(cx,base,rx,ry,h1,I)
    p=cv2.resize(P,(pw,ph),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_LANCZOS4);m=np.clip(cv2.resize(M,(pw,ph),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC),0,1)
    x=int(cx-pw/2);y=int(base+ry*.42-ph)
    full=np.zeros((H,W),np.float32);full[y:y+ph,x:x+pw]=m
    # צל מגע: תחתית הצללית, שטוחה
    foot=np.zeros((H,W),np.float32)
    for fx,fw in((.155,.085),(.49,.185),(.885,.088)):
        cx_=int(pw*fx); bot=y+np.where(m[:,max(cx_-3,0):cx_+3].max(1)>.5)[0].max(); r=pw*fw*.16
        foot=np.maximum(foot,(ell(x+pw*fx,bot-r*.72,pw*fw,r)<1).astype(np.float32))
    sh=cv2.GaussianBlur(foot,(0,0),pw*.006)*.62+cv2.GaussianBlur(np.roll(foot,int(pw*.035),1),(0,0),pw*.035)*.30
    topmask=(ell(cx,base,rx,ry)<1.0); sh=sh*topmask
    I=I*(1-sh[...,None]*np.array([.92,.82,.70],np.float32))
    R=np.zeros((H,W,3),np.float32);R[y:y+ph,x:x+pw]=np.clip(p,0,1);I=I*(1-full[...,None])+R*full[...,None]
    I=np.clip(I+np.random.default_rng(1).normal(0,.0035,(H,W,1)),0,1)
    Image.fromarray((I*255+.5).astype(np.uint8)).save(out,quality=90,progressive=True)
scene(1200,2060,600,1560,850,'shopmedia/hero-m.jpg'); scene(2400,1150,760,850,800,'shopmedia/hero-d.jpg')
