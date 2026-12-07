import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={};s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);folder='/Game/Maps/Underground_City_Geometry/';cube=unreal.load_asset(folder+'SM_Equipment_Bevel_Box');dark=unreal.load_asset(folder+'M_Lab_Equipment_Charcoal');steel=unreal.load_asset(folder+'M_Lab_Brushed_Alloy');white=unreal.load_asset(folder+'M_Lab_Light_Diffuser');yellow=unreal.load_asset(folder+'M_Lab_Safety_Yellow')
try:
 def merged(name,parts):
  asset=unreal.load_asset(folder+name)
  if asset:return asset
  sources=[]
  for pos,size,mat in parts:
   a=s.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(*pos));a.static_mesh_component.set_static_mesh(cube);a.static_mesh_component.set_material(0,mat);a.set_actor_scale3d(unreal.Vector(*(v/100 for v in size)));sources.append(a)
  o=unreal.MergeStaticMeshActorsOptions();o.base_package_name=folder+name;o.destroy_source_actors=True;settings=o.mesh_merging_settings;settings.merge_physics_data=True;o.mesh_merging_settings=settings;a=unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem).merge_static_mesh_actors(sources,o);assert a;asset=a.static_mesh_component.static_mesh;assert a.get_actor_location().length()<.1;s.destroy_actor(a);unreal.EditorAssetLibrary.save_loaded_asset(asset);return asset
 parts=[((0,0,0),(6,38,70),dark),((9,0,0),(20,29,55),dark),((20,0,0),(3,24,45),white),((13,0,32),(34,48,6),steel)]
 for y in [-12,0,12]:parts.append(((24,y,0),(4,3,50),steel))
 for z in [-22,22]:parts.append(((24,0,z),(4,30,4),steel))
 for y in [-16,16]:
  for z in [-29,29]:parts.append(((4,y,z),(5,4,4),steel))
 r['sconce']=merged('SM_Industrial_Caged_Sconce',parts).get_path_name()
 parts=[((0,0,0),(.01,.01,.01),dark)]
 for y in [-176,-4]:parts.append(((0,y,140),(20,8,280),steel))
 for z in [8,272]:parts.append(((0,-90,z),(20,180,16),steel))
 for y in range(-155,-10,24):parts.append(((0,y,140),(9,5,256),steel))
 for z in [72,205]:parts.append(((0,-90,z),(13,170,8),steel))
 parts.extend([((13,-150,128),(22,38,50),dark),((26,-147,135),(5,22,8),steel),((0,-90,25),(22,164,35),dark)])
 cells=merged('SM_Reinforced_Isolation_Bar_Door',parts);r['cell_door']=cells.get_path_name()
 gateparts=list(parts)
 for z in [110,155,245]:gateparts.append(((4,-90,z),(15,170,12),steel))
 for y in [-158,-22]:gateparts.append(((10,y,140),(12,16,230),dark))
 gate=merged('SM_Industrial_Exit_Grille_Door',gateparts);r['exit_door']=gate.get_path_name()
 for a in s.get_all_level_actors():
  n=a.get_actor_label()
  if n.startswith('R17_') and a.get_name().startswith('BP_Door_C_') or n=='R18_Lower_Exit_Gate':
   c=next(c for c in a.get_components_by_class(unreal.StaticMeshComponent) if c.get_name()=='DoorMesh');c.set_static_mesh(gate if n.startswith('R18_') else cells);c.set_editor_property('override_materials',[]);c.set_relative_scale3d(unreal.Vector(1,320/180,320/280) if n.startswith('R18_') else unreal.Vector(1,1,1));c.set_relative_location(unreal.Vector(),False,False)
 w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
except Exception:r['error']=traceback.format_exc()
open(R+'reference-reusable-details.json','w').write(json.dumps(r,indent=2))
