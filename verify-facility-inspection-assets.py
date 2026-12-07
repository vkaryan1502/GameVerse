import unreal,json,traceback
ROOT='C:/Users/vk285/Documents/New folder/'
r={'meshes':{},'materials':{},'plugin_content':{}}
try:
 w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
 r['levels_api_available']=hasattr(unreal.EditorLevelUtils,'get_levels')
 if r['levels_api_available']:r['loaded_levels']=[a.get_path_name() for a in unreal.EditorLevelUtils.get_levels(w)]
 r['dirty_maps_api_available']=hasattr(unreal.EditorLoadingAndSavingUtils,'get_dirty_map_packages')
 if r['dirty_maps_api_available']:r['dirty_maps']=[a.get_path_name() for a in unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()]
 r['streaming_query']={}
 try:r['streaming_query']['levels']=[x.get_path_name() for x in w.get_editor_property('streaming_levels')]
 except Exception:r['streaming_query']['property']='Not exposed through Python property access'
 sme=unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem)
 for folder,names in [('Props',['SM_Chair','SM_Shelf','SM_Door','SM_DoorFrame','SM_Lamp_Ceiling','SM_Lamp_Wall','SM_PillarFrame','SM_GlassWindow']),('Shapes',['Shape_Cube','Shape_Cylinder','Shape_Torus','Shape_Pipe','Shape_Pipe_90','Shape_Pipe_180']),('Architecture',['Floor_400x400','Wall_Door_400x400','Pillar_50x500'])]:
  for name in names:
   path='/Game/StarterContent/'+folder+'/'+name;m=unreal.load_asset(path)
   if not m:r['meshes'][path]={'loaded':False};continue
   b=m.get_bounds();r['meshes'][path]={'loaded':True,'bounds_size':(b.box_extent*2).to_tuple(),'collision_shapes':sme.get_simple_collision_count(m),'materials':[x.material_interface.get_path_name() if x.material_interface else None for x in m.get_editor_property('static_materials')]}
 for name in ['M_Concrete_Poured','M_Concrete_Panels','M_Concrete_Grime','M_Concrete_Tiles','M_Metal_Steel','M_Metal_Rust','M_Glass','M_Water_Lake']:
  path='/Game/StarterContent/Materials/'+name;m=unreal.load_asset(path);r['materials'][path]={'loaded':m is not None,'class':m.get_class().get_name() if m else None}
 r['supported_viewport_api']={'set':hasattr(unreal.EditorLevelLibrary,'set_level_viewport_camera_info'),'get':hasattr(unreal.EditorLevelLibrary,'get_level_viewport_camera_info')}
except Exception:r['error']=traceback.format_exc()
open(ROOT+'underground-facility-phase1-asset-verification.json','w').write(json.dumps(r,indent=2))
