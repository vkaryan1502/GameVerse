import json
A='editor_toolset.toolsets.actor.ActorTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
S='editor_toolset.toolsets.scene.SceneTools.'
def run():
 actors=execute_tool(S+'find_actors',json.dumps({'name':'','tag':'','collision_channels':[],'actor_type':{'refPath':'/Game/Blueprints/Items/BP_Medkit.BP_Medkit_C'}}))['returnValue']
 out=[]
 for a in actors:
  cs=execute_tool(A+'get_components',json.dumps({'actor':a,'component_type':{'refPath':'/Script/Engine.StaticMeshComponent'}}))['returnValue']
  out.append({'actor':a,'components':[{'component':c,'properties':execute_tool(O+'get_properties',json.dumps({'instance':c,'properties':['relativeScale3D','relativeLocation','staticMesh']}))['returnValue']} for c in cs]})
 return {'instances':out,'item_data':execute_tool(O+'get_properties',json.dumps({'instance':{'refPath':'/Game/Blueprints/Items/BP_Medkit.BP_Medkit'},'properties':['ItemData','New Mesh']}))['returnValue']}
