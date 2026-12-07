import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 ws=unreal.EditorLevelLibrary.get_pie_worlds(False);r['worlds']=[w.get_path_name() for w in ws];w=ws[0]
 p=unreal.GameplayStatics.get_player_character(w,0);r['player']=p.get_path_name();r['location']=p.get_actor_location().to_tuple();r['capsule']=[p.capsule_component.get_scaled_capsule_radius(),p.capsule_component.get_scaled_capsule_half_height()];r['step_height']=p.character_movement.get_editor_property('max_step_height')
 r['doors']=[]
 for a in unreal.GameplayStatics.get_all_actors_of_class(w,unreal.Actor):
  if a.get_name().startswith('BP_Door_C_'):
   d={'name':a.get_name(),'locked':a.get_editor_property('bIsLocked')};a.call_method('OpenDoor',args=());r['doors'].append(d)
 r['pie_actors']=len(unreal.GameplayStatics.get_all_actors_of_class(w,unreal.Actor))
except Exception:r['error']=traceback.format_exc()
open(R+'phase2-pie-initial.json','w').write(json.dumps(r,indent=2))
