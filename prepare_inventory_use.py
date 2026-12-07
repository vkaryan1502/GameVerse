import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
A='editor_toolset.toolsets.actor.ActorTools.'
def call(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 p={'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player'}
 inv={'refPath':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory'}
 for name,typ in [('FlashlightPower','float'),('MaxFlashlightPower','float'),('Health','float'),('MaxHealth','float'),('FlashlightDrainPerSecond','float'),('IsFlashlightOn','bool')]:call('add_variable',{'blueprint':p,'name':name,'type_name':typ})
 call('add_variable',{'blueprint':inv,'name':'LastFailureReason','type_name':'text'})
 call('add_event_dispatcher',{'blueprint':p,'name':'OnVitalsChanged'})
 for bp,functions in [(p,{'RechargeFlashlight':[('Amount','float',True),('Success','bool',False)],'Heal':[('Amount','float',True),('Success','bool',False)],'ToggleFlashlight':[],'DrainFlashlight':[],'InitializeInventorySystems':[],'ApplyHealthDamage':[('Amount','float',True)]}),(inv,{'UseItem':[('Index','int',True),('Success','bool',False)],'DropItem':[('Index','int',True),('Success','bool',False)],'CanUseItem':[('Index','int',True),('CanUse','bool',False)]})]:
  for f,params in functions.items():
   g=call('add_function_graph',{'blueprint':bp,'graph_name':f})
   for n,t,i in params:call('add_function_param',{'graph':g,'param_name':n,'param_type':t,'input_param':i})
 for bp in [p,inv]:call('compile_blueprint',{'blueprint':bp})
 execute_tool(O+'set_properties',json.dumps({'instance':p,'values':json.dumps({'FlashlightPower':100.0,'MaxFlashlightPower':100.0,'Health':100.0,'MaxHealth':100.0,'FlashlightDrainPerSecond':1.0,'IsFlashlightOn':False})}))
 light=execute_tool(A+'add_component',json.dumps({'owner':p,'component_type':{'refPath':'/Script/Engine.SpotLightComponent'},'name':'Flashlight'}))['returnValue']
 return {'light':light,'prepared':True}
