import json
def run():
 B='editor_toolset.toolsets.blueprint.BlueprintTools.';p={'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player'};g=execute_tool(B+'add_function_graph',json.dumps({'blueprint':p,'graph_name':'InteractNearbyDoor'}))['returnValue']
 code='''(fn InteractNearbyDoor ()
 (bind allowed (CallFunction|CanPerformGameplay))
 (if (or (not allowed) (Variables|Default|GetIsInventoryOpen)) (return))
 (Variables|Default|SetNearbyPromptDistance 300.0)
 (for actor (Collision|GetOverlappingActors :ClassFilter "/Game/Blueprints/Doors/BP_Door.BP_Door_C")
  (bind door (Utilities|Casting|CastToBP_Door actor))
  (bind distance (Transformation|GetDistanceTo :OtherActor door))
  (if (< distance (Variables|Default|GetNearbyPromptDistance))
   (Variables|Default|SetNearbyPromptDistance distance)
   (Variables|Default|SetNearbyPromptDoor door)))
 (Utilities|IsValid (Variables|Default|GetNearbyPromptDoor) (:"Is Valid"
  (if (< (Transformation|GetDistanceTo :OtherActor (Variables|Default|GetNearbyPromptDoor)) 300.0)
   (Class|BPIInteractable|Interact :self (Variables|Default|GetNearbyPromptDoor) :Interactor self))) (:"Is Not Valid")))'''
 return execute_tool(B+'write_graph_dsl',json.dumps({'graph':g,'code':code}))
