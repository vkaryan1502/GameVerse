import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
P='/Game/Blueprints/Characters/BP_Player.BP_Player'
C='/Game/Blueprints/Components/BPC_GameplayAudio.BPC_GameplayAudio_C'
def c(n,a):
 r=execute_tool(B+n,json.dumps(a))
 return r.get('returnValue')
def call(action):return '(Class|BPCGameplayAudio|Play'+action+' (Utilities|Casting|CastToBPC_GameplayAudio (Actor|GetComponentByClass self "'+C+'")))'
def run():
 out={}
 for path in ['/Game/Blueprints/Interactables/BP_InteractiveStorage.BP_InteractiveStorage','/Game/Blueprints/Doors/BP_Door.BP_Door','/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard']:
  execute_tool('editor_toolset.toolsets.actor.ActorTools.add_component',json.dumps({'owner':{'refPath':path},'component_type':{'refPath':C},'name':'GameplayAudio'}))
  c('compile_blueprint',{'blueprint':{'refPath':path}})
 for name in ['Heal','ApplyHealthDamage','Die','ShowInventory']:
  g={'refPath':P+':'+name};code=c('read_graph_dsl',{'graph':g});out[name+'Before']=code
  if name=='Heal':code=code.replace('(return true)',call('Heal')+'\n        (return true)')
  if name=='ApplyHealthDamage':code=code.replace('(Default|CallOnVitalsChanged)',call('Damage')+'\n        (Default|CallOnVitalsChanged)')
  if name=='Die':code=code.replace('(Variables|Default|SetIsDead true)','(Variables|Default|SetIsDead true)\n    '+call('Death'))
  if name=='ShowInventory':code=code.replace('(Variables|Default|SetIsInventoryOpen true)','(Variables|Default|SetIsInventoryOpen true)\n    '+call('Inventory'))
  c('write_graph_dsl',{'graph':g,'code':code});out[name+'After']=c('read_graph_dsl',{'graph':g})
 for path,name in [('/Game/Blueprints/Interactables/BP_InteractiveStorage.BP_InteractiveStorage','ToggleStorage'),('/Game/Blueprints/Doors/BP_Door.BP_Door','OpenDoor')]:
  g={'refPath':path+':'+name};code=c('read_graph_dsl',{'graph':g});out[name+'Before']=code
  if name=='ToggleStorage':
   code=code.replace('(Class|BPDoor|UpdateDoorPrompt)','(CallFunction|UpdateDoorPrompt)')
   code=code.rstrip()[:-1]+'\n (if (Variables|Default|GetIsOpen) '+call('Open')+' (else '+call('Close')+')))'
  else:
   code=code.replace('(|SetbIsOpen false)','(|SetbIsOpen false)\n '+call('Close')).replace('(|SetbIsOpen true)','(|SetbIsOpen true)\n '+call('Open'))
  c('write_graph_dsl',{'graph':g,'code':code});out[name+'After']=c('read_graph_dsl',{'graph':g})
 return out
