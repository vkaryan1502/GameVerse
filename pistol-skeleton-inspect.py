import unreal as u,json
p='/Game/SketchFab/9mm_pistol/SkeletalMeshes/'
a=u.load_asset(p+'SKM_9mm_pistol'); sk=u.load_asset(p+'SK_9mm_pistol')
r={'mesh':str(a),'physics_classes':[x for x in dir(u) if 'PhysicsAsset' in x]}
for x in (a,sk):u.EditorAssetLibrary.save_loaded_asset(x,False)
for n in r['physics_classes']:
 c=getattr(u,n);r[n]=str(c.__doc__)
open('C:/Users/vk285/Documents/New folder/pistol-skeleton-inspect.json','w').write(json.dumps(r,indent=2))
