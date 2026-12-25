# Turns the raw renders into site/img/7-13.jpg: adds figures, glow and grain
from PIL import Image,ImageFilter,ImageChops,ImageEnhance,ImageOps
import numpy as np
SP='raw/';O='../../site/img/'
fig=lambda n:(lambda f:f.crop(f.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox()))(Image.open(SP+f'fig_{n}.png').convert('RGBA'))
def put(im,f,x,base,h,tint,sh=1):
    f=f.crop((0,0,f.width,int(f.height*.885)));f=f.crop(f.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox())
    f=f.resize((int(f.width*h/f.height),h));a=f.getchannel('A');rgb=np.asarray(f.convert('RGB')).astype(float)*np.array(tint);f=Image.fromarray(rgb.clip(0,255).astype('uint8'));f.putalpha(a)
    if sh:
        s=Image.new('RGBA',im.size,(0,0,0,0));e=Image.new('RGBA',(int(f.width*.8),h//11),(8,12,26,170));from PIL import ImageDraw;m=Image.new('L',e.size,0);ImageDraw.Draw(m).ellipse((0,0,e.width-1,e.height-1),fill=150);s.paste(e,(x-e.width//2,base-e.height//2-3),m);im.alpha_composite(s.filter(ImageFilter.GaussianBlur(5)))
    im.alpha_composite(f,(x-f.width//2,base-h))
def fin(im,k,glow=.45):
    im=im.convert('RGB');b=im.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(22));im=ImageChops.screen(im,b.point(lambda v:int(v*glow)))
    a=np.asarray(im).astype(float);y,x=np.mgrid[0:720,0:1280];v=1-.42*(((x-640)/800)**2+((y-360)/520)**2);r=np.random.default_rng(1).normal(0,3,(720,1280,1));Image.fromarray(((a*v[...,None]+r)).clip(0,255).astype('uint8')).save(O+f'{k}.jpg',quality=86)
R={k:Image.open(SP+f'raw{k}.png').convert('RGBA') for k in(7,8,9,10,11,13)}
c=fig('cap');a=c.getchannel('A');g=ImageOps.autocontrast(c.convert('L'));g=ImageOps.colorize(g,(18,20,26),(196,204,220),mid=(88,94,108)).convert('RGBA');g.putalpha(a);put(R[9],g,640,505,330,(1.45,1.45,1.55))
for n,x,h,b in(('b0',450,330,712),('b2',560,300,712),('b1',735,300,712),('b3',850,318,712)):put(R[9],fig(n),x,b,h,(.55,.62,.82))
for n,x,h,b in(('b0',430,300,706),('b1',535,275,700),('b2',760,275,700),('b3',860,292,706)):put(R[13],fig(n),x,b,h,(.78,.76,.86))
for k,im in R.items():fin(im,k)
e=Image.open(O+'5.jpg').convert('RGB');h,s,v=e.convert('HSV').split();s=s.point(lambda q:int(q*.38));h=h.point(lambda q:(q+118)%256);e=Image.merge('HSV',(h,s,v)).convert('RGB').transpose(Image.FLIP_LEFT_RIGHT);fin(ImageEnhance.Contrast(e).enhance(1.12),12,.3)
