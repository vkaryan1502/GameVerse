import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];p=unreal.GameplayStatics.get_player_character(w,0);g=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard_C'))[0];gun=p.get_editor_property('EquippedPistol');r={'playerhealth':p.get_editor_property('Health'),'guard':{},'gun':{},'flow':{}}
for o,k,names in [(g,'guard',['UsePistol','GuardIsDead','GuardHealth','CanSeePlayer','bPlayerDetected','IsSearching','IsInspecting','RangedAttackRange','IsAttacking']),(gun,'gun',['Damage','CurrentMagazineAmmo','InfiniteAmmo'])]:
 for n in names:r[k][n]=str(o.get_editor_property(n))
for path in ['/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol:TryFire','/Game/Blueprints/Characters/BP_Player.BP_Player:FireEquippedPistol','/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard:UpdateStealthAI','/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard:TickGuardAttack']:
 ns=BT.find_nodes(unreal.load_object(None,path));r['flow'][path]=[{'type':BT._get_node_info(n).type_id,'exec':[{'pin':q.name,'targets':[p.node.get_path_name() for p in q.connected_pins]} for q in BT._get_node_info(n).output_pins if q.type_id=='Exec']} for n in ns if n.get_class().get_name()=='K2Node_FunctionEntry' or any(s in BT._get_node_info(n).type_id for s in ['ApplyDamage','TickGuardAttack','TryRangedAttack'])]
pathlib.Path('C:/Users/vk285/Documents/New folder/pistol-revision-combat-probe.json').write_text(json.dumps(r,indent=2))
