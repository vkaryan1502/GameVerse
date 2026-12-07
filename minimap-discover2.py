import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 g={'refPath':'/Game/UI/WBP_GameplayHUD.WBP_GameplayHUD:EventGraph'};r={}
 for n in ['Widget|GetAllWidgetsOfClass','Layout|CanvasSlot|SetZOrder','Variables|Default|GetPlayerReference','Game|ConstructObjectfromClass','Slot|SlotasCanvasSlot']:
  try:r[n]=c('get_node_type_pins',{'graph':g,'type_id':n})
  except Exception as e:r[n]=str(e)
 return r

