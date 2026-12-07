import unreal,json,traceback,math,collections
R='C:/Users/vk285/Documents/New folder/';plans=json.load(open(R+'prop-upgrade-plan.json'))['plans'];models={m['id']:m for m in json.load(open(R+'free-model-import-manifest.json'))};s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();by={a.get_actor_label():a for a in s.get_all_level_actors()};storage=unreal.load_class(None,'/Game/Blueprints/Interactables/BP_InteractiveStorage.BP_InteractiveStorage_C');r={'created':[],'removed':[],'errors':[],'complete':False}
def V(v):return unreal.Vector(*v)
def scales(p,m):
 b=m['ue_bounds']['full'];dims=[b['max'][i]-b['min'][i] for i in range(3)];t=p['dimensions'];return [t[1]/dims[0],t[0]/dims[1],t[2]/dims[2]] if m.get('source_front_axis')=='X-' else [t[i]/dims[i] for i in range(3)]
def save_progress():json.dump(r,open(R+'prop-upgrade-applied.json','w'),indent=2)
try:
 assert storage and len(plans)>250
 for i,p in enumerate(plans):
  key=p['key'];m=models[p['model']];original=[by[n] for n in p['sources'] if n in by];assert original,key;label=key+('_Interactive' if p['kind']=='storage' else '_PH');a=s.spawn_actor_from_class(storage if p['kind']=='storage' else unreal.StaticMeshActor,unreal.Vector());assert a,key;a.set_actor_label(label);a.set_folder_path(original[0].get_folder_path());a.modify();sc=scales(p,m);yaw=p['yaw']+m.get('base_yaw',0);rot=unreal.Rotator(yaw=yaw);pos=list(p['position'])
  if p['kind']=='storage':
   assert 'body' in m['meshes'] and 'moving' in m['meshes'],p['model'];motion=m['motion'];angle=float(m['ue_angle'])
   if p.get('angle_limit') is not None:angle=math.copysign(min(abs(angle),p['angle_limit']),angle)
   for name,value in [('StorageLabel',unreal.Text(p['label'])),('StorageMotion',motion),('StorageAngle',angle),('StorageTravel',float(p['dimensions'][1]*.38))]:a.set_editor_property(name,value)
   a.set_editor_property('bIsLocked',False);a.set_editor_property('tags',[unreal.Name('InteractiveStorage')]);cs={c.get_name():c for c in a.get_components_by_class(unreal.SceneComponent)}
   body=cs['DoorFrame'];leaf=cs['DoorMesh'];pivot=cs['DoorPivot']
   for c in [body,leaf,pivot]:c.modify()
   body.set_static_mesh(unreal.load_asset(m['meshes']['body']));body.set_editor_property('override_materials',[]);body.set_relative_location(unreal.Vector(),False,True);body.set_relative_rotation(unreal.Rotator(),False,True);body.set_relative_scale3d(V(sc));body.set_collision_profile_name('BlockAll');body.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS)
   point=[m['ue_pivot_cm'][j]*sc[j] for j in range(3)];pivot.set_relative_location(V(point),False,True);pivot.set_relative_rotation(unreal.Rotator(),False,True);pivot.set_relative_scale3d(unreal.Vector(1,1,1));leaf.set_static_mesh(unreal.load_asset(m['meshes']['moving']));leaf.set_editor_property('override_materials',[]);leaf.set_relative_location(V([-v for v in point]),False,True);leaf.set_relative_scale3d(V(sc));leaf.set_relative_rotation(unreal.Rotator(),False,True);leaf.set_collision_profile_name('BlockAll');leaf.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS)
   # Sliding drawers use the origin as their travel reference.
   if motion==2:pivot.set_relative_location(unreal.Vector(),False,True);leaf.set_relative_location(unreal.Vector(),False,True)
   box=cs['InteractionBox'];box.modify();box.set_relative_scale3d(unreal.Vector(1,1,1));box.set_relative_location(unreal.Vector(0,0,p['dimensions'][2]/2),False,True);box.set_box_extent(unreal.Vector(p['dimensions'][0]/2+65,p['dimensions'][1]/2+80,p['dimensions'][2]/2+35),True)
   for c in a.get_components_by_class(unreal.StaticMeshComponent):
    if c not in [body,leaf]:c.modify();c.set_visibility(False);c.set_hidden_in_game(True);c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
   for c in a.get_components_by_class(unreal.LightComponent):c.modify();c.set_visibility(False);c.set_intensity(0)
  else:
   mesh=unreal.load_asset(m['meshes']['full']);c=a.static_mesh_component;c.set_static_mesh(mesh);c.set_editor_property('override_materials',[]);b=m['ue_bounds']['full'];dim=[b['max'][j]-b['min'][j] for j in range(3)];target=p['dimensions'];sc=[target[j]/dim[j] for j in range(3)]
   if p.get('book_rotate'):sc=[target[1]/dim[0],target[0]/dim[1],target[2]/dim[2]];rot.yaw+=90
   if p.get('align_long_axis'):
    longest=max(range(3),key=lambda j:target[j])
    if longest==0:sc=[target[2]/dim[0],target[1]/dim[1],target[0]/dim[2]];rot.pitch=90
    elif longest==1:sc=[target[0]/dim[0],target[2]/dim[1],target[1]/dim[2]];rot.roll=90
   if p.get('surface_align_cm'):sc[2]=p['surface_align_cm']/p['source_surface_cm']
   a.set_actor_scale3d(V(sc));a.set_actor_rotation(rot,True);center,extent=a.get_actor_bounds(False);pos=[p['position'][0]-center.x,p['position'][1]-center.y,p['position'][2]-(center.z-extent.z)];collision=p['model'] in {'SchoolChair_01','tool_cart','old_bed_frame','steel_frame_shelves_01','portable_generator','Barrel_01','Barrel_02','propane_tank','plastic_crate_01'};a.set_actor_enable_collision(collision)
  a.set_actor_rotation(rot,True);a.set_actor_location(V(pos),False,True)
  for o in original:r['removed'].append(o.get_actor_label());s.destroy_actor(o)
  r['created'].append({'label':label,'path':a.get_path_name(),'source_key':key,'model':p['model'],'kind':p['kind']})
  if (i+1)%10==0:save_progress()
  if (i+1)%50==0:unreal.EditorLoadingAndSavingUtils.save_packages([world.get_outermost()],False)
 r['complete']=True;r['counts']=dict(collections.Counter(p['kind'] for p in r['created']));r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([world.get_outermost()],False);s.clear_actor_selection_set()
except Exception:r['errors'].append(traceback.format_exc())
save_progress()
