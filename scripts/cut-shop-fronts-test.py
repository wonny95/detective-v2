# Street view test (design/lost-child-walk.html, mode E): cuts flat shop fronts out of the old town map sheet. Run from the project folder.
from PIL import Image, ImageFilter
import numpy as np, colorsys
src=Image.open('assets/places/lostchild/townmap-buildings-v2-gemini-original.jpg').convert('RGB'); K=2336/2212
a=np.array(src).astype(int); g=(a[...,1]>150)&(a[...,1]-a[...,0]>70)&(a[...,1]-a[...,2]>70)
al=Image.fromarray(((~g)*255).astype('uint8')).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1))
full=src.copy(); full.putalpha(al)
B=lambda *b: tuple(round(v*K) for v in b)
box={'books':(84,160,655,660),'toys':(822,135,1392,686),'cafe':(1558,125,2128,696),'post':(84,992,655,1490),'flowers':(820,1008,1392,1474),'bank':(1572,930,2112,1570)}
clear={'toys':(1369,448,1392,700),'toys2':(1384,280,1392,700),'cafe':(1558,452,1582,700),'cafe2':(1558,290,1566,700),'bank':(1572,1120,1582,1570),'bank2':(1572,1100,1575,1570),'post2':(84,992,655,997)}
out={}
for n,b in box.items():
    im=full.copy()
    for k in (n,n+'2'):
        if k in clear: im.paste((0,0,0,0),B(*clear[k]))
    im=im.crop(B(*b)); arr=np.array(im).astype(int); m=arr[...,3]>0; arr[...,1]=np.where(m,np.minimum(arr[...,1],np.maximum(arr[...,0],arr[...,2])+12),arr[...,1]); im=Image.fromarray(arr.astype('uint8'))
    out[n]=im
def rel(n,b): x,y=box[n][:2]; return B(b[0]-x,b[1]-y,b[2]-x,b[3]-y)
# shops whose door was on another side get the bookstore's door
door=out['books'].crop(rel('books',(330,590,408,660)))
def put_door(n,cx,bottom,h): 
    x,y=box[n][:2]; d=door.resize((round(86*K),round(h*K))); out[n].paste(d,(round((cx-43-x)*K),round((bottom-y)*K)-d.height))
put_door('toys',1106,685,112); put_door('cafe',1844,695,112); put_door('post',369,1489,112)
# a plain house: the toy shop without its train and sign
h=out['toys'].copy(); t=h.crop(rel('toys',(870,246,1004,346)))
for y0 in (246,316):
    for k,x0 in enumerate((990,1080)): h.paste(t if k else t.transpose(Image.FLIP_LEFT_RIGHT),rel('toys',(x0,y0,0,0))[:2])
px=np.array(h.crop(rel('toys',(1040,550,1170,566))))[...,:3].reshape(-1,3); c=tuple(int(v) for v in np.median(px,0)); h.paste(Image.new('RGBA',B(0,0,516,104)[2:],c+(255,)),rel('toys',(849,452,0,0))[:2])
def tint(im,hue,sat,val,wallc):
    arr=np.array(im).astype(float)/255; r,gc,b=arr[...,0],arr[...,1],arr[...,2]; mx=arr[...,:3].max(2); mn=arr[...,:3].min(2); blue=(b>r+.08)&(b>=gc)&((mx-mn)/(mx+1e-6)>.25)
    c=np.array(colorsys.hsv_to_rgb(hue,sat,1)); base=np.clip(mx*val,0,1)[...,None]*c; arr[...,:3]=np.where(blue[...,None],base,arr[...,:3]); cream=(r>.85)&(gc>.75)&(b>.6)&(r>b+.06); arr[...,:3]=np.where(cream[...,None],arr[...,:3]*np.array(wallc),arr[...,:3]); return Image.fromarray((np.clip(arr,0,1)*255).astype('uint8'))
for i,(hu,sa,va,wc) in enumerate([(.38,.2,.86,(1,1,.97)),(.07,.36,.82,(.93,.97,1)),(.58,.16,.8,(1,.95,.9)),(.1,.22,.95,(.94,.98,.93))]): out[f'house{i+1}']=tint(h,hu,sa,va,wc)
for n,im in out.items():
    if not n.startswith('house'): continue   # the six shops come from scripts/cut-shop-fronts.py now
    im.resize((420,round(im.height*420/im.width)),Image.LANCZOS).save(f'design/lost-child-walk/front-{n}.webp',quality=88)
