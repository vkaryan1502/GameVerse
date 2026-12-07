import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def run():
 bp={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'}
 g=c('add_function_graph',{'blueprint':bp,'graph_name':'SetGuardAITestValue'})
 for n,t in [('Field','string'),('Number','float'),('Flag','bool'),('VectorValue','Vector')]:c('add_function_param',{'graph':g,'param_name':n,'param_type':t,'input_param':True})
 c('add_object_function_param',{'graph':g,'param_name':'ObjectValue','object_class':{'refPath':'/Script/Engine.Actor'},'input_param':True})
 fields={'DetectionValue':('DetectionValue','Number'),'bPlayerDetected':('PlayerDetected','Flag'),'CanSeePlayer':('CanSeePlayer','Flag'),'DetectedActor':('DetectedActor','ObjectValue'),'IsInAttackRange':('IsInAttackRange','Flag'),'NextAttackTime':('NextAttackTime','Number'),'ReturningToPatrol':('ReturningtoPatrol','Flag'),'AttackHitRequested':('AttackHitRequested','Flag'),'HasLastKnownLocation':('HasLastKnownLocation','Flag'),'SearchEndsAt':('SearchEndsAt','Number'),'IsSearching':('IsSearching','Flag'),'LastKnownLoacation':('LastKnownLoacation','VectorValue'),'AttackStartedAt':('AttackStartedAt','Number'),'CanHearNoise':('CanHearNoise','Flag')}
 code='(fn SetGuardAITestValue (Field Number Flag VectorValue ObjectValue) (switch string Field '
 for field,(node,val) in fields.items():code+='(:'+field+' (Variables|Default|Set'+node+' '+val+') (return)) '
 for field,node,val in [('Health','Health','Number'),('IsHidden','IsHidden','Flag'),('IsCrouched','IsCrouched','Flag')]:code+='(:Player'+field+' (bind player (Utilities|Casting|CastToBP_Player :Object (Game|GetPlayerCharacter :PlayerIndex 0))) (Class|BPPlayer|Set'+node+' :self player :'+node+' '+val+') (return)) '
 code+='(:Default (return))))'
 c('write_graph_dsl',{'graph':g,'code':code});c('compile_blueprint',{'blueprint':bp})
 return {'temporary_fixture':True}
