import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 g={'refPath':'/Game/UI/WBP_GameplayHUD.WBP_GameplayHUD:EventGraph'}
 r={}
 for n in ['Appearance|SetBrushfromTexture','Widget|Panel|AddChild','Layout|SizeBox|SetWidthOverride','Layout|SizeBox|SetHeightOverride','Layout|CanvasSlot|SetOffsets','Layout|CanvasSlot|SetAlignment','Widget|SetVisibility']:
  try:r[n]=c('get_node_type_pins',{'graph':g,'type_id':n})
  except Exception as e:r[n]=str(e)
 for word in ['WidthOverride','HeightOverride','SlotAsCanvasSlot','GetGameplayHUD','GameplayHUD','HUDReference']:
  r[word]=c('find_node_types',{'graph':g,'type_id_filter':word,'context_pins':[]})
 return r
