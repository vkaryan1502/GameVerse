from pathlib import Path
from html import escape
import math,textwrap
root=Path('.')
src=(root/'build-mansion-blockout.py').read_text(encoding='utf-8-sig')
scope={'math':math}
exec(src[src.index('specs=[]'):src.index('def build():')],scope)
lines=src.split('def build():',1)[1].split(" report['planned_boxes']",1)[0]
exec(textwrap.dedent(lines),scope)
spec=scope['specs']
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1740" height="1170" viewBox="0 0 1740 1170">','<rect width="1740" height="1170" fill="#111b29"/>']
def label(x,y,value,size=15,color='#e6edf7',anchor='start',weight=500):
 svg.append(f'<text x="{x}" y="{y}" fill="{color}" font-family="Segoe UI, sans-serif" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}">{escape(value)}</text>')
def panel(x,y,w,h,title,detail):
 svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="15" fill="#19273a" stroke="#33475e"/>')
 label(x+25,y+34,title,21,weight=650)
 label(x+25,y+57,detail,13,'#a2b3c8')
def draw(x,y,w,h,extent,boxes,labels,kind):
 x0,x1,y0,y1=extent
 scale=min(w/(x1-x0),h/(y1-y0))
 a=x+(w-(x1-x0)*scale)/2-x0*scale
 b=y+(h-(y1-y0)*scale)/2+y1*scale
 for folder,name,px,py,z,dx,dy,dz,yaw in boxes:
  if kind=='site':
   if 'Grade' in name or 'grade' in name: color='#314351'
   elif 'Roads' in folder or name.startswith('Drive court'): color='#647887'
   elif 'Swimming pool' in folder:color='#4c99b8' if name.startswith('Pool basin') else '#7492a0'
   elif 'Garden zones' in folder:color='#547a6b'
   elif 'Boundary' in folder or 'Neighbor' in folder:color='#a6bccb'
   elif name=='Mansion footprint':color='#b6c5d4'
   else:color='#8399ac'
  else:
   if 'opening header' in name:continue
   if 'slab' in name:color='#344c60'
   elif 'tread' in name:color='#76a8b8'
   elif 'fountain' in name:color='#578f9c'
   elif 'window sill' in name:color='#7d9daf'
   else:color='#cbd9e5'
  xx=a+(px-dx/2)*scale; yy=b-(py+dy/2)*scale
  svg.append(f'<rect x="{xx:.2f}" y="{yy:.2f}" width="{dx*scale:.2f}" height="{dy*scale:.2f}" fill="{color}" transform="rotate({-yaw} {a+px*scale:.2f} {b-py*scale:.2f})"/>')
 for n,px,py,dx in labels:
  limit=max(8,int(dx*scale/5.7))
  parts=textwrap.wrap(n,limit)
  for i,p in enumerate(parts):
   label(a+px*scale,b-py*scale+(i-(len(parts)-1)/2)*12+3,p,10,'#142534' if kind=='site' and n=='Mansion' else '#eef5fc','middle',600)
label(44,56,'LUXURY MANSION ESTATE',32,weight=700)
label(45,82,'ARCHITECTURAL BLOCKOUT  /  UNREAL ENGINE 5.8  /  NORTH UP',14,'#9fb3cb',weight=650)
panel(35,109,817,505,'01  Estate','120 × 100 m enclosed property')
site=[s for s in spec if s[0].startswith('00')]
site.insert(5,('00 Estate','Mansion footprint',0,10,0,65,50,.1,0))
draw(60,179,765,410,(-78,78,-64,53),site,[('Mansion',0,10,65),('Pool',0,43,29),('BBQ',-31,43,23),('Gazebo',34,44,10),('West garden',-44,10,25),('East garden',41,9,23),('Service road',51,14,17),('Drive court',0,-24,22),('Main gate',0,-49,18),('Gatehouse',10,-47,14),('Public road',0,-58,30)],'site')
for px,py,title,detail,key,layer,ext in [
 (884,109,'02  Ground Floor','65 × 50 m footprint  |  floor +0.60 m','G','01',(-35,35,-17,37)),
 (35,640,'03  First Floor','Open courtyard and stair void  |  floor +4.85 m','U','02',(-35,35,-17,37)),
 (884,640,'04  Basement','Aligned below the foyer  |  floor −3.20 m','B','03',(-28,28,-15,28))]:
 panel(px,py,817,500,title,detail)
 names=[(n,(r[0]+r[1])/2,(r[2]+r[3])/2,r[1]-r[0]) for n,r in scope[key].items()]
 if key=='U':names.append(('Open to courtyard below',0,11,24))
 selected=[s for s in spec if s[0].startswith(layer)]
 if key=='U': selected.extend(s for s in spec if 'Foyer to first floor tread' in s[1])
 draw(px+30,py+70,757,408,ext,selected,names,'plan')
svg.append('</svg>')
(root/'Mansion_Estate_Floor_Plans.svg').write_text('\n'.join(svg),encoding='utf-8')
