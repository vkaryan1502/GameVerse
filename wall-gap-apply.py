import unreal,json
R='C:/Users/vk285/Documents/New folder/';by={a.get_actor_label():a for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()};before=json.load(open(R+'wall-gap-before.json'));out=[]
with unreal.ScopedEditorTransaction('Close control lab wall junction gap'):
 for b in before:
  if b['label']=='Facility_Partition_Control_Lab_B':continue
  a=by[b['label']];trim=b['label'].startswith('Facility_');lo=list(b['min']);hi=list(b['max']);hi[0]=-1365 if trim else -1367;lo[1]=2277 if trim else 2279
  p=unreal.Vector(*[(lo[i]+hi[i])/2 for i in range(3)]);sc=unreal.Vector(*[(hi[i]-lo[i])/100 for i in range(3)]);a.modify();a.set_actor_scale3d(sc);a.set_actor_location(p,False,True);o,e=a.get_actor_bounds(False);out.append({'label':a.get_actor_label(),'min':list((o-e).to_tuple()),'max':list((o+e).to_tuple())})
unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True,False);json.dump({'changed':out,'saved':True},open(R+'wall-gap-applied.json','w'),indent=2)
