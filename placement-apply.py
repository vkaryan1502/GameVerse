import unreal,json,math,traceback
R='C:/Users/vk285/Documents/New folder/';r={'moved':[],'doors':[]}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();by={a.get_actor_label():a for a in s.get_all_level_actors()};plan=json.load(open(R+'placement-plan.json'));assert not plan['unresolved']
 for g in plan['plans']:
  angle=g.get('rotate',{}).get('yaw',0);pivot=g.get('rotate',{}).get('pivot',[0,0,0]);ca=math.cos(math.radians(angle));sa=math.sin(math.radians(angle));d=g['delta']
  for n in g['names']:
   a=by[n];p=a.get_actor_location();q=[pivot[0]+ca*(p.x-pivot[0])-sa*(p.y-pivot[1])+d[0],pivot[1]+sa*(p.x-pivot[0])+ca*(p.y-pivot[1])+d[1],p.z+d[2]]
   a.modify();a.set_actor_location(unreal.Vector(*q),False,True)
   if angle:
    rot=a.get_actor_rotation();rot.yaw+=angle;a.set_actor_rotation(rot,True)
   r['moved'].append(n)
 folder='/Game/Maps/Underground_City_Geometry/';cube=unreal.load_asset(folder+'SM_Equipment_Bevel_Box');dark=unreal.load_asset(folder+'M_Lab_Equipment_Charcoal');steel=unreal.load_asset(folder+'M_Lab_Brushed_Alloy')
 def merged(name,parts):
  asset=unreal.load_asset(folder+name)
  if asset:return asset
  sources=[]
  for pos,size,mat in parts:
   a=s.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(*pos));a.static_mesh_component.set_static_mesh(cube);a.static_mesh_component.set_material(0,mat);a.set_actor_scale3d(unreal.Vector(*(v/100 for v in size)));sources.append(a)
  o=unreal.MergeStaticMeshActorsOptions();o.base_package_name=folder+name;o.destroy_source_actors=True;settings=o.mesh_merging_settings;settings.merge_physics_data=True;o.mesh_merging_settings=settings;a=unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem).merge_static_mesh_actors(sources,o);assert a;asset=a.static_mesh_component.static_mesh;assert a.get_actor_location().length()<.1;s.destroy_actor(a);unreal.EditorAssetLibrary.save_loaded_asset(asset);return asset
 parts=[((0,0,0),(.01,.01,.01),dark),((0,-45,100),(6,90,200),dark)]
 for x in [-3.4,3.4]:
  parts.extend([((x,-45,127),(1.2,76,130),steel),((x,-45,25),(1.2,76,32),steel),((x,-45,127),(1.5,66,118),dark)])
  parts.extend([((x*1.7,-75,105),(5,5,26),steel),((x*2.3,-71,110),(3,14,4),steel)])
 for z in [30,100,170]:parts.append(((0,-2,z),(10,5,16),steel))
 door=merged('SM_Facility_Solid_Security_Door',parts)
 frame=merged('SM_Facility_Security_Door_Frame',[((0,0,0),(.01,.01,.01),dark),((0,-48,100),(12,6,200),steel),((0,48,100),(12,6,200),steel),((0,0,203),(12,102,6),steel)])
 for a in s.get_all_level_actors():
  if not a.get_name().startswith('BP_Door_C_'):continue
  comps={c.get_name():c for c in a.get_components_by_class(unreal.StaticMeshComponent)};c=comps.get('DoorMesh')
  if not c or not c.static_mesh or c.static_mesh.get_path_name()!='/Game/StarterContent/Props/SM_Door.SM_Door':continue
  a.modify();c.set_static_mesh(door);c.set_editor_property('override_materials',[]);comps['DoorFrame'].set_static_mesh(frame);comps['DoorFrame'].set_editor_property('override_materials',[]);r['doors'].append(a.get_actor_label())
 r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False);unreal.EditorLevelLibrary.editor_set_game_view(True);s.clear_actor_selection_set()
except Exception:r['error']=traceback.format_exc()
json.dump(r,open(R+'placement-applied.json','w'),indent=2)
