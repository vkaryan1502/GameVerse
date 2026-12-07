import unreal,json
s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
parts={'Lower':((0,-90,92.5),(.32,1.8,1.85)),'Upper':((0,-90,262.5),(.32,1.8,.35)),'Left':((0,-150,215),(.32,.60,.60)),'Right':((0,-30,215),(.32,.60,.60)),'Observation_Glass':((0,-90,215),(.03,.60,.60))}
for a in s.get_all_level_actors():
 n=a.get_actor_label()
 if n.startswith('R17_') and '_Armour_' in n:
  loc,scale=parts[n.split('_Armour_')[1]];c=a.root_component;a.modify();c.modify();c.set_editor_property('relative_location',unreal.Vector(*loc));c.set_editor_property('relative_rotation',unreal.Rotator(0,0,0));c.set_editor_property('relative_scale3d',unreal.Vector(*scale))
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
