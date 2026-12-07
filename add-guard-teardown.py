import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def run():
 bp={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'}
 g=c('add_function_graph',{'blueprint':bp,'graph_name':'CleanupGuardResources'})
 code='''(fn CleanupGuardResources ()
 (Variables|Default|SetIsAttacking false)
 (Variables|Default|SetAttackHitConsumed true)
 (Variables|Default|SetAttackHitRequested false)
 (Variables|Default|SetAttackTarget)
 (Utilities|IsValid :InputObject (Variables|Default|GetCurrentWeapon)
  (:"Is Valid" (Actor|DestroyActor :self (Variables|Default|GetCurrentWeapon)) (Variables|Default|SetCurrentWeapon))
  (:"Is Not Valid")))'''
 c('write_graph_dsl',{'graph':g,'code':code})
 event=c('add_event',{'blueprint':bp,'event_name':'ReceiveEndPlay','position':{'x':-700,'y':-500}})
 graph={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard:EventGraph'}
 node=c('create_node',{'graph':graph,'type_id':'CallFunction|CleanupGuardResources','pos':{'x':-350,'y':-500}})
 infos=c('get_node_infos',{'nodes':[event,node]})
 output=next(p['pin_id'] for p in infos[0]['output_pins'] if p['type_id']=='Exec')
 inp=next(p['pin_id'] for p in infos[1]['input_pins'] if p['type_id']=='Exec')
 c('connect_pins',{'output_pin':output,'input_pin':inp})
 c('compile_blueprint',{'blueprint':bp})
 return {'endplay_type':infos[0]['type_id'],'compiled':True}
