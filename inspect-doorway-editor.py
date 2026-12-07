import unreal,json,traceback
from editor_toolset.toolsets.object import ObjectTools as OT
ROOT='C:/Users/vk285/Documents/New folder/'
r={}
try:
 world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
 r['nav_api']={n:str(getattr(unreal.NavigationSystemV1,n).__doc__) for n in ['find_path_to_location_synchronously','project_point_to_navigation','get_navigation_system','navigation_raycast'] if hasattr(unreal.NavigationSystemV1,n)}
 r['doors']={}
 for d in unreal.GameplayStatics.get_all_actors_of_class(world,unreal.load_class(None,'/Game/Blueprints/Doors/BP_Door.BP_Door_C')):
  path=d.get_path_name();r['doors'][path]={'class':d.get_class().get_path_name(),'transform':str(d.get_actor_transform()),'components':{}}
  for c in d.get_components_by_class(unreal.PrimitiveComponent):
   r['doors'][path]['components'][c.get_name()]={'bounds':str(c.get_local_bounds()) if isinstance(c,unreal.StaticMeshComponent) else None,'world_location':str(c.get_world_location()),'nav':c.get_editor_property('can_ever_affect_navigation'),'body':json.loads(OT.get_properties(c,['bodyInstance'])),'mesh':str(c.get_editor_property('static_mesh')) if isinstance(c,unreal.StaticMeshComponent) else None}
except Exception:r['error']=traceback.format_exc()
open(ROOT+'doorway-editor-runtime-inspection.json','w').write(json.dumps(r,indent=2))
