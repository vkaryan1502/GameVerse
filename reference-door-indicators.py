import unreal,json
s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);mesh=unreal.load_asset('/Game/Maps/Underground_City_Geometry/SM_Equipment_Bevel_Box');r=[]
for a in s.get_all_level_actors():
 if a.get_name().startswith('BP_Door_C_'):
  for c in a.get_components_by_class(unreal.StaticMeshComponent):
   if c.get_name().strip()=='DoorIndicatorMesh':c.set_static_mesh(mesh);c.set_relative_scale3d(unreal.Vector(.12,.50,.12));r.append(a.get_actor_label())
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();unreal.SystemLibrary.execute_console_command(w,'RebuildNavigation');unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False);open('C:/Users/vk285/Documents/New folder/reference-door-indicators.json','w').write(json.dumps(r,indent=2))
