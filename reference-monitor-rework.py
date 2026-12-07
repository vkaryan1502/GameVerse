import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 folder='/Game/Maps/Underground_City_Geometry/';texture=unreal.load_asset(folder+'Facility_Telemetry_Screen')
 if not texture:
  t=unreal.AssetImportTask();t.set_editor_property('filename',R+'Facility_Telemetry_Screen.png');t.set_editor_property('destination_path',folder.rstrip('/'));t.set_editor_property('automated',True);t.set_editor_property('save',True);unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t]);texture=unreal.load_asset(folder+'Facility_Telemetry_Screen');assert texture
 m=unreal.load_asset(folder+'M_Lab_Telemetry_Display')
 if not m:
  m=unreal.AssetToolsHelpers.get_asset_tools().create_asset('M_Lab_Telemetry_Display',folder.rstrip('/'),unreal.Material,unreal.MaterialFactoryNew());m.set_editor_property('shading_model',unreal.MaterialShadingModel.MSM_UNLIT);ml=unreal.MaterialEditingLibrary;sample=ml.create_material_expression(m,unreal.MaterialExpressionTextureSample,-400,0);sample.set_editor_property('texture',texture);mul=ml.create_material_expression(m,unreal.MaterialExpressionMultiply,-100,0);mul.set_editor_property('const_b',.7);ml.connect_material_expressions(sample,'RGB',mul,'A');ml.connect_material_property(mul,'',unreal.MaterialProperty.MP_EMISSIVE_COLOR);assert not list(ml.recompile_material(m));unreal.EditorAssetLibrary.save_loaded_asset(m)
 r['screens']=[];s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
 for a in s.get_all_level_actors():
  n=a.get_actor_label()
  if isinstance(a,unreal.StaticMeshActor) and n.startswith('R') and any(k in n for k in ['Screen','Display','Analyser_Window']) and a.static_mesh_component.get_material(0) and a.static_mesh_component.get_material(0).get_name()=='M_Lab_Status_Cyan':a.static_mesh_component.set_material(0,m);r['screens'].append(n)
 w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
except Exception:r['error']=traceback.format_exc()
open(R+'reference-monitor-rework.json','w').write(json.dumps(r,indent=2))
