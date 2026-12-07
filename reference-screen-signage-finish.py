import json,traceback,math
R='C:/Users/vk285/Documents/New folder/';r={'created':[],'removed_readout_bars':[]};room='01'
try:
 exec(compile(open(R+'phase8-lib.py').read(),R+'phase8-lib.py','exec'));boxmesh=unreal.load_asset(folder+'SM_Equipment_Bevel_Box')
 for a in s.get_all_level_actors():
  n=a.get_actor_label()
  if isinstance(a,unreal.StaticMeshActor) and n.startswith('R') and any(k in n for k in ['_Data_','_Display_Line_','Monitor_Readout_']):s.destroy_actor(a);r['removed_readout_bars'].append(n);continue
  if isinstance(a,unreal.TextRenderActor) and n.startswith('R') and (n.endswith('_Room_ID') or n in ['R01_North_Header','R02_Entrance_Sign']):
   room=n[1:3];p=a.get_actor_location();rot=a.get_actor_rotation();theta=math.radians(rot.yaw);size=a.text_render.get_editor_property('world_size');width=min(640,max(200,len(str(a.text_render.get_editor_property('text')))*size*.50));box('Ref_Identification_Plaque_'+a.get_name(),(p.x-math.cos(theta)*1.8,p.y-math.sin(theta)*1.8,p.z),(2,width,size*1.8),dark,'Reference_Rework/Identification_Plaques',rot.yaw,False)
 r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
except Exception:r['error']=traceback.format_exc()
open(R+'reference-screen-signage-finish.json','w').write(json.dumps(r,indent=2))
