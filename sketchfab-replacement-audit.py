import unreal,json,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder');out={'assets':{},'actors':[]}
world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();out['world']=world.get_path_name()
for name in ['led_tv','1b7eff20a86b4cc692bc4222ac1ac252','computer_table','electric_door_electric_door_key_14mb','game_model_of_almira']:
 p='/Game/SketchFab/'+name+'/StaticMeshes/'+name;m=unreal.load_asset(p);b=m.get_bounds();out['assets'][name]={'path':p,'origin':list(b.origin.to_tuple()),'extent':list(b.box_extent.to_tuple())}
for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():
 label=a.get_actor_label()
 if any(s in label.lower() for s in ['monitor','screen','workstation','desk','cabinet','almir','exit','gate']):
  comps=[]
  for c in a.get_components_by_class(unreal.StaticMeshComponent):
   o,e,r=unreal.SystemLibrary.get_component_bounds(c);comps.append({'name':c.get_name(),'mesh':str(c.static_mesh.get_path_name()) if c.static_mesh else None,'origin':list(o.to_tuple()),'extent':list(e.to_tuple()),'transform':str(c.get_world_transform())})
  out['actors'].append({'name':a.get_name(),'label':label,'class':a.get_class().get_path_name(),'location':list(a.get_actor_location().to_tuple()),'components':comps})
(R/'sketchfab-replacement-audit.json').write_text(json.dumps(out,indent=2))

