import unreal,json,traceback
r={}
s=unreal.load_asset('/Game/Characters/Mannequins/Meshes/SK_Mannequin')
r['skeleton_api']=[x for x in dir(s) if 'retarget' in x or 'bone' in x]
r['animation_library']=[x for x in dir(unreal.AnimationLibrary) if 'retarget' in x or 'bone_pose' in x]
try:r['bone_tree']=[{'mode':str(n.get_editor_property('translation_retargeting_mode'))} for n in s.get_editor_property('bone_tree')]
except Exception:r['bone_tree_error']=traceback.format_exc()
r['skeleton_methods']={n:str(getattr(s,n).__doc__) for n in r['skeleton_api'] if 'retarget' in n}
r['animation_methods']={n:str(getattr(unreal.AnimationLibrary,n).__doc__) for n in r['animation_library']}
open('C:/Users/vk285/Documents/New folder/death-retarget-inspection.json','w').write(json.dumps(r,indent=2))
