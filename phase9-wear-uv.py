import unreal,json
m=unreal.load_asset('/Game/Maps/Underground_City_Geometry/M_Facility_Localized_Grime_Decal');ml=unreal.MaterialEditingLibrary;r=[]
for i in range(30):
 uv=unreal.find_object(m,'MaterialExpressionTextureCoordinate_'+str(i))
 if uv:
  r.append({'name':uv.get_name(),'u':uv.get_editor_property('u_tiling'),'v':uv.get_editor_property('v_tiling'),'channel':uv.get_editor_property('coordinate_index')})
  uv.set_editor_property('u_tiling',1.0);uv.set_editor_property('v_tiling',1.0);uv.set_editor_property('coordinate_index',0)
  c=ml.create_material_expression(m,unreal.MaterialExpressionCustom,100,600);c.set_editor_property('output_type',unreal.CustomMaterialOutputType.CMOT_FLOAT1);inp=unreal.CustomInput();inp.set_editor_property('input_name','Coord');c.set_editor_property('inputs',[inp]);c.set_editor_property('code','return 0.3*saturate(1-length((Coord-0.5)*2));');assert ml.connect_material_expressions(uv,'',c,'Coord');assert ml.connect_material_property(c,'',unreal.MaterialProperty.MP_OPACITY)
assert not list(ml.recompile_material(m));unreal.EditorAssetLibrary.save_loaded_asset(m);open('C:/Users/vk285/Documents/New folder/phase9-uv-check.json','w').write(json.dumps(r,indent=2))
