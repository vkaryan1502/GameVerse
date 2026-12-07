import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
P='/Game/Blueprints/Characters/BP_Player.BP_Player';r=[]
def info(n):return BT._get_node_info(n)
def pin(n,d,name=None):
 ps=info(n).input_pins if d=='in' else info(n).output_pins
 return next(p for p in ps if p.name==name) if name else next(p for p in ps if p.type_id=='Exec')
def call(g):return unreal.BlueprintGraphEditor.get_graph_editor(g).add_call_function_node(P+'_C:InteractNearbyDoor')
g=unreal.load_object(None,P+':Interact')
for n in BT.find_nodes(g):
 i=info(n)
 if i.type_id!='Utilities|FlowControl|Branch':continue
 cond=pin(n,'in','Condition')
 if not cond.connected_pins:continue
 source=info(cond.connected_pins[0].node).type_id
 if 'LineTraceByChannel' in source or 'DoesObjectImplementInterface' in source:
  ep=pin(n,'out','else');old=list(ep.connected_pins);new=call(g)
  for t in old:BT.break_pins(ep.pin_id,t)
  BT.connect_pins(ep.pin_id,pin(new,'in').pin_id)
  for t in old:BT.connect_pins(pin(new,'out').pin_id,t)
  r.append(source)
g=unreal.load_object(None,P+':InteractNearbyDoor');e=next(n for n in BT.find_nodes(g) if n.get_class().get_name()=='K2Node_FunctionEntry');ep=pin(e,'out');old=list(ep.connected_pins);clear=BT.create_node(g,'Variables|Default|SetNearbyPromptDoor',unreal.IntPoint(-300,0))
for t in old:BT.break_pins(ep.pin_id,t)
BT.connect_pins(ep.pin_id,pin(clear,'in').pin_id)
for t in old:BT.connect_pins(pin(clear,'out').pin_id,t)
b=unreal.load_asset(P);BT.compile_blueprint(b,True);unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True,True);pathlib.Path('C:/Users/vk285/Documents/New folder/door-fallback-wire-result.json').write_text(json.dumps({'fallbacks':r,'status':str(b.get_editor_property('status'))},indent=2))
