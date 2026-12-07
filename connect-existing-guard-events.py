import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bp={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'}
 c('remove_variable',{'blueprint':bp,'name':'AttackRange_0'})
 c('add_variable',{'blueprint':bp,'name':'LastAIUpdateTime','type_name':'float'})
 g=c('add_function_graph',{'blueprint':bp,'graph_name':'PumpStealthAI'})
 c('write_graph_dsl',{'graph':g,'code':'(fn PumpStealthAI () (bind now (Utilities|Time|GetGameTimeinSeconds)) (bind dt (Math|Float|Clamp(Float) :Value (- now (Variables|Default|GetLastAIUpdateTime)) :Min 0.0 :Max 0.25)) (Variables|Default|SetLastAIUpdateTime now) (CallFunction|UpdateStealthAI :DeltaSeconds dt))'})
 graph={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard:EventGraph'}
 nodes=c('get_node_infos',{'nodes':c('find_nodes',{'graph':graph,'title':'','entry_points_only':False})})
 done=[]
 for event,helper in [('UpdateDetection','PumpStealthAI'),('Attack','TryStartAttack'),('GenerateSearchPoints','BuildSearchPoints')]:
  ni=next(n for n in nodes if n['type_id']=='AddEvent|Custom|'+event)
  pin=next(p for p in ni['output_pins'] if p['type_id']=='Exec')
  for target in pin['connected_pins']:c('break_pins',{'output_pin':pin['pin_id'],'input_pin':target})
  node=c('create_node',{'graph':graph,'type_id':'CallFunction|'+helper,'pos':{'x':ni['position']['x']+300,'y':ni['position']['y']-160}})
  new=c('get_node_infos',{'nodes':[node]})[0]
  ep=next(p for p in new['input_pins'] if p['type_id']=='Exec')
  c('connect_pins',{'output_pin':pin['pin_id'],'input_pin':ep['pin_id']});done.append(event)
 c('compile_blueprint',{'blueprint':bp})
 return {'redirected_existing_events':done,'compiled':True}
