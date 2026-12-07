import unreal,json,traceback
path='C:/Users/vk285/Documents/New folder/inventory-input-check.json'
r=json.load(open(path))
try:
 a=unreal.load_object(None,r['actor'])
 for c in a.get_components_by_class(unreal.PrimitiveComponent):
  c.set_collision_enabled(unreal.CollisionEnabled.QUERY_ONLY)
  c.set_collision_response_to_all_channels(unreal.CollisionResponse.ECR_IGNORE)
  c.set_collision_response_to_channel(unreal.CollisionChannel.VISIBILITY,unreal.CollisionResponse.ECR_BLOCK)
 r['test_pickup_camera_collision_disabled']=True
except Exception:r['error']=traceback.format_exc()
open(path,'w').write(json.dumps(r,indent=2))

