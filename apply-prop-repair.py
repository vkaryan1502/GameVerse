import unreal,json
R='C:/Users/vk285/Documents/New folder/';s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);by={a.get_actor_label():a for a in s.get_all_level_actors()};M=json.load(open(R+'free-model-import-manifest.json'));P=json.load(open(R+'prop-upgrade-plan.json'))['plans'];r={'materials':[],'collision_meshes':[],'collision_actors':[],'moved':[]};solid={'SchoolChair_01','tool_cart','old_bed_frame','steel_frame_shelves_01','portable_generator','Barrel_01','Barrel_02','propane_tank','utility_box_01','metal_office_desk','old_military_crate','medical_box','wooden_crate_02','metal_toolbox','metal_tool_chest','power_box_01','plastic_crate_01'}
for m in M:
 if m['id'] in solid:
  for path in set(m['meshes'].values()):
   mesh=unreal.load_asset(path);bs=mesh.get_editor_property('body_setup');mesh.modify();bs.modify();bs.set_editor_property('collision_trace_flag',unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE);bs.set_editor_property('double_sided_geometry',True);unreal.EditorAssetLibrary.save_loaded_asset(mesh);r['collision_meshes'].append(path)
 if m['id'] in {'utility_box_01','power_box_01','metal_office_desk','metal_tool_chest','metal_toolbox','old_military_crate','medical_box','wooden_crate_02'}:
  for path in set(m['materials'].values()):
   mat=unreal.load_asset(path);mat.modify();mat.set_editor_property('two_sided',True);unreal.MaterialEditingLibrary.recompile_material(mat);unreal.EditorAssetLibrary.save_loaded_asset(mat);r['materials'].append(path)
for p in P:
 label=p['key']+('_Interactive' if p['kind']=='storage' else '_PH');a=by.get(label)
 if not a or p['model'] not in solid:continue
 a.modify();a.set_actor_enable_collision(True)
 for c in a.get_components_by_class(unreal.StaticMeshComponent):
  if c.static_mesh and c.is_visible() and '/Game/Art/PolyHaven/' in c.static_mesh.get_path_name():
   c.modify();c.set_collision_profile_name('BlockAll');c.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS);c.set_editor_property('generate_overlap_events',False)
 r['collision_actors'].append(label)
for i in range(2):
 label=f'R12_Cart_Wheel_{i}_-45_-30_PH';a=by[label];old=a.get_actor_location();a.modify();a.set_actor_location(unreal.Vector(old.x,old.y,180),False,True);r['moved'].append({'label':label,'old':list(old.to_tuple()),'new':list(a.get_actor_location().to_tuple())})
 for suffix in [f'Medical_Monitor_{i}',f'Medical_Monitor_Display_{i}']:
  a=by['R12_'+suffix];v=a.get_actor_location();a.modify();a.set_actor_location(v+unreal.Vector(0,0,-13.3),False,True)
 for suffix in [f'Specimen_Vial_{i}_-1',f'Specimen_Vial_{i}_1']:
  a=by['R12_'+suffix];a.modify();a.set_actor_location(a.get_actor_location()+unreal.Vector(0,0,-1.3),False,True)
for j in range(3):
 a=by[f'R12_Procedure_Record_{j}'];a.modify();a.set_actor_location(a.get_actor_location()+unreal.Vector(0,-12,-2.15),False,True)
unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True,True);r['saved']=True;json.dump(r,open(R+'prop-repair-applied.json','w'),indent=2)

