import unreal,json,math,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder');sub=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);actors=list(sub.get_all_level_actors());changes=[]
desk=unreal.load_asset('/Game/Art/PolyHaven/metal_office_desk/SM_metal_office_desk')
for a in actors:
 if a.get_actor_label().endswith('_Desk') and isinstance(a,unreal.StaticMeshActor) and desk:
  o,e,r=unreal.SystemLibrary.get_component_bounds(a.static_mesh_component);yaw=a.get_actor_rotation().yaw-90;b=desk.get_bounds();s=85/(b.box_extent.z*2);v=b.origin*s;t=math.radians(yaw);offset=unreal.Vector(v.x*math.cos(t)-v.y*math.sin(t),v.x*math.sin(t)+v.y*math.cos(t),(b.origin.z-b.box_extent.z)*s)
  a.static_mesh_component.set_static_mesh(desk);a.set_actor_rotation(unreal.Rotator(yaw=yaw),True);a.set_actor_scale3d(unreal.Vector(s,s,s));a.set_actor_location(unreal.Vector(o.x,o.y,240)-offset,False,True);changes.append(a.get_actor_label())
 if a.get_actor_label()=='Wall_Crown_1000':a.set_is_temporarily_hidden_in_editor(True)
# Add small laboratory equipment reused from the current project.
assets=[('/Game/Art/PolyHaven/metal_toolbox/SM_metal_toolbox',45),('/Game/Art/PolyHaven/multi_cleaner_bottle/SM_multi_cleaner_bottle',24)]
for i,(x,y) in enumerate([(-850,-310),(850,-310),(-850,390),(850,390),(-620,-550),(620,-550)]):
 path,h=assets[i%2];m=unreal.load_asset(path)
 if not m:continue
 b=m.get_bounds();s=h/(b.box_extent.z*2);a=sub.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(x-b.origin.x*s,y-b.origin.y*s,325-(b.origin.z-b.box_extent.z)*s));a.static_mesh_component.set_static_mesh(m);a.set_actor_scale3d(unreal.Vector(s,s,s));a.set_actor_label('Research_Equipment');a.set_folder_path('Equipment');a.static_mesh_component.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();saved=unreal.EditorLoadingAndSavingUtils.save_map(world,'/Game/Maps/LVL_Z13_ContainmentHall');unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/LVL_Z13_ContainmentHall')
open(str(R/'z13-polish-result.json'),'w').write(json.dumps({'metal_desks':len(changes),'saved_and_reopened':saved}))
