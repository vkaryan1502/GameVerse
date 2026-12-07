import unreal,json,traceback
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
R='C:/Users/vk285/Documents/New folder/';out={}
try:
 bp=unreal.load_asset('/Game/UI/WBP_MainMenu');g=unreal.load_object(None,bp.get_path_name()+':EventGraph')
 ev=BT.add_event(bp,'Construct',unreal.IntPoint(0,0));call=BT.create_node(g,'CallFunction|BuildMenu',unreal.IntPoint(350,0))
 ni=BT._get_node_info(ev);ci=BT._get_node_info(call)
 BT.connect_pins(next(p.pin_id for p in ni.output_pins if p.type_id=='Exec'),next(p.pin_id for p in ci.input_pins if p.name=='execute'))
 BT.compile_blueprint(bp);cdo=unreal.get_default_object(bp.generated_class());cdo.set_editor_property('GameplayLevel','Underground_city_lvl');cdo.set_editor_property('MenuLevel','LVL_MainMenu');unreal.EditorAssetLibrary.save_loaded_asset(bp,False)
 out={'status':str(bp.get_editor_property('status'))}
except Exception:out={'error':traceback.format_exc()}
open(R+'menu-construct-result.json','w').write(json.dumps(out,indent=2))
