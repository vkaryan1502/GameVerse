import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
 cls=unreal.load_class(None,'/Game/Blueprints/Doors/BP_Door.BP_Door_C');metal=unreal.load_asset('/Game/StarterContent/Materials/M_Metal_Steel');wall=unreal.load_asset('/Game/Maps/Underground_City_Geometry/M_Facility_Wall_WorldScale');mesh=unreal.load_asset('/Game/Maps/Underground_City_Geometry/SM_Playable_Modeling_Box')
 before=list(s.get_all_level_actors());r['doors']=[]
 for name,x,y,z in [('Control_Lab',-1380,1500,360),('Workshop_Exit',1110,6930,0)]:
  a=next((a for a in before if a.get_actor_label()=='Facility_Door_'+name),None)
  if not a:a=s.spawn_actor_from_class(cls,unreal.Vector(x,y,z))
  a.set_actor_label('Facility_Door_'+name);a.set_folder_path('Underground_City/Architecture/Doors');a.set_actor_location(unreal.Vector(x,y,z),False,False);a.set_actor_rotation(unreal.Rotator(),False);a.set_editor_property('bIsLocked',False)
  for c in a.get_components_by_class(unreal.SceneComponent):
   n=c.get_name().strip()
   if n=='DoorFrame':c.set_relative_location(unreal.Vector(),False,False);c.set_relative_scale3d(unreal.Vector(1.5,8/3,1.4));c.set_material(0,metal)
   if n=='DoorPivot':c.set_relative_location(unreal.Vector(0,120,0),False,False)
   if n=='DoorMesh':c.set_relative_location(unreal.Vector(),False,False);c.set_relative_scale3d(unreal.Vector(1.5,8/3,1.4));c.set_material(0,metal)
   if n=='InteractionBox':c.set_relative_location(unreal.Vector(0,0,140),False,False);c.set_box_extent(unreal.Vector(160,190,160),True)
   if n in ['DoorIndicatorMesh','DoorIndicatorLight']:c.set_relative_location(unreal.Vector(24,0,320),False,False)
  r['doors'].append({'label':a.get_actor_label(),'path':a.get_path_name(),'locked':a.get_editor_property('bIsLocked')})
 for a in before:
  if a.get_actor_label().startswith('Facility_Frame_'):s.destroy_actor(a)
  elif isinstance(a,unreal.StaticMeshActor) and '/Ceilings' in str(a.get_folder_path()):a.static_mesh_component.set_material(0,wall)
 r['supports']=0
 roomnames=['Floor_Upper_Main','Floor_Upper_Right_Annex','Floor_Central_Hall','Floor_Left_Middle_Chamber','Floor_Right_Main_Chamber','Floor_Right_Upper_Chamber','Floor_Right_Upper_Nook','Floor_Sleeping_Main','Floor_Lower_Right_North','Floor_Lower_Right_South','Floor_Lower_West_Chamber','Floor_Lower_Central_Chamber']
 for a in before:
  if a.get_actor_label() in roomnames:
   p,e=a.get_actor_bounds(False);z=p.z+e.z
   for ix in [-1,1]:
    for iy in [-1,1]:
     b=s.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(p.x+ix*(e.x-12),p.y+iy*(e.y-12),z+250));b.set_actor_label('Facility_Corner_'+a.get_actor_label()+'_'+str(ix)+'_'+str(iy));b.set_folder_path('Underground_City/Architecture/Structural_Supports');b.static_mesh_component.set_static_mesh(mesh);b.set_actor_scale3d(unreal.Vector(.24,.24,5));b.static_mesh_component.set_material(0,metal);r['supports']+=1
 unreal.SystemLibrary.execute_console_command(w,'RebuildNavigation')
 unreal.EditorLevelLibrary.set_level_viewport_camera_info(unreal.Vector(-2200,1500,560),unreal.Rotator(pitch=0,yaw=0,roll=0))
except Exception:r['error']=traceback.format_exc()
open(R+'phase2-doors-supports.json','w').write(json.dumps(r,indent=2))
