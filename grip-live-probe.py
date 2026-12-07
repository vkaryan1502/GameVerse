import unreal as u, pathlib, json, time, traceback
from editor_toolset.toolsets.blueprint import BlueprintTools as B
from editor_toolset.toolsets.object import ObjectTools as O
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
out={}
L=u.get_editor_subsystem(u.LevelEditorSubsystem)
G='/Game/Animations/ABP_Player.ABP_Player:AnimGraph'
g=u.load_object(None,G)
for term in ['TwoBoneIK','LocalToComponent','ComponentToLocal','Transform(Modify)Bone']:
 out[term]=list(B.find_node_types(g,term,[]))
out['graph']=[{'type':B._get_node_info(n).type_id,'class':n.get_class().get_name()} for n in B.find_nodes(g)]
def v(p):return [p.x,p.y,p.z]
def t(a):return {'pos':v(a.translation),'rot':str(a.rotation),'scale':v(a.scale3d)}
q={}
def tick(dt):
 try:
  worlds=u.EditorLevelLibrary.get_pie_worlds(False)
  if not worlds:return
  w=worlds[0];p=u.GameplayStatics.get_player_character(w,0)
  if not p or u.GameplayStatics.get_time_seconds(w)<0.5:return
  if not q:
   cls=u.load_class(None,'/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol_C')
   gun=next(a for a in u.GameplayStatics.get_all_actors_of_class(w,cls) if a.get_actor_label()=='WeaponSystem_Pistol_Pickup')
   if not gun.get_editor_property('IsEquipped'):
    gun.set_actor_location(p.get_actor_location()+u.Vector(75,0,0),False,True)
    assert gun.call_method('TryEquip',args=(p,))
   q.update(gun=gun,at=time.monotonic())
   return
  if time.monotonic()-q['at']<0.45:return
  gun=q['gun']; mesh=gun.get_editor_property('ItemMesh'); sk=p.get_component_by_class(u.SkeletalMeshComponent)
  st=sk.get_socket_transform('WeaponSocket')
  def rel(loc):return v(u.MathLibrary.inverse_transform_location(st,loc))
  out['weapon']=t(gun.get_actor_transform())
  out['component']=t(mesh.get_world_transform())
  out['meshlocal']=t(mesh.get_relative_transform()) if hasattr(mesh,'get_relative_transform') else O.get_properties(mesh,['relative_location','relative_rotation','relative_scale3d'])
  out['bones']={n:rel(sk.get_socket_location(n)) for n in ['hand_r','hand_l','index_01_r','index_02_r','index_03_r','middle_01_r','middle_02_r','middle_03_r','ring_02_r','pinky_02_r','thumb_02_r','thumb_03_r','index_01_l','index_02_l','index_03_l','middle_01_l','middle_02_l','middle_03_l','thumb_02_l','thumb_03_l','lowerarm_l','upperarm_l','ik_hand_gun','ik_hand_l','ik_hand_r']}
  out['bounds']=str(mesh.get_editor_property('static_mesh').get_bounds())
  out['mesh_projection']=list(dir(u.GeometryScript_MeshQueries))
  dm=u.DynamicMesh()
  u.GeometryScript_AssetUtils.copy_mesh_from_static_mesh(mesh.get_editor_property('static_mesh'),dm,u.GeometryScriptCopyMeshFromAssetOptions(),u.GeometryScriptMeshReadLOD())
  vertices=[]
  for i in range(u.GeometryScript_MeshQueries.get_vertex_count(dm)):
   pt=u.GeometryScript_MeshQueries.get_vertex_position(dm,i)
   if isinstance(pt,tuple):pt=next(z for z in pt if isinstance(z,u.Vector))
   vertices.append(rel(u.MathLibrary.transform_location(mesh.get_world_transform(),pt)))
  (r/'grip-mesh-vertices.json').write_text(json.dumps(vertices))
 except:out['error']=traceback.format_exc()
 (r/'grip-live-probe.json').write_text(json.dumps(out,indent=2,default=str))
 u.unregister_slate_post_tick_callback(h)

h=u.register_slate_post_tick_callback(tick)
if not L.is_in_play_in_editor():L.editor_request_begin_play()

