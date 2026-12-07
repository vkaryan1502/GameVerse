import unreal,json,pathlib,shutil,math
R=pathlib.Path('C:/Users/vk285/Documents/New folder');world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();assert 'LVL_Z13_ContainmentHall' in world.get_path_name()
src=pathlib.Path('C:/Users/vk285/Documents/Shadow_Escape/Content/Maps/LVL_Z13_ContainmentHall.umap');dst=R/'Z13_Correction_Backup_20261101.umap'
if not dst.exists():shutil.copy2(src,dst)
sub=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);actors=list(sub.get_all_level_actors());changes=[]
for a in actors:
 label=a.get_actor_label();p=a.get_actor_location();a.modify()
 if label.startswith(('Containment_L','Containment_R')):
  side=-1 if label.startswith('Containment_L') else 1;old=side*600;new=side*410
  a.set_actor_location(unreal.Vector(new+(p.x-old)*.85,-700+(p.y+760)*.85,240+(p.z-240)*.85),False,True);a.set_actor_scale3d(a.get_actor_scale3d()*.85);changes.append(label)
 elif label.startswith('Containment_Console'):
  side=-1 if p.x<0 else 1;a.set_actor_location(unreal.Vector(p.x-side*190,p.y+35,p.z),False,True);changes.append(label)
 elif label.startswith('Front_Research_Console'):
  side=-1 if p.x<0 else 1;a.set_actor_location(unreal.Vector(p.x-side*180,p.y-180,p.z),False,True);changes.append(label)
 elif label.startswith(('Concentric_Rim','Outer_Grate_Segment','Grate_Slat','Ring_Light','Ring_Amber','Central_Recess','Mechanism_Crossbar','Hazard_Ring_Stripe')):
  radius=math.hypot(p.x,p.y);s=.92 if radius>320 else 1
  a.set_actor_location(unreal.Vector(p.x*s,p.y*s-60,p.z),False,True)
  if radius>320:a.set_actor_scale3d(a.get_actor_scale3d()*unreal.Vector(.92,.92,1))
  changes.append(label)
 elif label.startswith(('Restricted_Sealed_Door','Door_Jamb','Door_Header','Door_Red_Lens','Red_Access_Light','Door_Access_Panel','Reader_LED')):
  side=-1 if p.x<0 else 1;a.set_actor_location(unreal.Vector(p.x-side*210,p.y,p.z),False,True);changes.append(label)
 elif label.startswith('Front_Wall_'):
  side=-1 if p.x<0 else 1;outer=abs(p.x)>800;newx=side*(812.5 if outer else 307.5);width=375 if outer else 215
  a.set_actor_location(unreal.Vector(newx,p.y,p.z),False,True);scale=a.get_actor_scale3d();scale.x=width/100;a.set_actor_scale3d(scale)
 if label.startswith(('Ceiling_','Wall_Crown_1000')) and not isinstance(a,unreal.PointLight):a.set_is_temporarily_hidden_in_editor(True)
 # Comparison-only visibility: retain the gameplay roof and structure.
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).set_level_viewport_camera_info(unreal.Vector(0,1450,2950),unreal.Rotator(pitch=-64,yaw=-90),'')
saved=unreal.EditorLoadingAndSavingUtils.save_map(world,'/Game/Maps/LVL_Z13_ContainmentHall')
(R/'z13-correction-pass-a-result.json').write_text(json.dumps({'saved':saved,'changed':len(changes),'backup':str(dst),'platform_center':[0,-60,240],'outer_diameter_cm':938.4,'containment_centers':[[-410,-700],[410,-700]],'south_door_centers':[-520,520]},indent=2))
