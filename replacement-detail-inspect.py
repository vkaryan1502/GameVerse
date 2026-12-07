import unreal,json
out={};by={a.get_actor_label():a for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()}
for key in ['R18_Lower_Exit_Gate','R09_Filing_Cabinet_A_Body_Interactive','R06_Control_Desk_0_Worktop_Interactive']:
 a=by[key];out[key]={'properties':unreal.ToolsetLibrary.get_object_properties(a,['RequiredCode','DoorCode','bIsLocked','DoorType','StorageLabel']),'components':[]}
 for c in a.get_components_by_class(unreal.StaticMeshComponent):
  out[key]['components'].append({'name':c.get_name(),'relative':str(c.get_relative_transform()),'bounds':str(unreal.SystemLibrary.get_component_bounds(c))})
for n in ['game_model_of_almira','computer_table','electric_door_electric_door_key_14mb']:
 m=unreal.load_asset('/Game/SketchFab/'+n+'/StaticMeshes/'+n);out[n]=[str(x.material_interface.get_path_name()) if x.material_interface else None for x in m.static_materials]
out['options']=str(unreal.GeometryScriptCreateNewStaticMeshAssetOptions.__doc__)
open('C:/Users/vk285/Documents/New folder/replacement-details.json','w').write(json.dumps(out,indent=2))
