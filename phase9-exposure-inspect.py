import unreal,json
s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);a=s.spawn_actor_from_class(unreal.PostProcessVolume,unreal.Vector(500,0,700));a.set_actor_label('P9_Facility_Exposure');a.set_folder_path('Underground_City/Facility_Lighting');p,e=a.get_actor_bounds(False);r={'bounds':[p.to_tuple(),e.to_tuple()],'blend_radius':a.blend_radius}
open('C:/Users/vk285/Documents/New folder/phase9-exposure-bounds.json','w').write(json.dumps(r,indent=2))
