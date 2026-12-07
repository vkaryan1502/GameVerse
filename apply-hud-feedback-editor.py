import unreal,json,traceback
import toolset_registry
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
from editor_toolset.toolsets import blueprint_dsl
ROOT='C:/Users/vk285/Documents/New folder/'
job=json.load(open(ROOT+'hud-feedback-job.json'))
report={}
pending=[]
def create(graph,type_id,pos):
 if type_id.startswith("Handler|"):
  node=BT.create_node(graph,"EventDispatchers|CreateEvent",pos);pending.append((node,type_id.split("|",1)[1]));return node
 if type_id in job.get('functions',{}):
  editor=unreal.BlueprintGraphEditor.get_graph_editor(graph)
  node=editor.add_call_function_node(job['functions'][type_id]);node.set_node_pos(pos);return node
 return BT.create_node(graph,type_id,pos)
def write(path,code):
 graph=unreal.load_object(None,path)
 with toolset_registry.tool_raising_exceptions():
  blueprint_dsl.Transpiler(graph,create,BT.connect_pins,BT._get_node_info,BT.set_pin_value,lambda g:BT.find_nodes(g),delete_node_fn=BT.delete_node,find_node_types_fn=lambda f:BT.find_node_types(graph,f)).transpile(code)
  for node,function in pending:
   info=BT._get_node_info(node)
   candidates=[]
   for other in BT.find_nodes(graph):
    oi=BT._get_node_info(other)
    if other.get_class().get_name() in ['K2Node_AddDelegate','K2Node_RemoveDelegate']:
     dp=next((p for p in oi.input_pins if p.name=='Delegate'),None)
     if dp and not dp.connected_pins:
      candidates.append((abs(oi.position.x-info.position.x)+abs(oi.position.y-info.position.y)*100,dp))
   if not candidates: raise RuntimeError('No delegate binding for '+function)
   target=min(candidates,key=lambda c:c[0])[1]
   source=next(p for p in info.output_pins if p.name=='OutputDelegate')
   BT.connect_pins(source.pin_id,target.pin_id)
   BT.set_create_event_function(node,function)
  pending.clear()
  BT.compile_blueprint(graph.get_outer())
for path,code in job.get('graphs',{}).items():
 try:write(path,code);report[path]='compiled'
 except Exception:report[path]=traceback.format_exc();break
for label,path in job.get('inspect_widgets',{}).items():
 try:
  bp=unreal.load_asset(path);tree=unreal.find_object(bp,'WidgetTree')
  report[label]=[{'name':x.get_name(),'class':x.get_class().get_path_name()} for x in unreal.ObjectIterator(unreal.Widget) if x.get_outer()==tree]
 except Exception:report[label]=traceback.format_exc()
open(ROOT+'hud-feedback-result.json','w').write(json.dumps(report,indent=2))




try:
 g=unreal.load_object(None,'/Game/UI/WBP_GameplayHUD.WBP_GameplayHUD:InitializeHUD')
 nodes=BT.find_nodes(g);infos={n.get_path_name():BT._get_node_info(n) for n in nodes}
 entry=next(i for p,i in infos.items() if 'K2Node_FunctionEntry_' in p)
 seen=set();queue=[entry]
 while queue:
  i=queue.pop(0)
  if i.node.get_path_name() in seen:continue
  seen.add(i.node.get_path_name())
  for pin in i.output_pins:
   if pin.type_id=='Exec':
    for target in pin.connected_pins:
     queue.append(infos[target.node.get_path_name()])
 active=next(i for p,i in infos.items() if p in seen and i.type_id.endswith('SetHUDInitialized'))
 inputpin=next(p for p in active.input_pins if p.name=='execute')
 prior=inputpin.connected_pins[0]
 bind=BT.create_node(g,'Default|BindEventtoOnInventoryFeedback',unreal.IntPoint(4000,6000))
 delegate=BT.create_node(g,'EventDispatchers|CreateEvent',unreal.IntPoint(4000,6300))
 getter=BT.create_node(g,'Variables|Default|GetInventoryReference',unreal.IntPoint(3800,6500))
 bi=BT._get_node_info(bind);di=BT._get_node_info(delegate);gi=BT._get_node_info(getter)
 def p(info,side,name):return next(x.pin_id for x in getattr(info,side) if x.name==name)
 BT.break_pins(prior,inputpin.pin_id)
 BT.connect_pins(prior,p(bi,'input_pins','execute'))
 BT.connect_pins(p(bi,'output_pins','then'),inputpin.pin_id)
 BT.connect_pins(gi.output_pins[0].pin_id,p(bi,'input_pins','self'))
 BT.connect_pins(p(di,'output_pins','OutputDelegate'),p(bi,'input_pins','Delegate'))
 BT.set_create_event_function(delegate,'ShowInventoryFeedback')
 BT.compile_blueprint(g.get_outer())
 report['feedback_binding']='compiled'
except Exception:report['feedback_binding']=traceback.format_exc()
open(ROOT+'hud-feedback-result.json','w').write(json.dumps(report,indent=2))
