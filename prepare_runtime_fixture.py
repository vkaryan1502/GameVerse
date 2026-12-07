import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def call(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bp={'refPath':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory'}
 g=call('add_function_graph',{'blueprint':bp,'graph_name':'SetInventoryTestFixture'})
 for n,t in [('BatteryCount','int'),('MedkitCount','int'),('KeycardCount','int'),('QuestCount','int'),('Power','float'),('CurrentHealth','float')]:
  call('add_function_param',{'graph':g,'param_name':n,'param_type':t,'input_param':True})
 code='''(fn SetInventoryTestFixture (BatteryCount MedkitCount KeycardCount QuestCount Power CurrentHealth)
 (Utilities|Array|Clear (Variables|Default|GetInventoryItems))
 (bind player (Utilities|Casting|CastToBP_Player (Components|GetOwner))
  (:then
   (Class|BPPlayer|SetFlashlightPower :self player :FlashlightPower Power)
   (Class|BPPlayer|SetHealth :self player :Health CurrentHealth)
   (Class|BPPlayer|SetIsFlashlightOn :self player :IsFlashlightOn false)
   (Class|BPPlayer|SetMaxFlashlightPower :self player :MaxFlashlightPower 100.0)
   (Class|BPPlayer|SetMaxHealth :self player :MaxHealth 100.0)
   (Default|CallOnInventoryChanged)
'''
 for variable,label,enum,stack,consume,value in [('BatteryCount','Battery','NewEnumerator1',True,True,25),('MedkitCount','Medkit','NewEnumerator2',True,True,50),('KeycardCount','Keycard','NewEnumerator0',False,False,0),('QuestCount','Quest','NewEnumerator4',True,False,0)]:
  code+='(if (> '+variable+' 0) (CallFunction|AddItem :NewItem (Utilities|Struct|MakeSTInventoryItem "'+label+'" "'+label+'" "'+enum+'" '+variable+' '+str(stack).lower()+' "" '+str(consume).lower()+' '+str(float(value))+' "Test fixture")))\n'
 code+='(Default|CallOnVitalsChanged :self player)) (:CastFailed)))'
 call('write_graph_dsl',{'graph':g,'code':code})
 return {'fixture':'temporary Blueprint test function compiled'}
