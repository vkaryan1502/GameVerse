import unreal,json
s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for a in s.get_all_level_actors():
 n=a.get_actor_label()
 if n.startswith('P9_') and '_Abandoned_Report_' in n:
  i=int(n[-1]);p=a.get_actor_location()
  if 'Workshop' in n:p=unreal.Vector(650+i*15,7070+i*8,88.2+i*.4)
  elif 'Office' in n:p.z=94.2+i*.4
  elif 'Dormitory' in n:p.z=82.2+i*.4
  elif 'Surgery' in n:p.z=276.2+i*.4
  a.set_actor_location(p,False,False)
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
