import unreal,json,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder');sub=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);out=[]
selected=list(sub.get_selected_level_actors());names={a.get_name() for a in selected}
for a in sub.get_all_level_actors():
 label=a.get_actor_label()
 if a.get_name() in names or label.startswith(('R03_East_Observation_3','R03_Z13_A-03')):
  o,e=a.get_actor_bounds(False);out.append({'name':a.get_name(),'label':label,'location':list(a.get_actor_location().to_tuple()),'rotation':str(a.get_actor_rotation()),'bounds_origin':list(o.to_tuple()),'extent':list(e.to_tuple())})
(R/'room03-glass-inspection.json').write_text(json.dumps(out,indent=2))
