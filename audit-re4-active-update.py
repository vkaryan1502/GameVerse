import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def run():
 g={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard:UpdateStealthAI'}
 ns=c('get_node_infos',{'nodes':c('find_nodes',{'graph':g,'title':'','entry_points_only':False})});by={n['node']['refPath']:n for n in ns};entry=c('find_nodes',{'graph':g,'title':'','entry_points_only':True})[0]['refPath'];q=[entry];seen=[]
 while q:
  key=q.pop(0)
  if key in seen:continue
  seen.append(key)
  for p in by[key]['output_pins']:
   if p['type_id']=='Exec':q.extend(v['node']['refPath'] for v in p['connected_pins'])
 code=c('read_graph_dsl',{'graph':g})
 return {'active_calls':[{'node':k,'type':by[k]['type_id']} for k in seen if any(s in by[k]['type_id'].lower() for s in ['tickguard','publish','inspection'])],'all_calls':[{'node':n['node']['refPath'],'type':n['type_id']} for n in ns if any(s in n['type_id'].lower() for s in ['tickguard','publish','inspection'])],'code_tail':code[-2400:]}
