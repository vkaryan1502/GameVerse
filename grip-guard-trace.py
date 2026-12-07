import unreal as u,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
o={}
for p in ['/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol','/Game/Blueprints/Weapons/BP_GuardPistol.BP_GuardPistol','/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard']:
 b=u.load_asset(p)
 o[p]={g.get_name():[B._get_node_info(n).type_id for n in B.find_nodes(g) if 'Equip' in B._get_node_info(n).type_id or 'Relative' in B._get_node_info(n).type_id] for g in B.list_graphs(b) if g.get_name() in ['InitializeGuardPistol','EquipGuard','UserConstructionScript','EventGraph']}
(r/'grip-guard-trace.json').write_text(json.dumps(o,indent=2))
w=u.EditorLevelLibrary.get_pie_worlds(False)[0]
gc=u.load_class(None,'/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard_C')
g=next(a for a in u.GameplayStatics.get_all_actors_of_class(w,gc) if a.get_actor_label()=='BP_Guard9')
p=g.get_editor_property('RangedPistol')
p.call_method('EquipGuard',args=(g,))
(r/'grip-guard-recall.txt').write_text(str(p.get_editor_property('root_component').get_editor_property('relative_location')))
