import json,traceback
R='C:/Users/vk285/Documents/New folder/';r={'created':[]};room='17'
try:
 exec(compile(open(R+'phase8-lib.py').read(),R+'phase8-lib.py','exec'));assert not any(a.get_actor_label().startswith('R17_') for a in s.get_all_level_actors());concrete=unreal.load_asset(folder+'M_Facility_Wall_WorldScale');bedding=unreal.load_asset(folder+'M_Staff_Bedding')
 specs=[('NW',-660,4900,-90,4440),('NE',0,4900,-90,4440),('SW',-660,5360,90,5770),('SE',0,5360,90,5770)]
 for i,(name,x,y,yaw,back) in enumerate(specs):
  retune('Sleeping_Cell_'+name,400,(.50,.65,.72))
  existing_door(name+'_Isolation_Door',(x,y,0),yaw,180,280,True)
  for dx in [-135,135]:box(name+'_Reinforced_Jamb_'+str(dx),(x+dx,y,250),(90,24,500),concrete,'Reinforcement')
  box(name+'_Reinforced_Header',(x,y,390),(180,24,220),concrete,'Reinforcement')
  front=y+30 if yaw==-90 else y-30;face=90 if yaw==-90 else -90
  text(name+'_Cell_ID','ISO '+str(i+1)+' / QUARANTINE',(x,front,350),face,14,(240,175,55))
  box(name+'_Monitor_Back',(x+135,front,180),(65,20,85),dark,'Monitoring')
  box(name+'_Monitor_Display',(x+135,front+(12 if yaw==-90 else -12),190),(52,2,45),cyan,'Monitoring',collision=False)
  text(name+'_Status','CLEARED / ENTRY' if name!='SE' else 'LOCK DAMAGE',(x+135,front+(15 if yaw==-90 else -15),175),face,7)
  box(name+'_Emergency_Button',(x-135,front,155),(32,16,32),red,'Emergency_Controls',collision=False)
  # Minimal abandoned-cell furniture, offset from the walkable centre.
  bx=x-95;box(name+'_Cot_Frame',(bx,back,45),(105,210,8),dark,'Interior')
  box(name+'_Cot_Pad',(bx,back,56),(96,200,14),bedding,'Interior')
  for dy in [-85,85]:box(name+'_Cot_Leg_'+str(dy),(bx,back+dy,22),(70,14,44),steel,'Interior')
  box(name+'_Abandoned_Tray',(x+100,back+30,3),(50,40,6),steel,'Interior',yaw=12,collision=False)
  luminaire(name+'_Interior_Light',x,back,425)
  point(name+'_Emergency_Fill',(x,front,290),120,(1,.025,.015),220)
 # Small damage marks and a detached lock cover in one cell, without excess clutter.
 for k in range(3):box('SE_Scratched_Plate_'+str(k),(145,5720+k*30,130),(3,50,4),rust,'Damage',collision=False)
 box('SE_Detached_Lock_Cover',(90,5530,4),(40,30,8),rust,'Damage',yaw=18,collision=False)
 retune('Sleeping_Crosspassage',500,(.47,.60,.68))
 text('Quarantine_Block_ID','17 / ISOLATION - CONTAINMENT PROCEDURES',(360,4940,360),90,16,(240,170,50))
 finish_room((-1200,5130,175),0)
except Exception:r['error']=traceback.format_exc()
open(R+'phase8-room17-construction.json','w').write(json.dumps(r,indent=2))
