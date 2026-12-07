import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 g={'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player:Die'}
 types=['Components|Animation|PlayAnimation','Class|SkeletalMeshComponent|SetPauseAnims','Class|SkinnedMeshComponent|SetVisibilityBasedAnimTickOption','Input|DisableInput','Collision|BreakHitResult','Components|StaticMesh|GetLocalBounds','Collision|GetComponentBounds','Collision|BoxTraceByChannel']
 return {n:c('get_node_type_pins',{'graph':g,'type_id':n}) for n in types}
