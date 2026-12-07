import json,traceback
R='C:/Users/vk285/Documents/New folder/';r={'created':[]};room='08'
try:
 exec(compile(open(R+'phase5-lib.py').read(),R+'phase5-lib.py','exec'));z=360
 for i,h in enumerate([170,235,300]):
  box('Wall_Storage_Shelf_'+str(i),(-1340,1080,z+h),(40,260,6),steel,'Storage_Shelves')
  for y in [970,1190]:box('Shelf_Bracket_'+str(i)+'_'+str(y),(-1350,y,z+h-12),(24,10,24),dark,'Storage_Shelves',collision=False)
  for k in [-1,0,1]:
   box('Instrument_Case_'+str(i)+'_'+str(k),(-1340,1080+k*75,z+h+18),(30,60,30),dark,'Storage_Shelves')
   box('Instrument_Case_Label_'+str(i)+'_'+str(k),(-1323,1080+k*75,z+h+18),(2,38,10),paper,'Storage_Shelves',collision=False)
 unreal.SystemLibrary.execute_console_command(w,'RebuildNavigation')
except Exception:r['error']=traceback.format_exc()
open(R+'phase5-workshop-shelves.json','w').write(json.dumps(r,indent=2))
