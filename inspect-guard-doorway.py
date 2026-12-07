import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
S='editor_toolset.toolsets.scene.SceneTools.'
A='editor_toolset.toolsets.actor.ActorTools.'
def c(t,a):return execute_tool(t,json.dumps(a))['returnValue']
def run():
 door='/Game/Blueprints/Doors/BP_Door.BP_Door';guard='/Game/Blueprints/AI/BP_Guard.BP_Guard'
 r={'door_vars':c(B+'list_variables',{'blueprint':{'refPath':door}}),'door_event':c(B+'read_graph_dsl',{'graph':{'refPath':door+':EventGraph'}}),'door_construction':c(B+'read_graph_dsl',{'graph':{'refPath':door+':UserConstructionScript'}})}
 r['door_components']=c(A+'get_components',{'actor':{'refPath':'/Game/Blueprints/Doors/BP_Door.Default__BP_Door_C'}})
 for name,path in [('doors','/Game/Blueprints/Doors/BP_Door.BP_Door_C'),('guards','/Game/Blueprints/AI/BP_Guard.BP_Guard_C'),('nav','/Script/NavigationSystem.RecastNavMesh'),('bounds','/Script/NavigationSystem.NavMeshBoundsVolume')]:
  r[name]=c(S+'find_actors',{'name':'','tag':'','collision_channels':[],'actor_type':{'refPath':path}})
 r['guard_components']=c(A+'get_components',{'actor':{'refPath':'/Game/Blueprints/AI/BP_Guard.Default__BP_Guard_C'}})
 return r
