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
import json
open('/home/claude/tour_wt/tour/assets.js','w').write('window.TOUR_IMG='+json.dumps(o)+';')
print({k:len(v)//1024 for k,v in o.items()})
