import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def run():
 code='''(fn ConstructionScript ()
 (bind (id label category count stack icon consumable usevalue description) (Utilities|Struct|BreakSTInventoryItem (Variables|Default|GetItemData)))
 (if (<= usevalue 0.0)
  (Variables|Default|SetItemData (Utilities|Struct|MakeSTInventoryItem id label category count stack icon true 25.0 description))
  (else (Variables|Default|SetItemData (Utilities|Struct|MakeSTInventoryItem id label category count stack icon true usevalue description)))))'''
 execute_tool(B+'write_graph_dsl',json.dumps({'graph':{'refPath':'/Game/Blueprints/Items/BP_Battery.BP_Battery:UserConstructionScript'},'code':code}))
 execute_tool('editor_toolset.toolsets.object.ObjectTools.set_properties',json.dumps({'instance':{'refPath':'/Game/UI/WBP_Inventory.WBP_Inventory'},'values':json.dumps({'bIsFocusable':True,'SelectedItemIndex':-1})}))
 return {'battery_legacy_fields':'filled without changing quantity, identity, icon, or stacking','inventory_focus':True}
