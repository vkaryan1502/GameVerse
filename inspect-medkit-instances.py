import json
S='editor_toolset.toolsets.scene.SceneTools.'
A='editor_toolset.toolsets.actor.ActorTools.'
def run():
 actors=execute_tool(S+'find_actors',json.dumps({'name':'','tag':'','collision_channels':[],'actor_type':{'refPath':'/Game/Blueprints/Items/BP_Medkit.BP_Medkit_C'}}))['returnValue']
 return {'actors':[{'actor':a,'transform':execute_tool(A+'get_actor_transform',json.dumps({'actor':a}))['returnValue']} for a in actors]}
