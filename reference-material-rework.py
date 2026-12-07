import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={'materials':[]}
try:
 ml=unreal.MaterialEditingLibrary;folder='/Game/Maps/Underground_City_Geometry/';texturefunc=unreal.load_asset('/Engine/Functions/Engine_MaterialFunctions01/Texturing/WorldAlignedTexture');normalfunc=unreal.load_asset('/Engine/Functions/Engine_MaterialFunctions01/Texturing/WorldAlignedNormal')
 def build(name,tex,normal,size,tint,rough,metal=0):
  m=unreal.load_asset(folder+name);assert m;ml.delete_all_material_expressions(m);m.set_editor_property('tangent_space_normal',False)
  sz=ml.create_material_expression(m,unreal.MaterialExpressionConstant3Vector,-900,200);sz.set_editor_property('constant',unreal.LinearColor(size,size,size,1))
  def sample(path,fn,y):
   t=unreal.load_asset('/Game/StarterContent/Textures/'+path);assert t;obj=ml.create_material_expression(m,unreal.MaterialExpressionTextureObject,-900,y);obj.set_editor_property('texture',t);call=ml.create_material_expression(m,unreal.MaterialExpressionMaterialFunctionCall,-600,y);call.set_material_function(fn);assert ml.connect_material_expressions(obj,'',call,'TextureObject');assert ml.connect_material_expressions(sz,'',call,'TextureSize');return call
  color=sample(tex,texturefunc,0);t=ml.create_material_expression(m,unreal.MaterialExpressionConstant3Vector,-600,-160);t.set_editor_property('constant',unreal.LinearColor(*tint,1));mul=ml.create_material_expression(m,unreal.MaterialExpressionMultiply,-200,0);desat=ml.create_material_expression(m,unreal.MaterialExpressionDesaturation,-400,0);assert ml.connect_material_expressions(color,'XYZ Texture',desat,'');assert ml.connect_material_expressions(desat,'',mul,'A');assert ml.connect_material_expressions(t,'',mul,'B');assert ml.connect_material_property(mul,'',unreal.MaterialProperty.MP_BASE_COLOR)
  if normal:
   n=sample(normal,normalfunc,400);assert ml.connect_material_property(n,'XYZ Texture',unreal.MaterialProperty.MP_NORMAL)
  for prop,v,y in [(unreal.MaterialProperty.MP_ROUGHNESS,rough,600),(unreal.MaterialProperty.MP_METALLIC,metal,700)]:
   c=ml.create_material_expression(m,unreal.MaterialExpressionConstant,-200,y);c.set_editor_property('r',v);assert ml.connect_material_property(c,'',prop)
  errors=list(ml.recompile_material(m));assert not errors,(name,errors);unreal.EditorAssetLibrary.save_loaded_asset(m);r['materials'].append(name)
 build('M_Facility_Wall_WorldScale','T_Concrete_Panels_D','T_Concrete_Panels_N',400,(.72,.74,.72),.88)
 build('M_Facility_Floor_WorldScale','T_Concrete_Tiles_D','T_Concrete_Tiles_N',320,(.55,.57,.54),.38)
 build('M_Lab_Equipment_Charcoal','T_Metal_Steel_D','T_Metal_Steel_N',100,(.38,.42,.43),.46,.7)
 build('M_Lab_Brushed_Alloy','T_Metal_Steel_D','T_Metal_Steel_N',140,(.62,.65,.62),.32,.85)
 build('M_R01_Aged_Concrete','T_Concrete_Poured_D','T_Concrete_Poured_N',240,(.58,.60,.59),.9)
 r['bevel_doc']=unreal.GeometryScript_MeshModeling.apply_mesh_polygroup_bevel.__doc__
except Exception:r['error']=traceback.format_exc()
open(R+'reference-material-rework.json','w').write(json.dumps(r,indent=2))



