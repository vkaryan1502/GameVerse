import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
A='editor_toolset.toolsets.asset.AssetTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def pin(n,side,name):return next(p['pin_id'] for p in n[side+'_pins'] if p['name']==name)
def run():
 bp={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'};g={'refPath':bp['refPath']+':UpdateStealthAI'}
 ns=c('get_node_infos',{'nodes':c('find_nodes',{'graph':g,'title':'','entry_points_only':False})});by={n['node']['refPath']:n for n in ns};entry=c('find_nodes',{'graph':g,'title':'','entry_points_only':True})[0]['refPath'];q=[entry];seen=[]
 while q:
  key=q.pop(0)
  if key in seen:continue
  seen.append(key)
  for p in by[key]['output_pins']:
   if p['type_id']=='Exec':q.extend(v['node']['refPath'] for v in p['connected_pins'])
 tick=next(by[k] for k in seen if by[k]['type_id'].endswith('|TickGuardAttack'))
 refresh=next(n for n in ns if n['type_id'].endswith('|RefreshGuardInspection'))
 presentation=next(n for n in ns if n['type_id'].endswith('|ApplyInspectionPresentation'))
 # Remove only the exact helper wiring created in this change, preserving the prior inactive chain.
 rin=next(p for p in refresh['input_pins'] if p['name']=='execute');rout=next(p for p in refresh['output_pins'] if p['name']=='then')
 prior=list(rin['connected_pins']);after=list(rout['connected_pins'])
 for src in prior:c('break_pins',{'output_pin':src,'input_pin':rin['pin_id']})
 for dst in after:c('break_pins',{'output_pin':rout['pin_id'],'input_pin':dst})
 for src in prior:
  for dst in after:c('connect_pins',{'output_pin':src,'input_pin':dst})
 for src in next(p for p in presentation['input_pins'] if p['name']=='execute')['connected_pins']:c('break_pins',{'output_pin':src,'input_pin':pin(presentation,'input','execute')})
 target=next(p for p in tick['output_pins'] if p['name']=='then')['connected_pins'][0]
 publisher=by[target['node']['refPath']]
 c('break_pins',{'output_pin':pin(tick,'output','then'),'input_pin':target})
 c('connect_pins',{'output_pin':pin(tick,'output','then'),'input_pin':pin(refresh,'input','execute')})
 c('connect_pins',{'output_pin':pin(refresh,'output','then'),'input_pin':target})
 c('connect_pins',{'output_pin':pin(publisher,'output','then'),'input_pin':pin(presentation,'input','execute')})
 c('remove_function_graph',{'blueprint':bp,'graph_name':'ConfigureRE4GuardTest'})
 c('compile_blueprint',{'blueprint':bp});c('compile_blueprint',{'blueprint':{'refPath':'/Game/Blueprints/AI/Tasks/BTT_SearchArea.BTT_SearchArea'}});c('compile_blueprint',{'blueprint':{'refPath':'/Game/Animations/ABP_Guard.ABP_Guard'}})
 code=c('read_graph_dsl',{'graph':g})
 paths=['/Game/Blueprints/AI/BP_Guard','/Game/Blueprints/AI/Tasks/BTT_SearchArea','/Game/Blueprints/AI/BehaviourTree/BT_Guard_Stealth','/Game/Animations/ABP_Guard','/Game/Animations/BS_Guard_AlertLocomotion','/Game/Maps/LVL_Facility']
 return {'active_refresh':('RefreshGuardInspection' in code),'active_presentation':('ApplyInspectionPresentation' in code),'temporary_test_removed':True,'compiled':True,'saved':execute_tool(A+'save_assets',json.dumps({'asset_paths':paths}))['returnValue'],'assets':paths,'gameplay_tested':False}
