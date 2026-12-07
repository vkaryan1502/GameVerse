from PIL import Image,ImageDraw
from pathlib import Path
R=Path('C:/Users/vk285/Documents/New folder');out=Image.new('RGB',(1800,6*360),'#151515');d=ImageDraw.Draw(out)
for n in range(1,19):
 im=Image.open(R/f'Room{n:02}_FreeAssets_Preview.png').convert('RGB');im.thumbnail((590,330));x=((n-1)%3)*600;y=((n-1)//3)*360;out.paste(im,(x,y+25));d.text((x+8,y+5),f'Room {n:02}',fill='white')
out.save(R/'FreeAssets_AllRooms_Review.jpg',quality=88)
