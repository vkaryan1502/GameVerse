import unreal,json
f=unreal.load_asset('/Engine/Functions/Engine_MaterialFunctions01/Texturing/WorldAlignedNormal');r=[]
for e in unreal.MaterialEditingLibrary.get_material_function_expressions(f):
 if isinstance(e,unreal.MaterialExpressionFunctionInput):
  try:r.append({'name':str(e.get_editor_property('input_name')),'preview':str(e.get_editor_property('preview_value')),'type':str(e.get_editor_property('input_type')),'default':e.get_editor_property('use_preview_value_as_default')})
  except:pass
for name in ['M_Facility_Wall_WorldScale','M_Facility_Floor_WorldScale','M_Lab_Equipment_Charcoal','M_Lab_Brushed_Alloy','M_R01_Aged_Concrete']:
 m=unreal.load_asset('/Game/Maps/Underground_City_Geometry/'+name);m.set_editor_property('tangent_space_normal',True);assert not list(unreal.MaterialEditingLibrary.recompile_material(m));unreal.EditorAssetLibrary.save_loaded_asset(m)
open('C:/Users/vk285/Documents/New folder/reference-normal-space.json','w').write(json.dumps(r,indent=2))
