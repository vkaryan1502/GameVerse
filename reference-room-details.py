import json,traceback,math
R='C:/Users/vk285/Documents/New folder/';r={'created':[],'regions':{}};room='01'
try:
 exec(compile(open(R+'phase8-lib.py').read(),R+'phase8-lib.py','exec'));boxmesh=unreal.load_asset(folder+'SM_Equipment_Bevel_Box');lamp=unreal.load_asset(json.load(open(R+'reference-reusable-details.json'))['sconce']);assert lamp
 regions={'01':[(-2820,-240,-7080,-3540,720)],'02':[(480,1800,-6480,-4140,900)],'03':[(-2820,-240,-2820,-660,360)],'04':[(1380,2460,-3600,-3000,540)],'05':[(1080,3060,-2280,-960,360)],'06':[(-2522,-1392,720,2280,360)],'07':[(420,3060,-240,2040,180)],'08':[(-1368,-238,720,2280,360)],'09':[(2910,4170,4050,5010,0)],'10':[(-3180,-1500,3000,5280,0)],'11':[(2910,4170,5370,6630,0)],'12':[(-2820,-960,6000,7260,180)],'13':[(480,1080,4620,5340,0)],'14':[(-180,1098,6300,7188,0)],'15':[(-2160,-1800,-660,720,360),(-1350,-540,-660,645,360),(-675,1380,3000,3810,0),(1005,1815,2760,4110,0)],'16':[(1380,2190,3810,6300,0),(480,840,5340,6300,0)],'17':[(-1500,1080,4920,5340,0)],'18':[(1122,2400,6300,7440,0)]};r['regions']=regions
 for room,rects in regions.items():
  for zone,(x0,x1,y0,y1,z) in enumerate(rects):
   pre='Ref_'+str(zone)+'_';alongY=y1-y0>=x1-x0;start=y0+80 if alongY else x0+80;end=y1-80 if alongY else x1-80
   def pos(t,cross,h):return (cross,t,h) if alongY else (t,cross,h)
   edge=x0 if alongY else y0
   for k,diam in enumerate([13,9,4]):
    side=edge+34+k*25;pipe_between(pre+'Supply_'+str(k),pos(start,side,z+425+k*14),pos(end,side,z+425+k*14),diam,rust if k==0 else steel,'Reference_Rework/Services')
    if k<2:
     for i,t in enumerate(range(int(start+70),int(end),240)):
      mesh(pre+'Flange_'+str(k)+'_'+str(i),torus,pos(t-2,side,z+425+k*14),(diam*.014,diam*.014,.12),steel,'Reference_Rework/Services',collision=False,rot=unreal.MathLibrary.make_rot_from_z(unreal.Vector(0,1,0) if alongY else unreal.Vector(1,0,0)))
   for i,t in enumerate(range(int(start+70),int(end),240)):
    box(pre+'Service_Clamp_'+str(i),pos(t,edge+58,z+459),(95,8,8) if alongY else (8,95,8),dark,'Reference_Rework/Services',collision=False)
   # Physical lamp housings and warm local practicals on opposite wall quarters.
   for side,fraction in [(0,.25),(1,.75)]:
    t=(y0+(y1-y0)*fraction) if alongY else (x0+(x1-x0)*fraction);cross=(x0+12 if side==0 else x1-12) if alongY else (y0+12 if side==0 else y1-12);yaw=(0 if side==0 else 180) if alongY else (90 if side==0 else -90);p=pos(t,cross,z+270);mesh(pre+'Caged_Sconce_'+str(side),lamp,p,(.65,.65,.65),None,'Reference_Rework/Practical_Lights',yaw,False)
    lightcross=cross+(42 if side==0 else -42);point(pre+'Warm_Practical_'+str(side),pos(t,lightcross,z+263),210 if room in ['04','13','17'] else 330,(1,.70,.42),430,False)
   # Wall intake grille and a vertical conduit feed, above walking clearance.
   t=(start+end)*.5;normal=unreal.Vector(1,0,0) if alongY else unreal.Vector(0,1,0);p=pos(t,edge+16,z+315)
   box(pre+'Vent_Frame',p,(12,110,85) if alongY else (110,12,85),steel,'Reference_Rework/Ventilation',collision=False)
   for j in range(7):box(pre+'Vent_Louvre_'+str(j),pos(t,edge+24,z+282+j*11),(5,95,4) if alongY else (95,5,4),dark,'Reference_Rework/Ventilation',collision=False)
   pipe_between(pre+'Panel_Feed',pos(t+85,edge+14,z+120),pos(t+85,edge+14,z+424),4,steel,'Reference_Rework/Services')
 # Add small fasteners to major freestanding equipment, using the nearest interior-facing broad surface.
 actors=s.get_all_level_actors();seen=0
 for a in actors:
  n=a.get_actor_label()
  if not isinstance(a,unreal.StaticMeshActor) or not n.startswith('R') or 'Ref_' in n or not any(k in n for k in ['Cabinet_Body','Server_Body','Monitor','Electrical_Panel','Generator_Plinth','Locker_Body']):continue
  p,e=a.get_actor_bounds(False)
  if min(e.x,e.y)<8 or max(e.x,e.y,e.z)>180:continue
  room=n[1:3]
  if room not in regions:continue
  cx=(regions[room][0][0]+regions[room][0][1])/2;cy=(regions[room][0][2]+regions[room][0][3])/2
  if e.x<e.y:
   xx=p.x+(e.x+1.2)*(1 if cx>p.x else -1)
   for u in [-1,1]:
    for v in [-1,1]:box('Ref_Rivet_'+str(seen)+'_'+str(u)+'_'+str(v),(xx,p.y+u*e.y*.8,p.z+v*e.z*.8),(3,3,3),steel,'Reference_Rework/Fasteners',collision=False)
  else:
   yy=p.y+(e.y+1.2)*(1 if cy>p.y else -1)
   for u in [-1,1]:
    for v in [-1,1]:box('Ref_Rivet_'+str(seen)+'_'+str(u)+'_'+str(v),(p.x+u*e.x*.8,yy,p.z+v*e.z*.8),(3,3,3),steel,'Reference_Rework/Fasteners',collision=False)
  seen+=1
 r['fastened_equipment']=seen;r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False);s.clear_actor_selection_set();unreal.EditorLevelLibrary.editor_set_game_view(True)
except Exception:r['error']=traceback.format_exc()
open(R+'reference-room-details.json','w').write(json.dumps(r,indent=2))
