import unreal,json
actors=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
landscapes=[a for a in actors.get_all_level_actors() if isinstance(a,unreal.Landscape)]
assert len(landscapes)==1, len(landscapes)
land=landscapes[0]
land.set_actor_label('Landscape_Underground_Ground')
land.set_folder_path('Underground_City/Landscape')
loc=land.get_actor_location()
land.set_actor_location(unreal.Vector(loc.x,loc.y,-60),False,False)
# The native Landscape has six components and spans 126 x 189 meters.
origin,extent=land.get_actor_bounds(False)
land.set_actor_location(land.get_actor_location()+unreal.Vector(-90-origin.x,60-origin.y,0),False,False)
box=unreal.load_asset('/Game/Maps/Underground_City_Geometry/SM_Playable_Modeling_Box')
collision_count=unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem).get_simple_collision_count(box)
assert collision_count>=1, 'No box collision'
boxes=[a for a in actors.get_all_level_actors() if isinstance(a,unreal.StaticMeshActor) and a.static_mesh_component.static_mesh==box]
assert len(boxes)==200
assert all(a.static_mesh_component.get_collision_enabled()==unreal.CollisionEnabled.QUERY_AND_PHYSICS for a in boxes)
assert all(a.static_mesh_component.get_num_materials()==0 for a in boxes)
unreal.EditorLevelLibrary.set_level_viewport_camera_info(unreal.Vector(-90,60,11900),unreal.Rotator(-90,-90,0))
actors.set_selected_level_actors([])
assert unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
unreal.log('UC_LANDSCAPE_VERIFIED '+json.dumps({'components':len(land.get_components_by_class(unreal.LandscapeComponent)),'extent_cm':[extent.x*2,extent.y*2],'ground_z':-60,'boxes':len(boxes),'collision_shapes':collision_count,'materials_assigned':0}))
