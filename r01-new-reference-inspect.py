import unreal,json,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder');w=unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/Underground_city_lvl');s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);out={'map':w.get_path_name(),'actors':[]}
for a in s.get_all_level_actors():
 n=a.get_actor_label();p=a.get_actor_location()
 if n.startswith('R01_') or (-3100<p.x<0 and -6700<p.y<-3500 and n.startswith(('Floor_','Ceiling_','Wall_','Stair_','Door_'))):
  o,e=a.get_actor_bounds(False);out['actors'].append({'name':a.get_name(),'label':n,'class':a.get_class().get_path_name(),'p':list(p.to_tuple()),'min':list((o-e).to_tuple()),'max':list((o+e).to_tuple())})
(R/'r01-new-reference-inspection.json').write_text(json.dumps(out,indent=2))
