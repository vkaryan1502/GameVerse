import unreal,json
R='C:/Users/vk285/Documents/New folder/'
r={'attach_doc':unreal.Actor.attach_to_component.__doc__,'transform_doc':unreal.MathLibrary.transform_location.__doc__}
open(R+'phase8-attachment-api.json','w').write(json.dumps(r,indent=2))
