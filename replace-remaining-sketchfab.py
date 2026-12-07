import unreal,json,pathlib,math,traceback
R=pathlib.Path('C:/Users/vk285/Documents/New folder');out={'parts':[],'replaced':[]};sub=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);actors=list(sub.get_all_level_actors());by={a.get_actor_label():a for a in actors}
def parts(name,moving_ids):
 source=unreal.load_asset('/Game/SketchFab/'+name+'/StaticMeshes/'+name);result=[]
 for kind in ['Body','Moving']:
  path='/Game/SketchFab/'+name+'/StaticMeshes/SM_'+name+'_'+kind;m=unreal.load_asset(path)
  if not m:
   d=unreal.DynamicMesh();unreal.GeometryScript_AssetUtils.copy_mesh_from_static_mesh_v2(source,d,unreal.GeometryScriptCopyMeshFromAssetOptions(),unreal.GeometryScriptMeshReadLOD(),False)
   for i in range(len(source.static_materials)):
    if (i in moving_ids)!=(kind=='Moving'):unreal.GeometryScript_Materials.delete_triangles_by_material_id(d,i)
   opts=unreal.GeometryScriptCreateNewStaticMeshAssetOptions();opts.enable_collision=True;opts.collision_mode=unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE
   m,status=unreal.GeometryScript_NewAssetUtils.create_new_static_mesh_asset_from_mesh(d,path,opts)
   assert m,str(status)
   m.set_editor_property('static_materials',source.static_materials);unreal.EditorAssetLibrary.save_loaded_asset(m,False)
  result.append(m);out['parts'].append(m.get_path_name())
 return source,result
def rotate(v,yaw):
 t=math.radians(yaw);return unreal.Vector(v.x*math.cos(t)-v.y*math.sin(t),v.x*math.sin(t)+v.y*math.cos(t),v.z)
def configure(a,source,meshes,width,depth,height,source_width_axis='x',yaw_offset=0):
 cs={c.get_name():c for c in a.get_components_by_class(unreal.SceneComponent)};body=cs['DoorFrame'];leaf=cs['DoorMesh'];pivot=cs['DoorPivot'];a.modify()
 oldo,olde,_=unreal.SystemLibrary.get_component_bounds(body);floor=oldo.z-olde.z;yaw=a.get_actor_rotation().yaw+yaw_offset
 b=source.get_bounds();dims=b.box_extent*2
 sc=unreal.Vector(width/dims.x,depth/dims.y,height/dims.z) if source_width_axis=='x' else unreal.Vector(depth/dims.x,width/dims.y,height/dims.z)
 if source_width_axis=='y':yaw+=90
 # Keep the footprint center and floor fixed; imported pivots differ substantially.
 center=unreal.Vector(oldo.x,oldo.y,floor+height/2);offset=rotate(unreal.Vector(b.origin.x*sc.x,b.origin.y*sc.y,b.origin.z*sc.z),yaw);origin=center-offset
 pivot.modify();pivot.set_relative_location(unreal.Vector(),False,True);pivot.set_relative_rotation(unreal.Rotator(),False,True)
 for c,m in [(body,meshes[0]),(leaf,meshes[1])]:
  c.modify();c.set_static_mesh(m);c.set_editor_property('override_materials',[]);c.set_world_rotation(unreal.Rotator(yaw=yaw),False,True);c.set_world_scale3d(sc);c.set_world_location(origin,False,True);c.set_collision_profile_name('BlockAll');c.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS)
 out['replaced'].append({'actor':a.get_actor_label(),'class':a.get_class().get_path_name(),'width':width,'depth':depth,'height':height})
try:
 assert 'Underground_city_lvl' in unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world().get_path_name()
 cabinet,cp=parts('game_model_of_almira',[2]);desk,dp=parts('computer_table',[1]);gate,gp=parts('electric_door_electric_door_key_14mb',[2])
 plans=json.loads((R/'prop-upgrade-plan.json').read_text())['plans']
 for p in plans:
  a=by.get(p['key']+'_Interactive')
  if not a:continue
  if p['model']=='utility_box_01' and 'Electrical' not in p['key']:
   configure(a,cabinet,cp,*p['dimensions']);a.set_editor_property('StorageMotion',0);a.set_editor_property('StorageAngle',85.0)
  elif p['model']=='metal_office_desk':
   prefix=p['key'].replace('_Worktop','');monitors=[x for x in actors if x.get_actor_label().startswith(prefix) and '_Monitor' in x.get_actor_label() and '_Stand' not in x.get_actor_label()]
   if monitors:configure(a,desk,dp,*p['dimensions'],source_width_axis='y');a.set_editor_property('StorageMotion',2);a.set_editor_property('StorageTravel',25.0)
 a=by['R18_Lower_Exit_Gate'];configure(a,gate,gp,320,22,320,source_width_axis='y')
 world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();out['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([world.get_outermost()],False)
except Exception:out['error']=traceback.format_exc()
(R/'replace-remaining-result.json').write_text(json.dumps(out,indent=2))
