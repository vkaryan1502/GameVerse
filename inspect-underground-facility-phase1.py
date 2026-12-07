import unreal,json,collections,traceback
from editor_toolset.toolsets.object import ObjectTools as OT
ROOT='C:/Users/vk285/Documents/New folder/'
r={'phase':'inspection only','actors':[],'assets':{},'api':{}}
def props(obj,names):return json.loads(OT.get_properties(obj,names))
try:
 world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();assert world.get_name()=='Underground_city_lvl',world.get_path_name()
 r['world']=world.get_path_name();r['engine_version']=unreal.SystemLibrary.get_engine_version();r['actors_before']=len(unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors())
 schema=json.loads(OT.list_properties(world));keys=[k for k in schema if any(s in k.lower() for s in ['partition','streaming','persistent','currentlevel'])];r['world_structure']=props(world,keys)
 ws=unreal.GameplayStatics.get_all_actors_of_class(world,unreal.WorldSettings)[0];schema=json.loads(OT.list_properties(ws));keys=[k for k in schema if any(s in k.lower() for s in ['partition','streaming','gamemode','killz','navigation'])];r['world_settings']=props(ws,keys)
 try:r['world_dirty']=world.get_outermost().is_dirty()
 except Exception:r['world_dirty']='Package dirty query not exposed'
 r['editor_api']={name:hasattr(unreal.EditorLevelLibrary,name) for name in ['get_level_viewport_camera_info','set_level_viewport_camera_info']}
 if r['editor_api']['get_level_viewport_camera_info']:
  cam=unreal.EditorLevelLibrary.get_level_viewport_camera_info();r['editor_camera']=[cam[0].to_tuple(),[cam[1].pitch,cam[1].yaw,cam[1].roll]] if cam else None
 meshes=set();materials=set();counts=collections.Counter();folders=collections.Counter();sme=unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem);r['api']['get_simple_collision_count']=hasattr(sme,'get_simple_collision_count')
 for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():
  label=a.get_actor_label();cl=a.get_class().get_path_name();folder=str(a.get_folder_path());counts[cl]+=1;folders[folder]+=1
  o,e=a.get_actor_bounds(False);d={'path':a.get_path_name(),'label':label,'class':cl,'folder':folder,'location':a.get_actor_location().to_tuple(),'rotation':[a.get_actor_rotation().pitch,a.get_actor_rotation().yaw,a.get_actor_rotation().roll],'scale':a.get_actor_scale3d().to_tuple(),'bounds_center':o.to_tuple(),'bounds_size':(e*2).to_tuple()}
  if isinstance(a,unreal.StaticMeshActor):
   c=a.static_mesh_component;m=c.get_editor_property('static_mesh');d['mesh']=m.get_path_name() if m else None;d['collision']=str(c.get_collision_enabled());d['materials']=[c.get_material(i).get_path_name() if c.get_material(i) else None for i in range(c.get_num_materials())]
   if m:meshes.add(m.get_path_name())
   materials.update(x for x in d['materials'] if x)
  if isinstance(a,unreal.Light):
   c=a.get_component_by_class(unreal.LightComponent);d['lighting']=props(c,['intensity','lightColor','castShadows','mobility'])
   if isinstance(c,unreal.LocalLightComponent):d['lighting'].update(props(c,['attenuationRadius']))
  if isinstance(a,unreal.LandscapeProxy):d['landscape_components']=len(a.get_components_by_class(unreal.LandscapeComponent));d['landscape_material']=str(a.get_editor_property('landscape_material'))
  r['actors'].append(d)
 r['actor_count']=len(r['actors']);r['classes']=dict(counts);r['folders']=dict(folders);r['assigned_materials']=sorted(materials)
 for path in sorted(meshes):
  m=unreal.load_asset(path);b=m.get_bounds();d={'loaded':m is not None,'class':m.get_class().get_name(),'bounds_origin':b.origin.to_tuple(),'bounds_size':(b.box_extent*2).to_tuple()}
  if r['api']['get_simple_collision_count']:d['simple_collisions']=sme.get_simple_collision_count(m)
  r['assets'][path]=d
 r['actors_after']=len(unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors())
except Exception:r['error']=traceback.format_exc()
open(ROOT+'underground-facility-phase1-inspection.json','w').write(json.dumps(r,indent=2))
