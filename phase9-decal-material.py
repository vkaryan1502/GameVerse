import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 folder='/Game/Maps/Underground_City_Geometry/';name='M_Facility_Localized_Grime_Decal';m=unreal.load_asset(folder+name)
 if True:
  m=m or unreal.AssetToolsHelpers.get_asset_tools().create_asset(name,folder.rstrip('/'),unreal.Material,unreal.MaterialFactoryNew());unreal.MaterialEditingLibrary.delete_all_material_expressions(m);m.set_editor_property('material_domain',unreal.MaterialDomain.MD_DEFERRED_DECAL);m.set_editor_property('blend_mode',unreal.BlendMode.BLEND_TRANSLUCENT);ml=unreal.MaterialEditingLibrary
  color=ml.create_material_expression(m,unreal.MaterialExpressionConstant3Vector,-500,0);color.set_editor_property('constant',unreal.LinearColor(.075,.08,.065,1));ml.connect_material_property(color,'',unreal.MaterialProperty.MP_BASE_COLOR)
  tex=ml.create_material_expression(m,unreal.MaterialExpressionTextureSample,-700,180);tex.set_editor_property('texture',unreal.load_asset('/Game/StarterContent/Textures/T_Concrete_Grime_D'))
  uv=ml.create_material_expression(m,unreal.MaterialExpressionTextureCoordinate,-900,430);centre=ml.create_material_expression(m,unreal.MaterialExpressionConstant2Vector,-900,560);centre.set_editor_property('r',.5);centre.set_editor_property('g',.5)
  sphere=ml.create_material_expression(m,unreal.MaterialExpressionSphereMask,-600,450);radius=ml.create_material_expression(m,unreal.MaterialExpressionConstant,-900,670);radius.set_editor_property('r',.48);hard=ml.create_material_expression(m,unreal.MaterialExpressionConstant,-900,760);hard.set_editor_property('r',.45);ml.connect_material_expressions(radius,'',sphere,'Radius');ml.connect_material_expressions(hard,'',sphere,'Hardness');ml.connect_material_expressions(uv,'',sphere,'A');ml.connect_material_expressions(centre,'',sphere,'B')
  mul=ml.create_material_expression(m,unreal.MaterialExpressionMultiply,-350,260);ml.connect_material_expressions(tex,'R',mul,'A');ml.connect_material_expressions(sphere,'',mul,'B')
  opacity=ml.create_material_expression(m,unreal.MaterialExpressionMultiply,-100,260);opacity.set_editor_property('const_b',.32);ml.connect_material_expressions(mul,'',opacity,'A');ml.connect_material_property(opacity,'',unreal.MaterialProperty.MP_OPACITY)
  rough=ml.create_material_expression(m,unreal.MaterialExpressionConstant,-150,500);rough.set_editor_property('r',.9);ml.connect_material_property(rough,'',unreal.MaterialProperty.MP_ROUGHNESS);ml.recompile_material(m);unreal.EditorAssetLibrary.save_loaded_asset(m)
 r['asset']=m.get_path_name();r['created']=True
except Exception:r['error']=traceback.format_exc()
open(R+'phase9-decal-material.json','w').write(json.dumps(r,indent=2))

