import unreal,json,time,traceback,math
ROOT='C:/Users/vk285/Documents/New folder/'
r={'phase':'static-before-fix'}
def paths():
 out={}
 for d in doors:
  o=d.get_actor_location();f=d.get_actor_forward_vector();start=o-f*220+unreal.Vector(0,0,15);end=o+f*220+unreal.Vector(0,0,15);p=unreal.NavigationSystemV1.find_path_to_location_synchronously(w,start,end,g)
  pts=list(p.path_points) if p else [];cross=[]
  for a,b in zip(pts,pts[1:]):
   da=(a-o).dot(f);db=(b-o).dot(f)
   if da*db<=0 and abs(da-db)>.001:
    q=a+(b-a)*(da/(da-db));cross.append(round((q-o).dot(d.get_actor_right_vector()),2))
  out[d.get_name()]={'valid':p.is_valid() if p else False,'partial':p.is_partial() if p else True,'points':[v.to_tuple() for v in pts],'crossing_offsets':cross,'through_opening':any(abs(y)<35 for y in cross),'pivot_rotation':str(d.get_editor_property('DoorPivot').get_editor_property('relative_rotation'))}
 return out
try:
 w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world();g=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/AI/BP_Guard.BP_Guard_C'))[0];gc=g.get_controller();gc.get_editor_property('brain_component').stop_logic('Doorway path validation');g.set_actor_tick_enabled(False)
 doors=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.load_class(None,'/Game/Blueprints/Doors/BP_Door.BP_Door_C'))
 r['closed']=paths()
 for d in doors:d.call_method('OpenDoor')
 at=time.monotonic()
 def tick(dt):
  if time.monotonic()-at<3.0:return
  try:r['open']=paths()
  except Exception:r['error']=traceback.format_exc()
  unreal.unregister_slate_post_tick_callback(handle);open(ROOT+'doorway-path-probe.json','w').write(json.dumps(r,indent=2))
 handle=unreal.register_slate_post_tick_callback(tick)
except Exception:r['error']=traceback.format_exc();open(ROOT+'doorway-path-probe.json','w').write(json.dumps(r,indent=2))


