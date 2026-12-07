import unreal as u,json
from editor_toolset.toolsets.blueprint import BlueprintTools as B
U='/Game/Blueprints/Characters/BP_Player';P='/Game/Blueprints/Weapons/BP_Pistol';b=u.load_asset(U);g=u.load_object(None,U+'.BP_Player:DropOwnedPistol')
B.write_graph_dsl(g,'''(fn DropOwnedPistol ()
 (bind allowed (CallFunction|CanPerformGameplay))
 (if (not allowed) (return))
 (if (or (Variables|Default|GetIsInventoryOpen) (Variables|Default|GetIsReadingNote)) (return))
 (bind pistol (Variables|Default|GetEquippedPistol))
 (Utilities|IsValid pistol (:"Is Valid" (Class|BPPistol|DropFromPlayer :self pistol)) (:"Is Not Valid")))''')
pg=u.load_object(None,P+'.BP_Pistol:DropFromPlayer')
for n in B.find_nodes(pg):
 i=B._get_node_info(n)
 if i.type_id.endswith('|vector*vector'):
  for p in i.input_pins:
   if p.name=='B':B.set_pin_value(p.pin_id,'(X=100,Y=100,Z=100)')
for x in [b,u.load_asset(P)]:B.compile_blueprint(x,True);u.EditorAssetLibrary.save_loaded_asset(x,False)
open('C:/Users/vk285/Documents/New folder/pistol-drop-fix.json','w').write(json.dumps({'graph':str(B.read_graph_dsl(g))},indent=2))
u.get_editor_subsystem(u.LevelEditorSubsystem).editor_play_simulate()
