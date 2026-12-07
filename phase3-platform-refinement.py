import unreal,json,math,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();actors=s.get_all_level_actors()
 rim=next(a for a in actors if a.get_actor_label()=='R01_Research_Dais_Rim');s.destroy_actor(rim)
 mesh=unreal.load_asset('/Game/Maps/Underground_City_Geometry/SM_Playable_Modeling_Box');steel=unreal.load_asset('/Game/Maps/Underground_City_Geometry/M_Lab_Brushed_Alloy')
 for i in range(32):
  a=i*math.pi/16;b=s.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(-1530+562*math.cos(a),-5200+562*math.sin(a),734),unreal.Rotator(yaw=i*11.25));b.set_actor_label('R01_Dais_Edge_Segment_'+str(i));b.set_folder_path('Underground_City/Room_01/Central_Platform');b.static_mesh_component.set_static_mesh(mesh);b.set_actor_scale3d(unreal.Vector(.24,1.12,.04));b.static_mesh_component.set_material(0,steel);b.set_actor_enable_collision(False)
 unreal.SystemLibrary.execute_console_command(w,'RebuildNavigation')
except Exception:r['error']=traceback.format_exc()
open(R+'phase3-platform-refinement.json','w').write(json.dumps(r,indent=2))
