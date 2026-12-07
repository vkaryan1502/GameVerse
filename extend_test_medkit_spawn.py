import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def run():
 code='(fn SpawnInventoryTestActor (Kind) (switch int Kind '
 for i,path in enumerate(['/Game/Blueprints/Items/BP_Battery.BP_Battery_C','/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase_C','/Game/Blueprints/Items/BP_Keycard_Blue.BP_Keycard_Blue_C','/Game/Blueprints/Doors/BP_Door.BP_Door_C','/Game/Blueprints/Items/BP_Medkit.BP_Medkit_C']):
  code+='(:'+str(i)+' (bind spawned (Game|SpawnActorfromClass :Class "'+path+'" :SpawnTransform (Math|Transform|MakeTransform :Location (+ (Transformation|GetActorLocation) (Math|Vector|MakeVector :X 300.0 :Y 300.0 :Z 80.0))) :CollisionHandlingOverride "AlwaysSpawn")) (return spawned)) '
 code+='(:Default (return))))'
 execute_tool(B+'write_graph_dsl',json.dumps({'graph':{'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player:SpawnInventoryTestActor'},'code':code}))
 return {'temporary_medkit_spawn_case':'compiled'}
