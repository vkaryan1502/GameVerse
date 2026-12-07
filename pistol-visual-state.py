import unreal,json,pathlib
w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];p=unreal.GameplayStatics.get_player_character(w,0);r={}
for label,a in [('player',p)]+[('guard',a) for a in unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard_C'))]:
 r[label]={'class':a.get_class().get_path_name()}
 for n in ['EquippedPistol','RangedPistol','GuardHealth','GuardIsDead','UsePistol','Health']:
  try:r[label][n]=str(a.get_editor_property(n))
  except:pass
 anim=a.get_component_by_class(unreal.SkeletalMeshComponent).get_anim_instance();r[label]['alpha']=str(anim.get_editor_property('PistolPoseAlpha')) if anim else 'no anim'
pathlib.Path('C:/Users/vk285/Documents/New folder/pistol-visual-state.json').write_text(json.dumps(r,indent=2))
