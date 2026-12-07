import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 m=unreal.load_asset('/Game/Maps/Underground_City_Geometry/MI_R07_Infected_Water');ml=unreal.MaterialEditingLibrary;ml.update_material_instance(m);r['parent']=str(m.get_editor_property('parent'));r['set_result']=ml.set_material_instance_vector_parameter_value(m,'Color',unreal.LinearColor(.008,.10,.085,1));r['names']=[str(n) for n in ml.get_vector_parameter_names(m)];r['value']=str(ml.get_material_instance_vector_parameter_value(m,'Color'));r['parameters']=str(m.get_editor_property('vector_parameter_values'));r['update_doc']=ml.update_material_instance.__doc__
except Exception:r['error']=traceback.format_exc()
open(R+'phase5-water-instance-probe.json','w').write(json.dumps(r,indent=2))
