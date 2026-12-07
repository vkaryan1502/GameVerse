import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={'replaced':[],'removed':[]}
try:
 folder='/Game/Maps/Underground_City_Geometry/';s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
 def save_mesh(dm,name):
  opts=unreal.GeometryScriptCreateNewStaticMeshAssetOptions();opts.set_editor_property('enable_collision',True);opts.set_editor_property('collision_mode',unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE);m=unreal.GeometryScript_NewAssetUtils.create_new_static_mesh_asset_from_mesh(dm,folder+name,opts)[0];assert m;unreal.EditorAssetLibrary.save_loaded_asset(m);return m
 pad=unreal.load_asset(folder+'SM_Rounded_Padded_Furniture')
 if not pad:
  dm=unreal.DynamicMesh();unreal.GeometryScript_Primitives.append_box(dm,unreal.GeometryScriptPrimitiveOptions(),unreal.Transform(),100,100,100,origin=unreal.GeometryScriptPrimitiveOriginMode.CENTER);o=unreal.GeometryScriptMeshBevelOptions();o.bevel_distance=8;o.subdivisions=3;unreal.GeometryScript_MeshModeling.apply_mesh_polygroup_bevel(dm,o);pad=save_mesh(dm,'SM_Rounded_Padded_Furniture')
 basin=unreal.load_asset(folder+'SM_Industrial_Hollow_Washbasin')
 if not basin:
  dm=unreal.DynamicMesh();o=unreal.GeometryScriptRevolveOptions();o.revolve_degrees=360;o.profile_at_midpoint=False;o.hard_normals=False;profile=[unreal.Vector2D(x,y) for x,y in [(4,-16),(18,-16),(50,-4),(60,14),(61,19),(55,20),(49,4),(18,-10),(4,-10)]];unreal.GeometryScript_Primitives.append_revolve_polygon(dm,unreal.GeometryScriptPrimitiveOptions(),unreal.Transform(),profile,o,0,64);basin=save_mesh(dm,'SM_Industrial_Hollow_Washbasin')
 porcelain=unreal.load_asset(folder+'M_Staff_Porcelain')
 if not porcelain:
  porcelain=unreal.AssetToolsHelpers.get_asset_tools().create_asset('M_Staff_Porcelain',folder.rstrip('/'),unreal.Material,unreal.MaterialFactoryNew());ml=unreal.MaterialEditingLibrary;c=ml.create_material_expression(porcelain,unreal.MaterialExpressionConstant3Vector,0,0);c.set_editor_property('constant',unreal.LinearColor(.5,.53,.50,1));ml.connect_material_property(c,'',unreal.MaterialProperty.MP_BASE_COLOR);c=ml.create_material_expression(porcelain,unreal.MaterialExpressionConstant,0,150);c.set_editor_property('r',.24);ml.connect_material_property(c,'',unreal.MaterialProperty.MP_ROUGHNESS);assert not list(ml.recompile_material(porcelain));unreal.EditorAssetLibrary.save_loaded_asset(porcelain)
 for a in s.get_all_level_actors():
  n=a.get_actor_label()
  if isinstance(a,unreal.StaticMeshActor) and (n.startswith('R10_') and any(k in n for k in ['Mattress','Pillow','Blanket']) or n.startswith('R17_') and 'Cot_Pad' in n or n.startswith('R02_Ref_Examination_Pad')):a.static_mesh_component.set_static_mesh(pad);r['replaced'].append(n)
  if n.startswith(('R11_Basin_Bottom_','R11_Basin_Rim_','R11_Basin_Side_')):s.destroy_actor(a);r['removed'].append(n)
 for i,x in enumerate([3370,3690]):
  a=s.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(x,6500,82));a.set_actor_label('R11_Ref_Hollow_Washbasin_'+str(i));a.set_folder_path('Underground_City/Room_11/Reference_Rework/Washbasins');a.static_mesh_component.set_static_mesh(basin);a.static_mesh_component.set_material(0,porcelain);a.set_actor_scale3d(unreal.Vector(1,.6,1))
 w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
except Exception:r['error']=traceback.format_exc()
open(R+'reference-soft-fixtures.json','w').write(json.dumps(r,indent=2))
