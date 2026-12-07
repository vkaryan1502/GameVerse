import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def run():
 bp={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'}
 for n in ['NoiseMinimumStrength','NoiseRefreshInterval','NoiseLocationTolerance']:c('add_variable',{'blueprint':bp,'name':n,'type_name':'float'});c('set_variable_instance_editable',{'blueprint':bp,'variable_name':n,'instance_editable':True})
 c('compile_blueprint',{'blueprint':bp})
 vals={'NoiseMinimumStrength':0.15,'NoiseRefreshInterval':0.75,'NoiseLocationTolerance':150.0}
 ok=execute_tool(O+'set_properties',json.dumps({'instance':bp,'values':json.dumps(vals)}))['returnValue']
 # Own vision sampling is authoritative; avoid a second, unused native sight scan.
 p='/Game/Blueprints/AI/Controller/BP_GuardAIController.BP_GuardAIController_C:AIPerception_GEN_VARIABLE.AISenseConfig_Sight_0'
 sight=execute_tool(O+'set_properties',json.dumps({'instance':{'refPath':p},'values':json.dumps({'bStartsEnabled':False})}))['returnValue']
 return {'noise_tuning_set':ok,'unused_native_sight_disabled':sight}
