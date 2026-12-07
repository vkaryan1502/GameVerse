import unreal,json
s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);aa=s.get_all_level_actors();r={}
for a in aa:
 if isinstance(a,unreal.DecalActor) and a.get_actor_label().startswith('P9_Wear_'):
  c=a.decal;sz=c.get_editor_property('decal_size');sz.x=80;c.set_editor_property('decal_size',sz);c.set_editor_property('fade_screen_size',0.0)
  if a.get_actor_label()=='P9_Wear_Lower_Right_North_Floor':r={'size':sz.to_tuple(),'location':a.get_actor_location().to_tuple(),'rotation':str(a.get_actor_rotation()),'visible':c.visible,'material':str(c.decal_material),'scale':a.get_actor_scale3d().to_tuple()}
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False);open('C:/Users/vk285/Documents/New folder/phase9-wear-depth.json','w').write(json.dumps(r,indent=2))
