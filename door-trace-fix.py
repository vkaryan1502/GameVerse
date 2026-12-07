import unreal,json,pathlib,shutil
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
R=pathlib.Path('C:/Users/vk285/Documents/New folder');src=pathlib.Path('C:/Users/vk285/Documents/Shadow_Escape/Content/Blueprints/Characters/BP_Player.uasset');shutil.copy2(src,R/'BP_Player_before_door_trace_fix.uasset');g=unreal.load_object(None,'/Game/Blueprints/Characters/BP_Player.BP_Player:Interact');r=[]
for n in BT.find_nodes(g):
 i=BT._get_node_info(n)
 if 'LineTraceByChannel' in i.type_id:
  p=next(p for p in i.input_pins if p.name=='bIgnoreSelf');BT.set_pin_value(p.pin_id,'true');r.append(n.get_path_name())
b=unreal.load_asset('/Game/Blueprints/Characters/BP_Player');BT.compile_blueprint(b,True);unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True,True);(R/'door-trace-fix-result.json').write_text(json.dumps({'fixed':r,'status':str(b.get_editor_property('status'))},indent=2))
