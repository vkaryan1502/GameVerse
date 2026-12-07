import unreal,json
r={'blueprint_library':[n for n in dir(unreal.BlueprintEditorLibrary) if 'interface' in n or 'component' in n],'toolset_library':[n for n in dir(unreal.ToolsetLibrary) if 'interface' in n or 'component' in n],'subobject_add_doc':unreal.SubobjectDataSubsystem.add_new_subobject.__doc__}
json.dump(r,open('C:/Users/vk285/Documents/New folder/storage-editor-api.json','w'),indent=2)
