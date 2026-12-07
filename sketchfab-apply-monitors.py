import unreal,json,pathlib,shutil,re,math,traceback
R=pathlib.Path('C:/Users/vk285/Documents/New folder');out={'replaced':[],'hidden_parts':[]}
try:
 world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();assert 'Underground_city_lvl' in world.get_path_name()
 backup=R/'Sketchfab_Replacement_Backup';backup.mkdir(exist_ok=True);src=pathlib.Path('C:/Users/vk285/Documents/Shadow_Escape/Content/Maps/Underground_city_lvl.umap')
 if not (backup/src.name).exists():shutil.copy2(src,backup/src.name)
 subsystem=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);actors=list(subsystem.get_all_level_actors());by={a.get_actor_label():a for a in actors}
 audit={x['name']:x for x in json.loads((R/'sketchfab-replacement-audit.json').read_text())['actors']}
 for a in actors:
  label=a.get_actor_label()
  if not re.search(r'(?:_Monitor(?:_\d+)?|_Monitor_Back)$',label):continue
  c=a.get_component_by_class(unreal.StaticMeshComponent)
  if not c or not c.static_mesh:continue
  record=audit[a.get_name()]['components'][0];origin=unreal.Vector(*record['origin']);extent=unreal.Vector(*record['extent'])
  desk=any(k in label for k in ['Desk','Computer','Monitoring_Station','Ref_East_Monitor','R01_','Research_Console','Pump_Control'])
  name='led_tv' if desk else '1b7eff20a86b4cc692bc4222ac1ac252'
  mesh=unreal.load_asset('/Game/SketchFab/'+name+'/StaticMeshes/'+name);b=mesh.get_bounds();width=max(extent.x,extent.y)*2;scale=width/(b.box_extent.x*2)
  yaw=0 if extent.x>=extent.y else 90
  # Match the existing screen-facing direction using its front display panel when present.
  candidates=[x for x in actors if x.get_actor_label().startswith(label.replace('_Monitor_Back','').replace('_Monitor','')) and any(k in x.get_actor_label() for k in ['_Screen','_Display'])]
  if candidates:
   closest=min(candidates,key=lambda x:x.get_distance_to(a));delta=closest.get_actor_location()-origin
   if abs(delta.x)>abs(delta.y):yaw=90 if delta.x>0 else -90
   else:yaw=180 if delta.y>0 else 0
  rot=unreal.Rotator(yaw=yaw);a.modify();c.modify();c.set_static_mesh(mesh);c.set_editor_property('override_materials',[]);c.set_world_rotation(rot,False,True);c.set_world_scale3d(unreal.Vector(scale,scale,scale))
  angle=math.radians(yaw);v=b.origin*scale;offset=unreal.Vector(v.x*math.cos(angle)-v.y*math.sin(angle),v.x*math.sin(angle)+v.y*math.cos(angle),v.z);location=origin-offset
  if desk:
   # Place the complete stand on the old display assembly's supporting surface.
   support=origin.z-extent.z
   stand=by.get(label.replace('_Monitor','_Monitor_Stand'))
   if stand:support=stand.get_actor_location().z-20
   location.z=support-(b.origin.z-b.box_extent.z)*scale
  c.set_world_location(location,False,True);c.set_collision_profile_name('BlockAll');c.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS)
  out['replaced'].append({'actor':label,'mesh':mesh.get_path_name(),'width_cm':width,'scale':scale})
  for old in candidates:
   if old.get_distance_to(a)<150:old.modify();old.set_actor_hidden_in_game(True);old.set_is_temporarily_hidden_in_editor(True);old.set_actor_enable_collision(False);out['hidden_parts'].append(old.get_actor_label())
  for key in [label.replace('_Monitor','_Monitor_Stand')]:
   old=by.get(key)
   if desk and old:old.modify();old.set_actor_hidden_in_game(True);old.set_is_temporarily_hidden_in_editor(True);old.set_actor_enable_collision(False);out['hidden_parts'].append(key)
 out['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([world.get_outermost()],False)
except Exception:out['error']=traceback.format_exc()
(R/'sketchfab-monitor-result.json').write_text(json.dumps(out,indent=2))


