import unreal,json,traceback
out={}
for label,path in [('inventory','/Game/UI/WBP_Inventory'),('slot','/Game/UI/WBP_InventorySlot')]:
 try:
  w=unreal.load_asset(path); tree=unreal.find_object(w,'WidgetTree')
  out[label]={'tree':str(tree),'root':str(tree.get_editor_property('RootWidget')),'widgets':[str(x) for x in unreal.ObjectIterator(unreal.Widget) if x.get_outer()==tree]}
 except Exception:out[label]=traceback.format_exc()
try:
 s=unreal.load_asset('/Game/Blueprints/Structs/ST_InventoryItem');out['structeditor']=str(s.get_editor_property('EditorData'))
except Exception:out['structerror']=traceback.format_exc()
open(r'C:/Users/vk285/Documents/New folder/editor-inventory-api.json','w').write(json.dumps(out,indent=2))
