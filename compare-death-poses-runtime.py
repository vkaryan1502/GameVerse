import unreal,json,time,traceback
ROOT='C:/Users/vk285/Documents/New folder/'
world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world();p=unreal.GameplayStatics.get_player_character(world,0);m=p.get_component_by_class(unreal.SkeletalMeshComponent)
names=['Front_01','Front_02','Front_03','Back_01','Left_01','Right_01'];r={};state={'idx':0,'at':0}
def tick(dt):
 try:
  if time.monotonic()-state['at']<.2:return
  idx=state['idx']
  if idx>0:
   r[names[idx-1]]={b:[round(v,2) for v in m.get_socket_location(b).to_tuple()] for b in ['root','pelvis','head','foot_l','foot_r','hand_l','hand_r']}
   open(ROOT+'death-sequence-pose-comparison.json','w').write(json.dumps(r,indent=2))
  if idx==len(names):unreal.unregister_slate_post_tick_callback(h);return
  a=unreal.load_asset('/Game/Characters/Mannequins/Anims/Death/MM_Death_'+names[idx]);m.set_editor_property('pause_anims',False);m.play_animation(a,False);m.set_position(a.get_play_length()-.001,False)
  state.update(idx=idx+1,at=time.monotonic())
 except Exception:
  r['error']=traceback.format_exc();open(ROOT+'death-sequence-pose-comparison.json','w').write(json.dumps(r,indent=2));unreal.unregister_slate_post_tick_callback(h)
h=unreal.register_slate_post_tick_callback(tick)
