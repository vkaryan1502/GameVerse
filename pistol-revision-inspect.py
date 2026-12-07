import json
def run():
 B='editor_toolset.toolsets.blueprint.BlueprintTools.';out={}
 for base,names in [('/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard',['PumpStealthAI','UpdateStealthAI','TickGuardAttack','TryStartAttack','InitializeGuardPistol']),('/Game/Animations/ABP_Player.ABP_Player',['AnimGraph']),('/Game/Animations/ABP_Guard.ABP_Guard',['AnimGraph'])]:
  for name in names:
   p=base+':'+name;out[p]=execute_tool(B+'read_graph_dsl',json.dumps({'graph':{'refPath':p}}))['returnValue']
 return out
