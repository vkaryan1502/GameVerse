import unreal,json
s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);m=unreal.load_asset('/Game/Maps/Underground_City_Geometry/SM_SM_Facility_Security_Door_Frame');assert m
r=[]
for a in s.get_all_level_actors():
 if a.get_actor_label() not in ['Facility_Door_Control_Lab','Facility_Door_Workshop_Exit','R15_A_Security_Door']:continue
 c=next(c for c in a.get_components_by_class(unreal.StaticMeshComponent) if c.get_name()=='DoorFrame');a.modify();c.modify();c.set_static_mesh(m);c.set_editor_property('override_materials',[]);r.append({'label':a.get_actor_label(),'frame':c.static_mesh.get_path_name()})
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
json.dump(r,open('C:/Users/vk285/Documents/New folder/placement-frame-fixed.json','w'),indent=2)
