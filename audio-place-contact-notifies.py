import unreal,json,pathlib,shutil
R=pathlib.Path('C:/Users/vk285/Documents/New folder');project=pathlib.Path('C:/Users/vk285/Documents/Shadow_Escape')
cls=unreal.load_class(None,'/Game/Animations/Notifies/BP_AN_FootstepContact.BP_AN_FootstepContact_C');results=[]
for p in json.loads((R/'audio-active-animation-deps.json').read_text()):
 if not any(x in p for x in ['/Walk/','/Jog/','/Crouch_Fwd']):continue
 a=unreal.load_asset(p);length=a.sequence_length;track='GameplayFootContacts'
 if track in [str(x) for x in unreal.AnimationLibrary.get_animation_notify_track_names(a)]:continue
 src=project/'Content'/(p.removeprefix('/Game/')+'.uasset');dst=R/'Audio_Combat_Backup_20261030'/(p.removeprefix('/Game/')+'.uasset');dst.parent.mkdir(parents=True,exist_ok=True)
 if not dst.exists():shutil.copy2(src,dst)
 unreal.AnimationLibrary.add_animation_notify_track(a,track)
 contacts=[];count=max(30,int(length*60))
 for bone in ['ik_foot_l','ik_foot_r']:
  heights=[unreal.AnimationLibrary.get_bone_pose_for_time(a,bone,length*i/count,False).translation.z for i in range(count)]
  low=min(heights);high=max(heights);threshold=low+(high-low)*0.18
  for i in range(count):
   if heights[i]<=threshold and heights[i-1]>threshold:contacts.append((length*i/count,bone))
 contacts.sort();kept=[]
 for t,bone in contacts:
  if kept and t-kept[-1][0]<0.17:continue
  unreal.AnimationLibrary.add_animation_notify_event(a,track,t,cls);kept.append((round(t,4),bone))
 unreal.EditorAssetLibrary.save_loaded_asset(a);results.append({'animation':p,'length':length,'contacts':kept})
(R/'audio-contact-notifies-result.json').write_text(json.dumps(results,indent=2))
