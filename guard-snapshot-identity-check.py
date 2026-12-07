import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
A='editor_toolset.toolsets.asset.AssetTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def run():
 g={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard:CanAttackTarget'}
 code=c('read_graph_dsl',{'graph':g}).replace('|GetbPlayerDetected','Variables|Default|GetPlayerDetected')
 pos=code.index('\n')
 code=code[:pos]+'\n  (if (and (Variables|Default|GetIsAttacking) (not (== (Variables|Default|GetAttackTarget) (Variables|Default|GetDetectedActor)))) (return false))'+code[pos:]
 c('write_graph_dsl',{'graph':g,'code':code})
 bp={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'};c('compile_blueprint',{'blueprint':bp})
 nodes=c('get_node_infos',{'nodes':c('find_nodes',{'graph':g,'title':'','entry_points_only':False})})
 comps=[{'type':n['type_id'],'inputs':[(p['name'],p['type_id']) for p in n['input_pins']]} for n in nodes if 'Equal' in n['type_id']]
 return {'compiled':True,'saved':execute_tool(A+'save_assets',json.dumps({'asset_paths':['/Game/Blueprints/AI/BP_Guard']}))['returnValue'],'comparisons':comps}

