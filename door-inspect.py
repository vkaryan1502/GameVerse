import json
def run():
 B='editor_toolset.toolsets.blueprint.BlueprintTools.';out={}
 for p in ['/Game/Blueprints/Doors/BP_Door.BP_Door','/Game/Blueprints/Characters/BP_Player.BP_Player']:
  gs=execute_tool(B+'list_graphs',json.dumps({'blueprint':{'refPath':p}}))['returnValue'];out[p]={'graphs':gs}
  for g in gs:
   n=g['refPath'].split(':')[-1]
   if (p.endswith('BP_Door') and n in ['EventGraph','Interact','ToggleDoor','OpenDoor','CloseDoor','UpdateDoorPrompt']) or (p.endswith('BP_Player') and n in ['Interact','TryInteractNearbyItem']):out[p][n]=execute_tool(B+'read_graph_dsl',json.dumps({'graph':g}))['returnValue']
 return out
