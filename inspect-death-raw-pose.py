import unreal,json,traceback
r={}
a=unreal.load_asset('/Game/Characters/Mannequins/Anims/Death/MM_Death_Front_01')
for t in [0,.5,1.1]:
 r[str(t)]={b:str(unreal.AnimationLibrary.get_bone_pose_for_time(a,b,t,False)) for b in ['root','pelvis','thigh_l','spine_01']}
r['properties']={n:str(a.get_editor_property(n)) for n in ['additive_anim_type','retarget_source','retarget_source_asset']}
open('C:/Users/vk285/Documents/New folder/death-raw-poses.json','w').write(json.dumps(r,indent=2))
