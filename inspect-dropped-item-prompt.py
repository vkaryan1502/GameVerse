import unreal,json,traceback
from editor_toolset.toolsets.object import ObjectTools as OT
r={}
try:
 w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world();p=unreal.GameplayStatics.get_player_character(w,0);r['player']=p.get_actor_location().to_tuple();r['player_overlaps']=[a.get_name() for a in p.get_overlapping_actors()]
 for d in unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase_C')):
  if d.get_owner()!=p:continue
  sphere=d.get_component_by_class(unreal.SphereComponent);r[d.get_name()]={'location':d.get_actor_location().to_tuple(),'data':json.loads(OT.get_properties(d,['ItemData'])),'sphere':json.loads(OT.get_properties(sphere,['sphereRadius','relativeScale3D','relativeLocation','bodyInstance','bGenerateOverlapEvents'])),'overlap':[a.get_name() for a in d.get_overlapping_actors()]}
except Exception:r['error']=traceback.format_exc()
open('C:/Users/vk285/Documents/New folder/nearby-dropped-item-inspection.json','w').write(json.dumps(r,indent=2))
