import unreal as u,json
p='/Game/SketchFab/9mm_pistol/SkeletalMeshes/'
m=u.load_asset(p+'SKM_9mm_pistol');s=m.get_editor_property('skeleton');ph=m.get_editor_property('physics_asset')
r={'mesh':m.get_path_name(),'skeleton':s.get_path_name(),'physics_asset':ph.get_path_name(),'saved':{}}
for a in (m,s,ph):r['saved'][a.get_name()]=u.EditorAssetLibrary.save_loaded_asset(a,False)
c=u.new_object(u.SkeletalMeshComponent);c.set_skeletal_mesh_asset(m)
r['bones']=c.get_num_bones();r['bone_names']=[str(c.get_bone_name(i)) for i in range(c.get_num_bones())];r['materials']=c.get_num_materials()
r['physics_matches']=m.get_editor_property('physics_asset')==ph
open('C:/Users/vk285/Documents/New folder/pistol-skeleton-result.json','w').write(json.dumps(r,indent=2))
u.EditorAssetLibrary.sync_browser_to_objects([m.get_path_name(),s.get_path_name(),ph.get_path_name()])
