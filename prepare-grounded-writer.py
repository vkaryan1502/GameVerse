from pathlib import Path
p=Path('apply-grounded-drops-editor.py')
s=p.read_text()
setup='''invbp=unreal.load_asset('/Game/Blueprints/Components/BPC_Inventory')
g=BT.add_function_graph(invbp,'SpawnDropPickup')
if len(BT._get_node_info(BT.find_nodes(g)[0]).output_pins)<3:
 BT.add_struct_function_param(g,'Data',unreal.load_object(None,'/Game/Blueprints/Structs/ST_InventoryItem.ST_InventoryItem'),True)
 BT.add_struct_function_param(g,'Location',unreal.Vector.static_struct(),True)
 BT.add_object_function_param(g,'Pickup',unreal.load_class(None,'/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase_C'),False)
BT.compile_blueprint(invbp)
'''
s=s.replace("job=json.load",setup+"job=json.load")
p.write_text(s)
