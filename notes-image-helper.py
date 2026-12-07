import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
W='/Game/UI/WBP_NoteReader.WBP_NoteReader';b=unreal.load_asset(W);g=BT.add_function_graph(b,'ApplyNoteImage');ns=BT.find_nodes(g);entry=next(n for n in ns if n.get_class().get_name()=='K2Node_FunctionEntry')
for n in list(ns):
 if n!=entry:BT.delete_node(n)
def pin(n,d,name=None):
 i=BT._get_node_info(n);ps=i.input_pins if d=='in' else i.output_pins;return next(p for p in ps if p.name==name) if name else next(p for p in ps if p.type_id=='Exec')
image=BT.create_node(g,'Variables|Default|GetDocumentImage',unreal.IntPoint(0,200));current=BT.create_node(g,'Variables|Default|GetCurrentNote',unreal.IntPoint(0,400));texture=BT.create_node(g,'Class|BPInteractableNote|GetNoteImage',unreal.IntPoint(250,400));call=unreal.BlueprintGraphEditor.get_graph_editor(g).add_call_function_node('/Script/UMG.Image:SetBrushFromTexture')
for a,z in [(pin(entry,'out'),pin(call,'in')),(pin(image,'out','DocumentImage'),pin(call,'in','self')),(pin(current,'out','CurrentNote'),pin(texture,'in','self')),(pin(texture,'out','NoteImage'),pin(call,'in','Texture'))]:BT.connect_pins(a.pin_id,z.pin_id)
BT.compile_blueprint(b);pathlib.Path('C:/Users/vk285/Documents/New folder/notes-image-helper.json').write_text(json.dumps({'status':str(b.get_editor_property('status'))}))
