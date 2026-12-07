import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def info(node):return c('get_node_infos',{'nodes':[node]})[0]
def pin(ni,d,n):return next(p['pin_id'] for p in ni[d+'_pins'] if p['name']==n)
def run():
 done=[]
 # A notify requests a hit; the guard validates and consumes it immediately via its existing update event.
 g={'refPath':'/Game/Animations/ABP_Guard.ABP_Guard:EventGraph'}
 cast=info({'refPath':g['refPath']+'.K2Node_DynamicCast_2'})
 setter=info(c('create_node',{'graph':g,'type_id':'Class|BPGuard|SetAttackHitRequested','pos':{'x':cast['position']['x']+270,'y':cast['position']['y']}}))
 c('set_pin_value',{'pin':pin(setter,'input','AttackHitRequested'),'value':'true'})
 c('connect_pins',{'output_pin':pin(cast,'output','AsBP Guard'),'input_pin':pin(setter,'input','self')})
 c('connect_pins',{'output_pin':pin(cast,'output','then'),'input_pin':pin(setter,'input','execute')})
 update=info(c('create_node',{'graph':g,'type_id':'Class|BPGuard|UpdateDetection','pos':{'x':cast['position']['x']+570,'y':cast['position']['y']}}))
 c('connect_pins',{'output_pin':pin(cast,'output','AsBP Guard'),'input_pin':pin(update,'input','self')})
 c('connect_pins',{'output_pin':pin(setter,'output','then'),'input_pin':pin(update,'input','execute')})
 c('compile_blueprint',{'blueprint':{'refPath':'/Game/Animations/ABP_Guard.ABP_Guard'}});done.append('animation notify')
 # Preserve overlap damage for non-guard sword users; guard-held swords use guard-owned hit validation.
 g={'refPath':'/Game/Blueprints/BP_Sword.BP_Sword:EventGraph'}
 event=info({'refPath':g['refPath']+'.K2Node_ComponentBoundEvent_0'})
 damage=info({'refPath':g['refPath']+'.K2Node_CallFunction_0'})
 c('break_pins',{'output_pin':pin(event,'output','then'),'input_pin':pin(damage,'input','execute')})
 parent=info(c('create_node',{'graph':g,'type_id':'Actor|GetAttachParentActor','pos':{'x':80,'y':450}}))
 guard=info(c('create_node',{'graph':g,'type_id':'Utilities|Casting|CastToBP_Guard','pos':{'x':220,'y':256}}))
 c('connect_pins',{'output_pin':pin(event,'output','then'),'input_pin':pin(guard,'input','execute')})
 c('connect_pins',{'output_pin':pin(parent,'output','ReturnValue'),'input_pin':pin(guard,'input','Object')})
 c('connect_pins',{'output_pin':pin(guard,'output','CastFailed'),'input_pin':pin(damage,'input','execute')})
 c('compile_blueprint',{'blueprint':{'refPath':'/Game/Blueprints/BP_Sword.BP_Sword'}});done.append('guard sword overlap gate')
 # Collision overlap no longer competes with authoritative distance checks.
 g={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard:EventGraph'}
 nodes=c('get_node_infos',{'nodes':c('find_nodes',{'graph':g,'title':'','entry_points_only':False})})
 for n in nodes:
  if n['type_id'] in ['AddEvent|OnComponentBeginOverlap(AttackRange)','AddEvent|OnComponentEndOverlap(AttackRange)']:
   for p in n['output_pins']:
    if p['type_id']=='Exec':
     for dest in p['connected_pins']:c('break_pins',{'output_pin':p['pin_id'],'input_pin':dest})
 c('compile_blueprint',{'blueprint':{'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'}})
 return {'compiled_integrations':done}
