import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
p='/Game/UI/WBP_NoteReader';bp=unreal.load_asset(p);tree=unreal.find_object(None,p+'.WBP_NoteReader:WidgetTree');root=next(o for o in unreal.ObjectIterator(unreal.CanvasPanel) if o.get_outer()==tree);root.clear_children();t=unreal.TextBlock(outer=tree,name='NoteTitleText');t.set_text('RESEARCH DIRECTIVE');r={}
try:t.set_editor_property('is_variable',True);r['is_variable']='set'
except Exception as e:r['is_variable']=str(e)
s=root.add_child_to_canvas(t);s.set_position(unreal.Vector2D(100,100));s.set_size(unreal.Vector2D(500,80));BT.compile_blueprint(bp);r['status']=str(bp.get_editor_property('status'));r['node_types']=BT.find_node_types(unreal.load_object(None,p+'.WBP_NoteReader:UpdatePrompt'),'NoteTitleText',[]);g=unreal.BlueprintEditorLibrary.add_function_override(bp,'OnPreviewKeyDown');r['keygraph']=str(g)
if g:r['keypins']=[{'type':BT._get_node_info(n).type_id,'in':[q.name for q in BT._get_node_info(n).input_pins],'out':[q.name for q in BT._get_node_info(n).output_pins]} for n in BT.find_nodes(g)];r['key_types']={f:BT.find_node_types(g,f,[]) for f in ['GetKey','Equal(Key)','Handled','Unhandled']}
pathlib.Path('C:/Users/vk285/Documents/New folder/notes-widget-probe2.json').write_text(json.dumps(r,indent=2,default=str))
