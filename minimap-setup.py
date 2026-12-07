import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bp={'refPath':'/Game/UI/WBP_GameplayHUD.WBP_GameplayHUD'}
 vs=c('list_variables',{'blueprint':bp})
 for n,cls in [('FacilityMapRoot','CanvasPanel'),('FacilityPlayerMarkerSlot','CanvasPanelSlot')]:
  if n not in vs:c('add_object_variable',{'blueprint':bp,'name':n,'object_class':{'refPath':'/Script/UMG.'+cls}})
 for n in ['FacilityMapConstructed','FacilityMapVisible']:
  if n not in vs:c('add_variable',{'blueprint':bp,'name':n,'type_name':'bool'})
 for n in ['BuildFacilityMap','ToggleFacilityMap','UpdateFacilityMap']:c('add_function_graph',{'blueprint':bp,'graph_name':n})
 c('compile_blueprint',{'blueprint':bp})
 return {'ready':True}
