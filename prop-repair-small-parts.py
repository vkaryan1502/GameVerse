import unreal,json
R='C:/Users/vk285/Documents/New folder/';s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);by={a.get_actor_label():a for a in s.get_all_level_actors()};before=json.load(open(R+'prop-repair-before.json'));moved=[]
for a0 in before:
 l=a0['label'];x,y,z=a0['position'];dz=None
 if l.startswith('R12_Specimen_Cap_'):dz=-1.3
 if l.startswith('R12_Ref_Rivet_') and any(abs(x-cx)<45 and abs(y-cy)<20 and 280<z<335 for cx,cy in [(-1660,6200),(-1420,7050)]):dz=-13.3
 if dz is not None:
  a=by[l];a.modify();a.set_actor_location(unreal.Vector(x,y,z+dz),False,True);moved.append(l)
a=by['R09_Filing_Cabinet_A_Body_Interactive'];pivot=next(c for c in a.get_components_by_class(unreal.SceneComponent) if c.get_name()=='DoorPivot');pivot.set_relative_rotation(unreal.Rotator(),False,True)
unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True,True);json.dump({'moved':moved,'saved':True},open(R+'prop-repair-small-parts.json','w'),indent=2)
