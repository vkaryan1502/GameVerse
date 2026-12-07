import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
def run():
 p='/Game/Blueprints/AI/BP_Guard.BP_Guard'
 r={}
 for f in ['UpdateStealthAI','EvaluateStealthSight']:
  r[f]=execute_tool(B+'read_graph_dsl',json.dumps({'graph':{'refPath':p+':'+f}}))['returnValue']
 r['defaults']=execute_tool(O+'get_properties',json.dumps({'instance':{'refPath':p},'properties':['InstantDetectionRange','CloseRange','FarRange','VisionDotThreshold','MaxDetection','DetectedThreshold','bPlayerDetected']}))['returnValue']
 return r
