import unreal as u,pathlib,json
from editor_toolset.toolsets.blueprint import BlueprintTools as B
p='/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol'
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
bp=u.load_asset(p)
g=u.load_object(None,p+':ConsumeGuardRound')
n=next(n for n in B.find_nodes(g) if 'SetTimerbyFunctionName' in B._get_node_info(n).type_id)
pin=next(x for x in B._get_node_info(n).input_pins if x.name=='Time')
for source in pin.connected_pins:B.break_pins(source,pin.pin_id)
B.set_pin_value(pin.pin_id,'2.23')
B.compile_blueprint(bp,True)
assert u.EditorAssetLibrary.save_loaded_asset(bp,False)
(r/'pistol-guard-reload-timer.json').write_text(json.dumps({'seconds':float(B.get_pin_value(pin.pin_id))}))
