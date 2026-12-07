import unreal,json
s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);a=next(a for a in s.get_all_level_actors() if a.get_actor_label()=='Facility_Door_Control_Lab');r={}
for n in dir(a):
 if any(k in n.lower() for k in ['door','frame','mesh']):
  try:r[n]=str(a.get_editor_property(n))
  except:pass
json.dump(r,open('C:/Users/vk285/Documents/New folder/placement-door-properties.json','w'),indent=2)
