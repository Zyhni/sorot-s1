from PIL import Image,ImageDraw,ImageFont
import shutil,os
if not os.path.exists('assets/cam/orig'): shutil.copytree('assets/cam/textures','assets/cam/orig')
O='assets/cam/orig/Camera_01_';D='assets/cam/textures/Camera_01_'
K=2.56
def F(s,w='Medium'): return ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
def box(b): return tuple(int(v*K) for v in b)
def patch(im,b,flat=None):
    b=box(b);d=ImageDraw.Draw(im)
    if flat is None: flat=im.getpixel((b[0]-6 if b[0]>8 else b[2]+6,(b[1]+b[3])//2))
    d.rectangle(b,fill=flat)
ring=(12,334,935,360); top=[(1180,912,1355,1006),(995,1022,1135,1050)]
im=Image.open(O+'lens_body_diff_4k.jpg').convert('RGB');patch(im,ring,(10,10,10));d=ImageDraw.Draw(im)
for t,x in(('PRIMA 50 mm  1:1.4',35),('SOROT',430),('E 46',610),('No. 0001',780)):
    d.text((x*K,346*K),t,font=F(50),fill=(235,235,232),anchor='lm')
im.save(D+'lens_body_diff_4k.jpg',quality=95)
im=Image.open(O+'body_diff_4k.jpg').convert('RGB')
for b in top: patch(im,b,(10,10,10))
L=Image.new('RGB',(900,400),(10,10,10));d=ImageDraw.Draw(L)
d.text((30,120),'SOROT',font=F(118,'SemiBold'),fill=(230,230,226),anchor='lm')
d.text((34,240),'S1 — No. 0001',font=F(52),fill=(215,215,210),anchor='lm')
L=L.crop((0,30,480,300)).rotate(180);im.paste(L,(int(1140*K)-60,int(925*K)))
im.save(D+'body_diff_4k.jpg',quality=95)
for m,bs in(('lens_body',[ring]),('body',top)):
    for k in('nor_gl','arm'):
        im=Image.open(O+f'{m}_{k}_4k.jpg').convert('RGB')
        for b in bs: patch(im,b,(128,128,255) if k=='nor_gl' else None)
        im.save(D+f'{m}_{k}_4k.jpg',quality=95)
im=Image.open(O+'strap_nor_gl_4k.jpg').convert('RGB');k=4096/900;d=ImageDraw.Draw(im)
for b in((364,111,430,132),(204,164,268,185)): d.rectangle([int(v*k) for v in b],fill=(128,128,255))
im.save(D+'strap_nor_gl_4k.jpg',quality=95)
