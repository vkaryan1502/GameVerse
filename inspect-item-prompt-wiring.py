import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.';O='editor_toolset.toolsets.object.ObjectTools.'
def c(t,a):return execute_tool(t,json.dumps(a))['returnValue']
def run():
 r={}
 for name,p in [('sphere','/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase_C:Sphere Collision_GEN_VARIABLE'),('widget','/Game/UI/WBP_Interaction.WBP_Interaction')]:
  if name=='sphere':r[name]=c(O+'get_properties',{'instance':{'refPath':p},'properties':['sphereRadius','relativeLocation','relativeScale3D','bGenerateOverlapEvents','bodyInstance']})
  else:r[name]={'vars':c(B+'list_variables',{'blueprint':{'refPath':p}}),'update':c(B+'read_graph_dsl',{'graph':{'refPath':p+':UpdatePrompt'}})}
 r['init']=c(B+'read_graph_dsl',{'graph':{'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player:InitializeInventorySystems'}})
 return r
