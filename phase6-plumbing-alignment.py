import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={'corrected':[]}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
 for a in s.get_all_level_actors():
  n=a.get_actor_label()
  if n=='R11_Ceiling_Water_Main' or n.startswith('R11_Shower_Arm_') or n.startswith('R11_Shower_Valve_'):
   a.set_actor_rotation(unreal.Rotator(pitch=-90,yaw=90),False);r['corrected'].append(n)
  elif n.startswith('R11_Tap_Spout_'):
   a.set_actor_rotation(unreal.Rotator(pitch=-90 if n.endswith('0') else -103,yaw=-90),False);r['corrected'].append(n)
  elif n=='R12_Wash_Tap_Spout':
   a.set_actor_rotation(unreal.Rotator(pitch=-90),False);r['corrected'].append(n)
 bounds={'R09_':(2910,4170,4050,5010,0),'R10_':(-3180,-1500,3000,5280,0),'R11_':(2910,4170,5370,6630,0),'R12_':(-2820,-960,6000,7260,180)}
 r['bounds_errors']=[]
 for a in s.get_all_level_actors():
  n=a.get_actor_label();spec=bounds.get(n[:4])
  if spec and isinstance(a,unreal.StaticMeshActor):
   p,e=a.get_actor_bounds(False);x0,x1,y0,y1,z=spec
   if p.x-e.x<x0-1 or p.x+e.x>x1+1 or p.y-e.y<y0-1 or p.y+e.y>y1+1 or p.z-e.z<z-1 or p.z+e.z>z+501:r['bounds_errors'].append({'name':n,'min':(p-e).to_tuple(),'max':(p+e).to_tuple()})
 assert not r['bounds_errors']
 unreal.SystemLibrary.execute_console_command(w,'RebuildNavigation')
except Exception:r['error']=traceback.format_exc()
open(R+'phase6-plumbing-alignment.json','w').write(json.dumps(r,indent=2))
