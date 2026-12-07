import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 g={'refPath':'/Game/UI/WBP_Inventory.WBP_Inventory:BuildDropDialog'}
 return {t:c('find_node_types',{'graph':g,'type_id_filter':t,'context_pins':[]}) for t in ['SetFontSize','SetText','SetAnchors','SetContent','SetBrushColor','SetBackgroundColor','Conv_IntToText','SetAlignment']}
