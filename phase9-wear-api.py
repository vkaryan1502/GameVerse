import unreal,json
m=unreal.load_asset('/Game/Maps/Underground_City_Geometry/M_Facility_Localized_Grime_Decal');r={}
for cl in ['MaterialExpressionTextureSample','MaterialExpressionMultiply','MaterialExpressionOneMinus']:
 r[cl]=[]
 for i in range(30):
  o=unreal.find_object(m,cl+'_'+str(i))
  if o:r[cl].append({'name':o.get_name(),'inputs':list(unreal.MaterialEditingLibrary.get_material_expression_input_names(o))})
s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);aa=s.get_all_level_actors();a=next(a for a in aa if a.get_actor_label()=='P9_Wear_Lower_Right_North_Floor');f=next(a for a in aa if a.get_actor_label()=='Floor_Lower_Right_North');r['receives_decals']=f.static_mesh_component.receives_decals;r['bounds']=[v.to_tuple() for v in a.get_actor_bounds(False)];open('C:/Users/vk285/Documents/New folder/phase9-wear-api.json','w').write(json.dumps(r,indent=2))

