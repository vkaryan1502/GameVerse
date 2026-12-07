import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def run():
 out={}
 for n in ['BTD_PlayerDetected','BTD_CanHearNoise','BTD_HasMoreSearchPoints','BTD_IsSuspicious']:
  p='/Game/Blueprints/AI/CustomeDecorator/'+n+'.'+n+':PerformConditionCheckAI'
  out[n]=execute_tool(B+'read_graph_dsl',json.dumps({'graph':{'refPath':p}}))['returnValue']
 g={'refPath':'/Game/Blueprints/AI/Tasks/BTT_SearchArea.BTT_SearchArea:EventGraph'}
 for n in ['AI|Navigation|MovetoLocation','AI|Navigation|GetMoveStatus']:
  out[n]=execute_tool(B+'get_node_type_pins',json.dumps({'graph':g,'type_id':n}))['returnValue']
 return out
