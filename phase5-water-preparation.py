import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 m=unreal.load_asset('/Game/StarterContent/Materials/M_Water_Lake');ml=unreal.MaterialEditingLibrary;r['water_scalar_names']=[str(x) for x in ml.get_scalar_parameter_names(m)];r['water_vector_names']=[str(x) for x in ml.get_vector_parameter_names(m)];r['plane_bounds']=str(unreal.load_asset('/Engine/BasicShapes/Plane').get_bounding_box());r['nav_modifier_available']=hasattr(unreal,'NavModifierVolume');r['nav_null_available']=hasattr(unreal,'NavArea_Null')
except Exception:r['error']=traceback.format_exc()
open(R+'phase5-water-preparation.json','w').write(json.dumps(r,indent=2))
