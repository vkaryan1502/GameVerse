import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
def run():
 out={}
 for name,typ,value,description in [('BP_Battery','Battery',25.0,'Restores flashlight power. Preserved when the flashlight is full.'),('BP_Medkit','Medkit',50.0,'Restores health. Preserved when health is full.')]:
  p={'refPath':'/Game/Blueprints/Items/'+name+'.'+name}
  data=json.loads(execute_tool(O+'get_properties',json.dumps({'instance':p,'properties':['ItemData']}))['returnValue'])['ItemData']
  if data['itemId']=='None':data.update({'itemId':typ,'displayName':typ,'quantity':1,'canStack':True})
  data.update({'itemType':typ,'consumable':True,'useValue':value,'description':description})
  execute_tool(O+'set_properties',json.dumps({'instance':p,'values':json.dumps({'ItemData':data})}))
  out[name]=execute_tool(B+'list_graphs',json.dumps({'blueprint':p}))['returnValue']
 execute_tool(B+'add_struct_function_param',json.dumps({'graph':{'refPath':'/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase:ConfigureWorldDrop'},'param_name':'Data','struct_type':{'refPath':'/Game/Blueprints/Structs/ST_InventoryItem.ST_InventoryItem'},'input_param':True}))
 return out
