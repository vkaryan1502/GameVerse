import unreal,json
R='C:/Users/vk285/Documents/New folder/'
out={}
for p in ['/Game/Characters/Mannequins/Anims/Unarmed/Walk/MF_Unarmed_Walk_Fwd','/Game/Characters/Mannequins/Anims/Unarmed/Jog/MF_Unarmed_Jog_Fwd','/Game/Animations/Crouch_Fwd']:
 a=unreal.load_asset(p);length=a.sequence_length
 out[p]={'length':length,'samples':{}}
 for b in ['ik_foot_l','ik_foot_r','foot_l','foot_r']:
  out[p]['samples'][b]=[list(unreal.AnimationLibrary.get_bone_pose_for_time(a,b,length*i/24,False).translation.to_tuple()) for i in range(24)]
open(R+'audio-contact-samples.json','w').write(json.dumps(out,indent=2))
