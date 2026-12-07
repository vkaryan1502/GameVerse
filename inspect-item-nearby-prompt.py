import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.';A='editor_toolset.toolsets.actor.ActorTools.'
def c(t,a):return execute_tool(t,json.dumps(a))['returnValue']
def run():
 r={}
 for name,path,fs in [('item','/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase',['EventGraph','ConfigureWorldDrop']),('player','/Game/Blueprints/Characters/BP_Player.BP_Player',['EventGraph','UpdateInteractionPrompt','Interact']),('door','/Game/Blueprints/Doors/BP_Door.BP_Door',['UpdateDoorPrompt'])]:
  r[name]={'vars':c(B+'list_variables',{'blueprint':{'refPath':path}}),'graphs':{f:c(B+'read_graph_dsl',{'graph':{'refPath':path+':'+f}}) for f in fs}}
 r['item_components']=c(A+'get_components',{'actor':{'refPath':'/Game/Blueprints/Items/BP_ItemBase.Default__BP_ItemBase_C'}})
 return r
