import unreal,json,math,traceback
R='C:/Users/vk285/Documents/New folder/';P=json.load(open(R+'prop-upgrade-plan.json'))['plans'];M={m['id']:m for m in json.load(open(R+'free-model-import-manifest.json'))};s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);by={a.get_actor_label():a for a in s.get_all_level_actors()};r={'updated':[]}
try:
 for p in P:
  if p['kind']!='storage' or not any(k in p['key'] for k in ['Server_Rack','Refrigerator']):continue
  a=by[p['key']+'_Interactive'];m=M[p['model']];b=m['ue_bounds']['full'];dims=[b['max'][i]-b['min'][i] for i in range(3)];t=p['dimensions'];sc=[t[1]/dims[0],t[0]/dims[1],t[2]/dims[2]] if m.get('source_front_axis')=='X-' else [t[i]/dims[i] for i in range(3)];ang=float(m['ue_angle'])
  if p.get('angle_limit') is not None:ang=math.copysign(min(abs(ang),p['angle_limit']),ang)
  a.modify()
  for n,v in [('StorageLabel',unreal.Text(p['label'])),('StorageMotion',m['motion']),('StorageAngle',ang),('StorageTravel',float(t[1]*.38))]:a.set_editor_property(n,v)
  cs={c.get_name():c for c in a.get_components_by_class(unreal.SceneComponent)};body=cs['DoorFrame'];leaf=cs['DoorMesh'];pivot=cs['DoorPivot'];point=[m['ue_pivot_cm'][i]*sc[i] for i in range(3)]
  for c in [body,leaf,pivot]:c.modify()
  body.set_static_mesh(unreal.load_asset(m['meshes']['body']));body.set_editor_property('override_materials',[]);body.set_relative_location(unreal.Vector(),False,True);body.set_relative_rotation(unreal.Rotator(),False,True);body.set_relative_scale3d(unreal.Vector(*sc));body.set_collision_profile_name('BlockAll');body.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS)
  pivot.set_relative_location(unreal.Vector(*point),False,True);pivot.set_relative_rotation(unreal.Rotator(),False,True);leaf.set_static_mesh(unreal.load_asset(m['meshes']['moving']));leaf.set_editor_property('override_materials',[]);leaf.set_relative_location(unreal.Vector(*[-v for v in point]),False,True);leaf.set_relative_scale3d(unreal.Vector(*sc));leaf.set_relative_rotation(unreal.Rotator(),False,True);leaf.set_collision_profile_name('BlockAll');leaf.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS)
  if m['motion']==2:pivot.set_relative_location(unreal.Vector(),False,True);leaf.set_relative_location(unreal.Vector(),False,True)
  box=cs['InteractionBox'];box.modify();box.set_relative_location(unreal.Vector(0,0,t[2]/2),False,True);box.set_box_extent(unreal.Vector(t[0]/2+65,t[1]/2+80,t[2]/2+35),True)
  a.set_actor_scale3d(unreal.Vector(1,1,1));a.set_actor_rotation(unreal.Rotator(yaw=p['yaw']+m.get('base_yaw',0)),True);a.set_actor_location(unreal.Vector(*p['position']),False,True);r['updated'].append(a.get_actor_label())
 w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
except Exception:r['error']=traceback.format_exc()
json.dump(r,open(R+'storage-refined.json','w'),indent=2)

