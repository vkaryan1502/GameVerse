import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();a=next(a for a in s.get_all_level_actors() if a.get_actor_label()=='R15_A_Security_Door');r['door_path']=a.get_path_name();r['locked']=a.get_editor_property('bIsLocked')
 for c in a.get_components_by_class(unreal.StaticMeshComponent):
  if c.get_name()=='DoorMesh':
   for i in range(max(1,c.get_num_materials())):c.set_material(i,unreal.load_asset('/Game/Maps/Underground_City_Geometry/M_Lab_Brushed_Alloy'))
   r['door_materials']=[str(c.get_material(i)) for i in range(c.get_num_materials())]
 unreal.SystemLibrary.execute_console_command(w,'RebuildNavigation')
except Exception:r['error']=traceback.format_exc()
open(R+'phase7-door-verification.json','w').write(json.dumps(r,indent=2))
