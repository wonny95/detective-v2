# The time capsule case's two close looks of the stump (stump-yard, capsule-open: 4:3) left a wide window's sides empty
# (user report 2026-12-21). Their sides are taken from the same yard drawn wide (stumpyard.webp, the ending's picture),
# fitted at each pillar and blended in: no new picture. Writes <name>-wide.webp (PAD px added on each side).
# Usage, from the project folder: python scripts/widen-capsule-stump.py [folder]
import numpy as np,sys
from PIL import Image,ImageDraw,ImageFilter
D='assets/places/capsule/';out=sys.argv[1] if len(sys.argv)>1 else D.rstrip('/')
W=Image.open(D+'stumpyard.webp').convert('RGB')
PAD=440; H=896; TW=1200+2*PAD
def warp(sx,tx,sy,ty): # out px -> wide px
    return np.array(W.transform((TW,H),Image.AFFINE,(sx,0,tx-sx*PAD,0,sy,ty),Image.BICUBIC),float)
L=warp(1.1,728,1.12,80); R=warp(1.1,1886-1.1*1060,1.075,90)
# the street behind the railing is out of focus in the close pictures: the sides' too, above the railing and the pillars
def soft(w,poly):
    im=Image.fromarray(w.clip(0,255).astype('uint8')); m=Image.new('L',im.size,0); ImageDraw.Draw(m).polygon(poly,fill=255)
    m=m.filter(ImageFilter.GaussianBlur(1.2)); return np.array(Image.composite(im.filter(ImageFilter.GaussianBlur(3)),im,m),float)
L=soft(L,[(0,0),(540,0),(540,166),(368,170),(368,223),(80,241),(0,246)]); R=soft(R,[(1560,0),(2080,0),(2080,256),(2000,250),(1720,228),(1720,168),(1560,166)])
for f in ['stump-yard','capsule-open']:
    a=np.array(Image.open(D+f+'.webp').convert('RGB'),float)
    c=np.zeros((H,TW,3)); c[:,PAD:PAD+1200]=a
    F=34
    for side,w in (('L',L),('R',R)):
        xs=slice(PAD,PAD+70) if side=='L' else slice(PAD+1130,PAD+1200)
        # row-band tone match of the side to the picture's edge
        d=(c[:,xs]-w[:,xs]).mean(1); k=np.ones(161)/161
        d=np.stack([np.convolve(np.pad(d[:,i],80,'edge'),k,'valid') for i in range(3)],1)
        w2=np.clip(w+d[:,None,:],0,255)
        if side=='L':
            c[:,:PAD]=w2[:,:PAD]
        else:
            c[:,PAD+1200:]=w2[:,PAD+1200:]
        # a short blend at the wall, a long one over the plain ground
        x=np.arange(1200)[None,:] if side=='L' else np.arange(1199,-1,-1)[None,:]
        width=np.interp(np.arange(H),[0,600,700,H],[34,34,170,170])[:,None]
        if f=='capsule-open' and side=='R': width=np.minimum(width,90)
        m=np.clip(x/width,0,1)[:,:,None]; s=slice(PAD,PAD+1200)
        c[:,s]=c[:,s]*m+w2[:,s]*(1-m)
    im=Image.fromarray(c.round().astype('uint8')); im.save(f'{out}/{f}-wide.webp',quality=90,method=6)
