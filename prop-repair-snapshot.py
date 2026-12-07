import unreal,json,pathlib,shutil,datetime
R=pathlib.Path('C:/Users/vk285/Documents/New folder');s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);out=[]
for a in s.get_all_level_actors():
 cs=[]
 for c in a.get_components_by_class(unreal.StaticMeshComponent):
  if not c.static_mesh or not c.is_visible():continue
  o=c.get_local_bounds();t=c.get_world_transform();pts=[t.transform_location(unreal.Vector(x,y,z)) for x in [o[0].x,o[1].x] for y in [o[0].y,o[1].y] for z in [o[0].z,o[1].z]];cs.append({'name':c.get_name(),'mesh':c.static_mesh.get_path_name(),'min':[min(v.to_tuple()[i] for v in pts) for i in range(3)],'max':[max(v.to_tuple()[i] for v in pts) for i in range(3)]})
 out.append({'label':a.get_actor_label(),'path':a.get_path_name(),'position':list(a.get_actor_location().to_tuple()),'components':cs})
json.dump(out,open(R/'prop-repair-before.json','w'),indent=1)
# Save the user's currently open map, keeping a disk backup of its preceding saved state first.
b=R/'Prop_Repair_Backup_20261030';b.mkdir(exist_ok=True)
src=pathlib.Path('C:/Users/vk285/Documents/Shadow_Escape/Content/Maps/Underground_city_lvl.umap')
if not (b/src.name).exists():shutil.copy2(src,b/src.name)
unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True,False)

