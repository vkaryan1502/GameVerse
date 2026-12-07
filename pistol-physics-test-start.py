import unreal as u,json
from editor_toolset.toolsets.blueprint import BlueprintTools as B
bp=u.load_asset('/Game/Blueprints/Weapons/BP_Pistol');g=u.load_object(None,bp.get_path_name()+':EnableWorldPistolPhysics');r={}
for n in B.find_nodes(g):
 i=B._get_node_info(n)
 if i.type_id.endswith('|SetActorEnableCollision'):
  for p in i.input_pins:
   if p.type_id=='Boolean':B.set_pin_value(p.pin_id,'true')
 if i.type_id.endswith('|SetMassOverrideInKg'):
  for p in i.input_pins:
   if p.name=='bOverrideMass':B.set_pin_value(p.pin_id,'true')
B.compile_blueprint(bp,True);u.EditorAssetLibrary.save_loaded_asset(bp,False)
u.get_editor_subsystem(u.LevelEditorSubsystem).editor_play_simulate()
