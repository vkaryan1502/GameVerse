import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.';O='editor_toolset.toolsets.object.ObjectTools.';A='editor_toolset.toolsets.actor.ActorTools.'
def c(t,a):return execute_tool(t,json.dumps(a))['returnValue']
def props(p,names):
 s=json.loads(c(O+'list_properties',{'instance':p}))
 return {'keys':list(s.keys()) if isinstance(s,dict) else s,'values':c(O+'get_properties',{'instance':p,'properties':[n for n in names if n in s]})}
def run():
 j=json.loads('''REPLACE''');r={}
 names=['bCanEverAffectNavigation','canEverAffectNavigation','bDynamicObstacle','bodyInstance','relativeLocation','relativeRotation','relativeScale3D','staticMesh','boxExtent','capsuleRadius','capsuleHalfHeight','navAgentProps','runtimeGeneration','agentRadius','agentHeight','cellSize','cellHeight','agentMaxStepHeight','bUseDefaultCollision','bHiddenInGame']
 for label,paths in [('door_components',j['door_components']),('guard_components',j['guard_components']),('nav',j['nav'])]:
  r[label]={p['refPath']:props(p,names) for p in paths}
 r['door_functions']={}
 for f in ['OpenDoor','CloseDoor']:
  r['door_functions'][f]=c(B+'read_graph_dsl',{'graph':{'refPath':'/Game/Blueprints/Doors/BP_Door.BP_Door:'+f}})
 r['instances']={}
 for a in j['doors']+j['guards']:
  r['instances'][a['refPath']]={'transform':c(A+'get_actor_transform',{'actor':a}),'components':c(A+'get_components',{'actor':a})}
 return r
