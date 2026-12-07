import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
A='editor_toolset.toolsets.actor.ActorTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def run():
 out={}
 for p in ['/Game/Blueprints/BP_Sword.BP_Sword','/Game/Animations/ABP_Guard.ABP_Guard','/Game/Animations/ABP_Guard1.ABP_Guard1']:
  bp={'refPath':p};gs=c('list_graphs',{'blueprint':bp});out[p]={'graphs':gs,'variables':c('list_variables',{'blueprint':bp})}
  for g in gs:
   if g['refPath'].endswith(':EventGraph'):
    out[p]['events']=c('get_node_infos',{'nodes':c('find_nodes',{'graph':g,'title':'','entry_points_only':False})})
 bp={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'}
 out['guard_cdo']=c('get_default_object',{'blueprint':bp})
 out['guard_components']=execute_tool(A+'get_components',json.dumps({'actor':out['guard_cdo']})) if False else None
 return out
