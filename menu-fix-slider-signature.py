import unreal,json
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
bp=unreal.load_asset('/Game/UI/WBP_MainMenu');out={}
for kind in ['real','float','double']:
 t=unreal.BlueprintEditorLibrary.get_basic_type_by_name(kind);out[kind]=str(t)
for name in ['SetMasterVolume','SetMusicVolume','SetSFXVolume']:
 g=unreal.load_object(None,bp.get_path_name()+':'+name)
 BT.remove_function_param(g,'Value',True)
 unreal.BlueprintGraphEditor.get_graph_editor(g).add_graph_input_parameter('Value',unreal.BlueprintEditorLibrary.get_basic_type_by_name('float'))
unreal.BlueprintEditorLibrary.compile_blueprint(bp)
open('C:/Users/vk285/Documents/New folder/menu-slider-signature-result.json','w').write(json.dumps(out,indent=2))
