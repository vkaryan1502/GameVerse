import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
P='/Game/Blueprints/Characters/BP_Player.BP_Player'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def info(n):return c('get_node_infos',{'nodes':[n]})[0]
def pin(n,d,name):return next(p['pin_id'] for p in n[d+'_pins'] if p['name']==name)
def run():
 results={};bp={'refPath':P}
 for action,event in [('Jump','OnJumped'),('Land','OnLanded')]:
  name='Play'+action+'Feedback';g=c('add_function_graph',{'blueprint':bp,'graph_name':name})
  code='(fn '+name+' () (bind allowed (CallFunction|CanPerformGameplay)) (if allowed (bind audio (Utilities|Casting|CastToBPC_GameplayAudio (Actor|GetComponentByClass self "/Game/Blueprints/Components/BPC_GameplayAudio.BPC_GameplayAudio_C"))) (Class|BPCGameplayAudio|Play'+action+' :self audio)))'
  c('write_graph_dsl',{'graph':g,'code':code})
  ev=info(c('add_event',{'blueprint':bp,'event_name':event,'position':{'x':0,'y':5000 if action=='Jump' else 5300}}))
  ep=next(p for p in ev['output_pins'] if p['type_id']=='Exec')
  if ep['connected_pins']:results[event]='Existing flow left intact';continue
  call=info(c('create_node',{'graph':{'refPath':P+':EventGraph'},'type_id':'CallFunction|'+name,'pos':{'x':400,'y':5000 if action=='Jump' else 5300}}))
  c('connect_pins',{'output_pin':ep['pin_id'],'input_pin':pin(call,'input','execute')});results[event]='connected'
 c('compile_blueprint',{'blueprint':bp})
 return results
