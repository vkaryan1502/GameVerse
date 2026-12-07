import unreal as u,json,collections
u.EditorLoadingAndSavingUtils.load_map('/Game/Maps/LVL_LuxuryMansionEstate')
w=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world();r={'world':w.get_path_name(),'actors':[],'api':{}}
for a in u.get_editor_subsystem(u.EditorActorSubsystem).get_all_level_actors():
 cs=a.get_components_by_class(u.MeshComponent)
 if cs:
  c=cs[0];p,e=a.get_actor_bounds(False);r['actors'].append({'name':a.get_name(),'label':a.get_actor_label(),'folder':str(a.get_folder_path()),'class':a.get_class().get_name(),'component':c.get_class().get_name(),'center':[p.x,p.y,p.z],'extent':[e.x,e.y,e.z],'materials':[str(c.get_material(i)) for i in range(c.get_num_materials())]})
r['api']['statistics']=str(u.MaterialEditingLibrary.get_material_stats.__doc__) if hasattr(u.MaterialEditingLibrary,'get_material_stats') else [x for x in dir(u.MaterialEditingLibrary) if 'stat' in x or 'error' in x]
r['api']['custom']=u.MaterialExpressionCustom.__doc__;r['api']['glass']=[x for x in dir(u.MaterialShadingModel) if not x.startswith('_')]
open('C:/Users/vk285/Documents/New folder/mansion-material-inspect.json','w').write(json.dumps(r,indent=2))

