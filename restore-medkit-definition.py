import json
O='editor_toolset.toolsets.object.ObjectTools.'
A='editor_toolset.toolsets.asset.AssetTools.'
def run():
 p={'refPath':'/Game/Blueprints/Items/BP_Medkit.BP_Medkit'}
 data=json.loads(execute_tool(O+'get_properties',json.dumps({'instance':p,'properties':['ItemData']}))['returnValue'])['ItemData']
 data.update({'itemId':'Medkit','displayName':'Medkit','itemType':'Medkit','quantity':1,'canStack':True,'consumable':True,'useValue':50.0,'description':'Restores health. Preserved when health is full.'})
 execute_tool(O+'set_properties',json.dumps({'instance':p,'values':json.dumps({'ItemData':data})}))
 execute_tool(A+'save_assets',json.dumps({'asset_paths':['/Game/Blueprints/Items/BP_Medkit']}))
 return {'medkit_restored':data}
