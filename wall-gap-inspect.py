import unreal,json
R='C:/Users/vk285/Documents/New folder/';names=['Wall_Elevated_Left_Chambers_041','Facility_Crown_Wall_Elevated_Left_Chambers_041','Facility_Plinth_Wall_Elevated_Left_Chambers_041','Facility_Partition_Control_Lab_B'];r=[]
for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():
 if a.get_actor_label() in names:
  o,e=a.get_actor_bounds(False);r.append({'label':a.get_actor_label(),'position':list(a.get_actor_location().to_tuple()),'scale':list(a.get_actor_scale3d().to_tuple()),'min':list((o-e).to_tuple()),'max':list((o+e).to_tuple())})
json.dump(r,open(R+'wall-gap-before.json','w'),indent=2)
