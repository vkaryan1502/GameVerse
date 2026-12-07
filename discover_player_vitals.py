import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def call(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 g={'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player:RechargeFlashlight'};out={}
 for f in ['Flashlight','SetVisibility','OnVitalsChanged','SetTimerbyFunctionName','DisableMovement']:
  ts=call('find_node_types',{'graph':g,'type_id_filter':f,'context_pins':[]});out[f]=[t for t in ts if not t.startswith('Class|')]
 return out
