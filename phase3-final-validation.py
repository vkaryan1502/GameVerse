import unreal,json,traceback,collections
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();assert w.get_name()=='Underground_city_lvl';actors=s.get_all_level_actors();r['total_actors']=len(actors);r['room01_actors']=len([a for a in actors if a.get_actor_label().startswith('R01_')]);r['room01_groups']=dict(collections.Counter(str(a.get_folder_path()).split('/')[-1] for a in actors if a.get_actor_label().startswith('R01_')))
 before=json.load(open(R+'phase3-preparation.json'))['before'];by={a.get_path_name():a for a in actors};r['missing_original']=[];r['original_transform_changes']=[]
 for b in before:
  a=by.get(b['path'])
  if not a:r['missing_original'].append(b['label']);continue
  actual=list(a.get_actor_location().to_tuple())+[a.get_actor_rotation().pitch,a.get_actor_rotation().yaw,a.get_actor_rotation().roll]+list(a.get_actor_scale3d().to_tuple());expected=b['location']+b['rotation']+b['scale']
  if any(abs(x-y)>.001 for x,y in zip(actual,expected)):r['original_transform_changes'].append(b['label'])
 assert not r['missing_original'] and not r['original_transform_changes']
 nav=next(a for a in actors if isinstance(a,unreal.RecastNavMesh));r['navigation_building']=unreal.NavigationSystemV1.is_navigation_being_built(w);r['routes']=[]
 for a in actors:
  if a.get_actor_label().startswith('Floor_'):
   p,e=a.get_actor_bounds(False);end=unreal.Vector(p.x,p.y,p.z+e.z+10)
   if a.get_actor_label()=='Floor_Left_Middle_Chamber':end.x-=400
   if a.get_actor_label()=='Floor_Lower_Central_Chamber':end.x+=400
   path=unreal.NavigationSystemV1.find_path_to_location_synchronously(w,unreal.Vector(-1500,-6000,730),end,nav);r['routes'].append({'floor':a.get_actor_label(),'valid':path.is_valid(),'partial':path.is_partial()})
 assert all(t['valid'] and not t['partial'] for t in r['routes'])
 r['material_compilation']={}
 for name in ['M_Lab_Equipment_Charcoal','M_Lab_Brushed_Alloy','M_Lab_Status_Cyan','M_Lab_Light_Diffuser','M_Lab_Emergency_Red','M_Lab_Safety_Yellow','M_Lab_Document_Paper','M_R01_Aged_Concrete']:
  m=unreal.load_asset('/Game/Maps/Underground_City_Geometry/'+name);r['material_compilation'][name]=list(unreal.MaterialEditingLibrary.recompile_material(m));assert not r['material_compilation'][name];unreal.EditorAssetLibrary.save_loaded_asset(m)
 r['new_mesh_bounds_errors']=[]
 for a in actors:
  if a.get_actor_label().startswith('R01_') and isinstance(a,unreal.StaticMeshActor):
   p,e=a.get_actor_bounds(False)
   if p.z-e.z<719 or p.z+e.z>1221:r['new_mesh_bounds_errors'].append(a.get_actor_label())
 assert not r['new_mesh_bounds_errors']
 r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],True);r['dirty_maps']=[p.get_path_name() for p in unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()]
 unreal.EditorLevelLibrary.set_level_viewport_camera_info(unreal.Vector(-1530,-6760,910),unreal.Rotator(pitch=-2,yaw=90,roll=0));s.clear_actor_selection_set()
except Exception:r['error']=traceback.format_exc()
open(R+'phase3-final-validation.json','w').write(json.dumps(r,indent=2))
