import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={'moved':[]}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);aa=s.get_all_level_actors();by={a.get_actor_label():a for a in aa};top=by['R06_Ref_East_Console_Worktop'];p=top.get_actor_location();p.y=1140;top.set_actor_location(p,False,False);sc=top.get_actor_scale3d();sc.y=3.2;top.set_actor_scale3d(sc)
 b=s.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(-1450,1870,452));b.set_actor_label('R06_Ref_East_Console_South_Worktop');b.set_folder_path(top.get_folder_path());b.static_mesh_component.set_static_mesh(top.static_mesh_component.static_mesh);b.static_mesh_component.set_material(0,top.static_mesh_component.get_material(0));b.set_actor_scale3d(sc)
 for a in aa:
  n=a.get_actor_label();p=a.get_actor_location();target=None
  if n=='R06_Ref_East_Console_Pedestal_1280':target=1050
  elif n=='R06_Ref_East_Console_Pedestal_1720':target=1230
  elif n.startswith(('R06_Ref_East_Monitor_Stand_','R06_Ref_East_Monitor_','R06_Ref_East_Screen_','R06_Ref_East_Keyboard_')):target=[1050,1230,1870][int(n[-1])]
  elif n.startswith('R06_Ref_East_Operator_Chair_'):target=1140 if n.endswith('1340') else 1870
  if target is not None:p.y=target;a.set_actor_location(p,False,False);r['moved'].append(n)
 source=by['R06_Ref_East_Console_Pedestal_1280']
 for y in [1780,1960]:
  a=s.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(-1450,y,403));a.set_actor_label('R06_Ref_South_Console_Pedestal_'+str(y));a.set_folder_path(source.get_folder_path());a.static_mesh_component.set_static_mesh(source.static_mesh_component.static_mesh);a.static_mesh_component.set_material(0,source.static_mesh_component.get_material(0));a.set_actor_scale3d(source.get_actor_scale3d())
 w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();unreal.SystemLibrary.execute_console_command(w,'RebuildNavigation');r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
except Exception:r['error']=traceback.format_exc()
open(R+'reference-console-clearance-fix.json','w').write(json.dumps(r,indent=2))
