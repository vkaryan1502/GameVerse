import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 out={}
 for p,names in [('/Game/Blueprints/Interactables/BP_InteractiveStorage.BP_InteractiveStorage',['ToggleStorage']),('/Game/Blueprints/Doors/BP_Door.BP_Door',['OpenDoor']),('/Game/Animations/ABP_Player.ABP_Player',['EventGraph']),('/Game/Blueprints/Characters/BP_Player.BP_Player',['StartCrouch','StopCrouch','ShowInventory']),('/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard',['PublishStealthState','TickGuardAttack'])]:
  for name in names:out[p+':'+name]=c('read_graph_dsl',{'graph':{'refPath':p+':'+name}})
 return out
