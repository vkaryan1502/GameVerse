import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
P='/Game/Blueprints/Characters/BP_Player.BP_Player'
C='/Game/Blueprints/Components/BPC_GameplayAudio.BPC_GameplayAudio_C'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def call(action):return '(Class|BPCGameplayAudio|Play'+action+' (Utilities|Casting|CastToBPC_GameplayAudio (Actor|GetComponentByClass self "'+C+'")))'
def run():
 out={}
 for path,name in [(P,'Die'),(P,'ShowInventory'),('/Game/Blueprints/Interactables/BP_InteractiveStorage.BP_InteractiveStorage','ToggleStorage'),('/Game/Blueprints/Doors/BP_Door.BP_Door','OpenDoor')]:
  g={'refPath':path+':'+name};code=c('read_graph_dsl',{'graph':g})
  code=code.replace('|SetbPauseAnims','Class|SkeletalMeshComponent|SetPauseAnims').replace('|SetbShowMouseCursor','Class|PlayerController|SetShowMouseCursor').replace('|GetbIsOpen','Variables|Default|GetIsOpen').replace('|SetbIsOpen','Variables|Default|SetIsOpen')
  if name=='Die':code=code.replace('(Variables|Default|SetIsDead true)','(Variables|Default|SetIsDead true)\n '+call('Death'))
  if name=='ShowInventory':code=code.replace('(Variables|Default|SetIsInventoryOpen true)','(Variables|Default|SetIsInventoryOpen true)\n '+call('Inventory'))
  if name=='ToggleStorage':
   code=code.replace('(Class|BPDoor|UpdateDoorPrompt)','(CallFunction|UpdateDoorPrompt)')
   code=code.rstrip()[:-1]+'\n (if (Variables|Default|GetIsOpen) '+call('Open')+' (else '+call('Close')+')))'
  if name=='OpenDoor':
   code=code.replace('(Variables|Default|SetIsOpen false)','(Variables|Default|SetIsOpen false)\n '+call('Close')).replace('(Variables|Default|SetIsOpen true)','(Variables|Default|SetIsOpen true)\n '+call('Open'))
  c('write_graph_dsl',{'graph':g,'code':code});out[name]=c('read_graph_dsl',{'graph':g})
 return out
