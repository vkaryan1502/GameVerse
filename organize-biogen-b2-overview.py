import json,pathlib,time,traceback,unreal as u
root=pathlib.Path('C:/Users/vk285/Documents/New folder')
editor=u.get_editor_subsystem(u.UnrealEditorSubsystem)
levels=u.get_editor_subsystem(u.LevelEditorSubsystem)
sub=u.get_editor_subsystem(u.EditorActorSubsystem)
assert levels.load_level('/Game/Maps/LVL_ResearchFacility')
world=editor.get_editor_world()
assert world.get_path_name().startswith('/Game/Maps/LVL_ResearchFacility.')
actors=sub.get_all_level_actors()
roomdata=json.loads((root/'Biogen_B2_layout.json').read_text())
labels={a.get_actor_label() for a in actors}
assert all(name+' floor' in labels for name,*_ in roomdata['rooms'] if name!='02 Reception')
roof=[a for a in actors if a.get_actor_label().lower().endswith((' roof',' upper bulkhead')) or a.get_actor_label().lower().startswith(('ceiling panel','connector ceiling','overhead crossbeam','ceiling luminaire','connector luminaire','overhead ventilation'))]
for a in roof:
 a.set_folder_path('B2 Overhead Geometry')
pos=u.Vector(-175,3450,14500)
rot=u.Rotator(pitch=-90,yaw=90)
editor.set_level_viewport_camera_info(pos,rot)
assert levels.save_current_level()

(root/'Biogen_B2_overview_status.json').write_text(json.dumps({'room_footprints':len(roomdata['rooms']),'actors':len(actors),'roof_folder_count':len(roof),'map':world.get_path_name()},indent=2))

