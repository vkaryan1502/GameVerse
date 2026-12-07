import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
from editor_toolset.toolsets.object import ObjectTools as OT
R=pathlib.Path('C:/Users/vk285/Documents/New folder');r={'blueprints':{},'controls':{},'placement':[]}
for p in ['/Game/Blueprints/Weapons/BP_Pistol','/Game/Blueprints/Weapons/BP_GuardPistol','/Game/Blueprints/Characters/BP_Player','/Game/Blueprints/AI/AI_Character/BP_Guard','/Game/Blueprints/Components/BPC_Inventory','/Game/UI/WBP_GameplayHUD']:
 b=unreal.load_asset(p);r['blueprints'][p]={'status':str(b.get_editor_property('status')),'functions':[g.get_name() for g in BT.list_graphs(b)]}
g=unreal.load_object(None,'/Game/Blueprints/Characters/BP_Player.BP_Player:EventGraph')
for name in ['IA_FirePistol','IA_ReloadPistol']:
 ns=[BT._get_node_info(n) for n in BT.find_nodes(g) if BT._get_node_info(n).type_id=='Input|EnhancedActionEvents|'+name];r['controls'][name]=[{'outputs':{p.name:len(p.connected_pins) for p in n.output_pins if p.type_id=='Exec'}} for n in ns]
context=unreal.load_asset('/Game/Input/IMC_Default');r['mapping_context']=json.loads(OT.get_properties(context,['default_key_mappings']))
for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():
 if a.get_actor_label().startswith('WeaponSystem_'):r['placement'].append({'label':a.get_actor_label(),'class':a.get_class().get_path_name(),'position':str(a.get_actor_location())})
r['map']=str(unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world().get_path_name());r['saved']=unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True,True);(R/'weapon-final-audit.json').write_text(json.dumps(r,indent=2))

