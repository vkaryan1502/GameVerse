import unreal as u,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
p='/Game/Blueprints/Characters/BP_Player.BP_Player'
g=u.load_object(None,p+':Interact')
o={'nodes':[(n.get_name(),B._get_node_info(n).type_id) for n in B.find_nodes(g)],'types':{k:list(B.find_node_types(g,k,[])) for k in ['SphereTraceByChannel','DotProduct','GetActorForwardVector','GetDistanceTo','MontageIsPlaying','PlaySlotAnimationAsDynamicMontage']},'assets':{}}
for path in ['/Game/Characters/Mannequins/Anims/Unarmed/Attack/MM_Attack_01_Montage','/Game/Animations/Animations/Interactions/Takedowns/M_relaxed_takedown_stand_B_A_']:
 a=u.load_asset(path)
 if a:o['assets'][path]={'skeleton':str(a.get_editor_property('skeleton')),'duration':a.get_play_length()}
(r/'player-close-combat-probe.json').write_text(json.dumps(o,indent=2))


