import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def inf(n):return c('get_node_infos',{'nodes':[n]})[0]
def p(n,side,name):return next(v['pin_id'] for v in n[side+'_pins'] if v['name']==name)
def run():
 bp={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'}
 g={'refPath':bp['refPath']+':UpdateStealthAI'}
 ns=c('get_node_infos',{'nodes':c('find_nodes',{'graph':g,'title':'','entry_points_only':False})})
 tick=next(n for n in ns if n['type_id'].endswith('|TickGuardAttack'))
 dests=next(v for v in tick['output_pins'] if v['name']=='then')['connected_pins']
 refresh=inf(c('create_node',{'graph':g,'type_id':'CallFunction|RefreshGuardInspection','pos':{'x':tick['position']['x']+220,'y':tick['position']['y']}}))
 for d in dests:c('break_pins',{'output_pin':p(tick,'output','then'),'input_pin':d});c('connect_pins',{'output_pin':p(refresh,'output','then'),'input_pin':d})
 c('connect_pins',{'output_pin':p(tick,'output','then'),'input_pin':p(refresh,'input','execute')})
 publisher=next(n for n in ns if any(x['node']['refPath']==n['node']['refPath'] for x in dests))
 presentation=inf(c('create_node',{'graph':g,'type_id':'CallFunction|ApplyInspectionPresentation','pos':{'x':publisher['position']['x']+250,'y':publisher['position']['y']}}))
 c('connect_pins',{'output_pin':p(publisher,'output','then'),'input_pin':p(presentation,'input','execute')})
 g={'refPath':bp['refPath']+':FinishGuardInvestigation'}
 entry=inf(c('find_nodes',{'graph':g,'title':'','entry_points_only':True})[0]);ep=next(v for v in entry['output_pins'] if v['type_id']=='Exec')
 setter=inf(c('create_node',{'graph':g,'type_id':'Variables|Default|SetIsInspecting','pos':{'x':entry['position']['x']+220,'y':entry['position']['y']}}))
 c('set_pin_value',{'pin':p(setter,'input','IsInspecting'),'value':'false'})
 for d in ep['connected_pins']:c('break_pins',{'output_pin':ep['pin_id'],'input_pin':d});c('connect_pins',{'output_pin':p(setter,'output','then'),'input_pin':d})
 c('connect_pins',{'output_pin':ep['pin_id'],'input_pin':p(setter,'input','execute')})
 c('compile_blueprint',{'blueprint':bp})
 task={'refPath':'/Game/Blueprints/AI/Tasks/BTT_SearchArea.BTT_SearchArea'}
 c('add_function_graph',{'blueprint':task,'graph_name':'BeginPointInspection'})
 return {'inspection_update_wired':True,'guard_compiled':True}
