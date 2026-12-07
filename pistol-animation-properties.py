import unreal,json,pathlib
r={}
for path in ['/Game/Characters/Mannequins/Anims/Pistol/MM_Pistol_Fire','/Game/Characters/Mannequins/Anims/Pistol/MM_Pistol_Fire_Montage','/Game/Characters/Mannequins/Anims/Pistol/MF_Pistol_Idle_ADS']:
 a=unreal.load_asset(path);r[path]={}
 for name in ['additive_anim_type','ref_pose_type','ref_pose_seq','ref_frame_index','sequence_length','blend_in','blend_out','slot_anim_tracks','skeleton','enable_root_motion']:
  try:r[path][name]=str(a.get_editor_property(name))
  except:pass
r['animation_methods']=[n for n in dir(unreal.AnimSequence) if any(s in n.lower() for s in ['additive','pose','bone','sample'])];r['nodeedit_methods']=[n for n in dir(unreal.BlueprintGraphEditor) if any(s in n.lower() for s in ['node','graph'])];pathlib.Path('C:/Users/vk285/Documents/New folder/pistol-animation-properties.json').write_text(json.dumps(r,indent=2))
