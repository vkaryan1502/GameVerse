import unreal as u,json,time,traceback
W=u.EditorLevelLibrary.get_pie_worlds(False)[0];C=u.load_class(None,'/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol_C');p=u.GameplayStatics.get_player_character(W,0)
a=next(x for x in u.GameplayStatics.get_all_actors_of_class(W,C) if not x.get_editor_property("IsCollected"))

m=a.get_component_by_class(u.StaticMeshComponent)
m.set_simulate_physics(False)
m.set_world_location(u.Vector(0,0,350),False,True)
a.call_method("EnableWorldPistolPhysics",args=())
state={'at':time.monotonic(),'actor':a,'mesh':m,'start_z':m.get_world_location().z,'initial_sim':m.is_simulating_physics(),'phase':0,'r':{}}
def check_physics(dt):
 try:
  if time.monotonic()-state['at']<2:return
  a=state['actor'];m=state['mesh'];r=state['r']
  if state['phase']==0:
   r.update(initial_sim=state['initial_sim'],start_z=state['start_z'],landed_z=m.get_world_location().z,simulating=m.is_simulating_physics(),root_distance=a.get_actor_location().distance(m.get_world_location()),mass=m.get_mass())
   r['fell']=r['landed_z']<r['start_z']-100
   a.call_method('PreparePistolForEquip',args=())
   r['simulation_disabled_for_equip']=not m.is_simulating_physics();r['mesh_reattached']=m.get_attach_parent()==a.root_component
   state['phase']=1;state['at']=time.monotonic();return
  r['relative_location']=str(m.get_relative_location()) if hasattr(m,'get_relative_location') else str(m.get_editor_property('relative_location'))
  open('C:/Users/vk285/Documents/New folder/pistol-physics-pie.json','w').write(json.dumps(r,indent=2))
  u.unregister_slate_post_tick_callback(physics_test_handle);u.get_editor_subsystem(u.LevelEditorSubsystem).editor_request_end_play()
 except Exception:
  open('C:/Users/vk285/Documents/New folder/pistol-physics-pie.json','w').write(json.dumps({'error':traceback.format_exc()},indent=2));u.unregister_slate_post_tick_callback(physics_test_handle)
physics_test_handle=u.register_slate_post_tick_callback(check_physics)

