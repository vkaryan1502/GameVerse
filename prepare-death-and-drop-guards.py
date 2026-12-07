import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 p={'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player'};inv={'refPath':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory'}
 for n,t in [('IsDead','bool'),('DeathPoseFinalized','bool'),('DeathStartedAt','float')]:c('add_variable',{'blueprint':p,'name':n,'type_name':t})
 for bp,defs in [(p,{'CanPerformGameplay':[('Allowed','bool',False)],'Die':[],'FinalizeDeathPose':[]}),(inv,{'CanOwnerAct':[('Allowed','bool',False)],'RefreshKeycardMission':[]})]:
  for f,ps in defs.items():
   g=c('add_function_graph',{'blueprint':bp,'graph_name':f})
   for n,t,i in ps:c('add_function_param',{'graph':g,'param_name':n,'param_type':t,'input_param':i})
 for bp in [p,inv]:c('compile_blueprint',{'blueprint':bp})
 return {'death_and_inventory_guards_prepared':True}
