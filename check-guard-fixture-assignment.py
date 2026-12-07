import unreal,json,traceback
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world();p=unreal.GameplayStatics.get_player_character(w,0);g=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/AI/BP_Guard.BP_Guard_C'))[-1];r={}
for n,v in [('DetectionValue',100.0),('bPlayerDetected',True),('CanSeePlayer',True),('DetectedActor',p),('IsInAttackRange',True),('NextAttackTime',0.0),('IsAttacking',False),('AttackHitRequested',False)]:
 try:g.set_editor_property(n,v);r[n]='set'
 except Exception:r[n]=traceback.format_exc()
open('C:/Users/vk285/Documents/New folder/guard-fixture-assignment.json','w').write(json.dumps(r,indent=2))
