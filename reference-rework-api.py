import unreal,json
r={'functions':{},'classes':[n for n in dir(unreal) if 'GeometryScript' in n and any(k in n for k in ['Model','Bevel','Primitive','Asset'])]}
m=unreal.load_asset('/Game/Maps/Underground_City_Geometry/M_Facility_Wall_WorldScale');ml=unreal.MaterialEditingLibrary
for name in ['WorldAlignedTexture','WorldAlignedNormal']:
 f=unreal.load_asset('/Engine/Functions/Engine_MaterialFunctions01/Texturing/'+name);c=ml.create_material_expression(m,unreal.MaterialExpressionMaterialFunctionCall,0,0);c.set_material_function(f);r['functions'][name]={'path':f.get_path_name(),'inputs':list(ml.get_material_expression_input_names(c))};ml.delete_material_expression(m,c)
r['primitives']=[n for n in dir(unreal.GeometryScript_Primitives) if 'append' in n];r['create_mesh_doc']=unreal.GeometryScript_NewAssetUtils.create_new_static_mesh_asset_from_mesh.__doc__
open('C:/Users/vk285/Documents/New folder/reference-rework-api.json','w').write(json.dumps(r,indent=2))
