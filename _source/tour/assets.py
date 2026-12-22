# builds tour/assets.js : images as data URIs (WebGL can't read file:// images)
import base64,io,sys
from PIL import Image
R='/home/claude/tour_wt/img/'
def enc(im,q=84,png=False):
    b=io.BytesIO(); im.save(b,'PNG') if png else im.convert('RGB').save(b,'JPEG',quality=q)
    return ('data:image/png;base64,' if png else 'data:image/jpeg;base64,')+base64.b64encode(b.getvalue()).decode()
o={}
o['logo']=enc(Image.open(R+'logo.png'),png=True)
S=R+'plat/sadara/c/'
def crop(n,box): 
    im=Image.open(S+n).convert('RGB'); w,h=im.size; return im.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h)))
o['s1']=enc(crop('subjects.jpg',(.12,.0,.88,.80)),92)
o['s2']=enc(crop('lesson.jpg',(.20,.14,.80,.80)),92)
o['s3']=enc(crop('exam.jpg',(.10,.0,.90,1)),92)
from PIL import ImageDraw
im=Image.open(S+'podium.jpg').convert('RGB');d=ImageDraw.Draw(im);bg=im.getpixel((330,350));d.rectangle((350,321,467,342),fill=bg);d.rectangle((557,312,672,332),fill=bg);im.save('/tmp/pod.png')
w,h=im.size;o['s4']=enc(im.crop((257,28,778,326)),92)   # no real student names
for i in range(1,5):
    im=Image.open(R+f'qhonor{i}.jpg').convert('RGB'); im.thumbnail((900,1200)); o[f'h{i}']=enc(im)
def ph(k,f,m=820,box=None):
    im=Image.open(R+f).convert('RGB')
    if box: w,h=im.size;im=im.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h)))
    im.thumbnail((m,m));o[k]=enc(im,82)
for i in (1,2,4,5,6,7,8):
    im=Image.open(R+f'committee/0{i}.png').convert('RGBA');w,h=im.size;c=im.getbbox();cx=(c[0]+c[2])//2
    im=im.crop((max(0,cx-h//2),0,max(0,cx-h//2)+h,h));im.thumbnail((330,330));o[f'c{i}']=enc(im,png=True)
for k,f in dict(d1='doc1.png',d2='doc2.png',d3='doc3.png').items(): ph(k,f,900)
for n in 'plc_10 partner_6 vol_1 parents_12 plc_digital_1 sci_fest volcano skeleton organs_pair chem_lab chem2 smartclass2 group1 labpc_1 eng_1 civil evac_4 fac_firepump evac_7 evac_6 fac_clinic fac_radio fac_lobby fac_stairs fac_water natday1 natday2 maker1 maker2 o03'.split(): ph(n,n+'.jpg')
ph('evac_3','evac_3.jpg',1500)
ph('m1','plat/11-magazine.png',1300,(.0,.0,1,1));ph('m2','plat/11-magazine-03-competition.png',1300,(.18,.0,.82,.74));ph('m3','plat/11-magazine-04-archive.png',1300,(.15,.0,.85,.72))
ph('a1','athar_p1.jpg',1100);ph('a2','athar_p2.jpg',1100);ph('a4','athar_p4.jpg',1100)
ph('q1','plat/qudrati/06-guided-training.jpg',1024,(.13,.0,.87,.56));ph('q2','plat/qudrati/c/10-simulator-exam.jpg',1024,(.15,.04,.85,.90))
import json
open('/home/claude/tour_wt/tour/assets.js','w').write('window.TOUR_IMG='+json.dumps(o)+';')
print({k:len(v)//1024 for k,v in o.items()})
