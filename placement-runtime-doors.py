import unreal,json
w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];r=[]
for a in unreal.GameplayStatics.get_all_actors_of_class(w,unreal.Actor):
 if a.get_actor_label() not in ['Facility_Door_Control_Lab','Facility_Door_Workshop_Exit','R15_A_Security_Door']:continue
 comps={c.get_name():c for c in a.get_components_by_class(unreal.StaticMeshComponent)};c=comps['DoorMesh'];r.append({'label':a.get_actor_label(),'door':c.static_mesh.get_path_name(),'frame':comps['DoorFrame'].static_mesh.get_path_name(),'collision':str(c.get_collision_enabled()),'pivot_yaw':c.get_attach_parent().get_editor_property('relative_rotation').yaw})
json.dump({'doors':r,'trace_docs':unreal.SystemLibrary.line_trace_single.__doc__},open('C:/Users/vk285/Documents/New folder/placement-runtime-doors.json','w'),indent=2)
