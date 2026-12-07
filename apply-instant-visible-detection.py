import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
S='editor_toolset.toolsets.scene.SceneTools.'
A='editor_toolset.toolsets.asset.AssetTools.'
def call(tool,args):return execute_tool(tool,json.dumps(args))['returnValue']
def run():
 bp={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'}
 actors=call(S+'find_actors',{'name':'','tag':'','collision_channels':[],'actor_type':{'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard_C'}})
 result={'placed':{},'range_cm':200,'visibility_logic':'Existing EvaluateStealthSight gate retained'}
 result['class_set']=call(O+'set_properties',{'instance':bp,'values':json.dumps({'InstantDetectionRange':200.0})})
 for actor in actors:
  previous=json.loads(call(O+'get_properties',{'instance':actor,'properties':['InstantDetectionRange','CloseRange']}))
  near=max(0.0,previous['CloseRange'])
  ok=call(O+'set_properties',{'instance':actor,'values':json.dumps({'InstantDetectionRange':near})})
  result['placed'][actor['refPath']]={'previous':previous,'updated':ok,'instant_range':near}
 call(B+'compile_blueprint',{'blueprint':bp})
 result['readback']=json.loads(call(O+'get_properties',{'instance':bp,'properties':['InstantDetectionRange','CloseRange']}))
 assets=[bp['refPath']]
 if actors:assets.append('/Game/Maps/LVL_Facility')
 result['saved']=call(A+'save_assets',{'asset_paths':assets})
 return result
