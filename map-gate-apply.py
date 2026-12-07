import unreal,json
R='C:/Users/vk285/Documents/New folder/';s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);by={a.get_actor_label():a for a in s.get_all_level_actors()};a=by['R18_Lower_Exit_Gate'];a.modify();cs={c.get_name():c for c in a.get_components_by_class(unreal.SceneComponent)}
c=cs['DoorMesh'];c.modify();c.set_relative_scale3d(unreal.Vector(1,320/180,320/280));cs['DoorPivot'].modify();cs['DoorPivot'].set_relative_location(unreal.Vector(0,160,0),False,True)
f=cs['DoorFrame'];f.modify();f.set_static_mesh(unreal.load_asset('/Game/Maps/Underground_City_Geometry/SM_SM_Facility_Security_Door_Frame'));f.set_editor_property('override_materials',[]);f.set_relative_scale3d(unreal.Vector(2.8,320/90,320/200))
moved=[]
for side,delta in [('West',-49.8),('East',49.8)]:
 for n,b in by.items():
  if n.startswith('R01_Ref_Service_'+side+'_'):
   p=b.get_actor_location();p.x+=delta;b.modify();b.set_actor_location(p,False,True);moved.append(n)
path='/Game/UI/Maps/T_UndergroundFacilityMap';tex=unreal.load_asset(path)
if not tex:
 t=unreal.AssetImportTask();t.filename=R+'UndergroundFacilityMap.png';t.destination_path='/Game/UI/Maps';t.destination_name='T_UndergroundFacilityMap';t.automated=True;t.save=True;unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t]);tex=unreal.load_asset(path)
assert tex;tex.set_editor_property('compression_settings',unreal.TextureCompressionSettings.TC_EDITOR_ICON);tex.set_editor_property('lod_group',unreal.TextureGroup.TEXTUREGROUP_UI);unreal.EditorAssetLibrary.save_loaded_asset(tex)
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();saved=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
json.dump({'moved':moved,'saved':saved,'texture':tex.get_path_name()},open(R+'map-gate-applied.json','w'),indent=2)
