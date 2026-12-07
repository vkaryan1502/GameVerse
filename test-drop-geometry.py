import unreal,json,traceback,time,math
from editor_toolset.toolsets.object import ObjectTools as OT
ROOT='C:/Users/vk285/Documents/New folder/'
r={'tests':[]};fixtures=[]
def prop(o,n):return json.loads(OT.get_properties(o,n))
def call(o,n,*a):return o.call_method(n,args=a)
def check(n,a,e):r['tests'].append({'name':n,'passed':a==e,'actual':a,'expected':e})
def save():
 r['passed']=sum(t['passed'] for t in r['tests']);r['total']=len(r['tests']);open(ROOT+'drop-geometry-runtime-tests.json','w').write(json.dumps(r,indent=2))
def cube(loc,scale):
 a=call(player,'ValidationSpawnActor',7,loc);fixtures.append(a);sm=a.get_component_by_class(unreal.StaticMeshComponent);sm.set_mobility(unreal.ComponentMobility.MOVABLE);sm.set_static_mesh(unreal.load_asset('/Engine/BasicShapes/Cube'));sm.set_collision_profile_name('BlockAll');a.set_actor_scale3d(scale);return a
def items():return unreal.GameplayStatics.get_all_actors_of_class(world,unreal.load_class(None,'/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase_C'))
def prepare():
 call(inv,'ValidationClearInventory')
 for a in fixtures:
  if unreal.SystemLibrary.is_valid(a):a.destroy_actor()
 fixtures.clear();a=call(player,'ValidationSpawnActor',0,origin+unreal.Vector(700,700,0));call(a,'Interact',player)
def drop():
 before={a.get_path_name() for a in items()};ok=call(inv,'DropItemQuantity',0,1);new=[a for a in items() if a.get_path_name() not in before];fixtures.extend(new);return ok,new
def groundcheck(name,d,expected_z):
 sm=d.get_component_by_class(unreal.StaticMeshComponent);bounds=sm.get_local_bounds();r[name]={'root':str(d.get_actor_location()),'meshMin':str(bounds[0]),'meshMax':str(bounds[1]),'meshScale':str(sm.get_editor_property('relative_scale3d'))}
 check(name+' sits two cm above support',abs(d.get_actor_location().z-expected_z-2)<0.2,True)
try:
 world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world();player=unreal.GameplayStatics.get_player_character(world,0);inv=player.get_component_by_class(unreal.load_class(None,'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory_C'))
 origin=player.get_actor_location();floor=origin.z-player.capsule_component.get_scaled_capsule_half_height()-2.0;f=player.get_actor_forward_vector();right=player.get_actor_right_vector()
 prepare();cube(origin+f*70,unreal.Vector(.2,4,3));ok,new=drop();check('Wall blocks forward but side fallback succeeds',[ok,len(new)],[True,1])
 if new:groundcheck('Wall fallback',new[0],floor);check('Wall fallback remains on player side',(new[0].get_actor_location()-origin).dot(f)<50,True)
 prepare();cube(unreal.Vector(origin.x+f.x*140,origin.y+f.y*140,floor+40),unreal.Vector(.7,.7,.8));ok,new=drop();check('Furniture provides stable reachable top or fallback',[ok,len(new)],[True,1])
 if new:groundcheck('Furniture placement',new[0],floor if abs((new[0].get_actor_location()-origin).dot(right))>50 else floor+80)
 prepare()
 for offset,scale in [(unreal.Vector(70,0,0),unreal.Vector(.2,4,3)),(unreal.Vector(-70,0,0),unreal.Vector(.2,4,3)),(unreal.Vector(0,70,0),unreal.Vector(4,.2,3)),(unreal.Vector(0,-70,0),unreal.Vector(4,.2,3))]:cube(origin+offset,scale)
 ok,new=drop();check('All candidates blocked leaves inventory untouched',[ok,len(new),call(inv,'GetItemQuantity','Battery')],[False,0,1])
 prepare();platform=cube(origin+unreal.Vector(0,0,300),unreal.Vector(8,8,.2));top=origin.z+310;player.set_actor_location(unreal.Vector(origin.x,origin.y,top+90),False,False);player.character_movement.stop_movement_immediately();ok,new=drop();check('Elevated platform drop succeeds',[ok,len(new)],[True,1])
 if new:groundcheck('Elevated platform',new[0],top)
 player.set_actor_location(origin,False,False);prepare();ok,new=drop();check('Return to lower floor drop succeeds',[ok,len(new)],[True,1])
 if new:groundcheck('Lower floor',new[0],floor)
 r['persistence']={'paths':[a.get_path_name() for a in new],'started':time.monotonic()};start=time.monotonic()
 def tick(dt):
  if time.monotonic()-start<2.0:return
  check('Dropped pickup persists after delay',all(unreal.SystemLibrary.is_valid(a) for a in new),True)
  if new:call(new[0],'Interact',player);check('Delayed pickup remains collectible',call(inv,'GetItemQuantity','Battery'),1)
  for a in fixtures:
   if unreal.SystemLibrary.is_valid(a):a.destroy_actor()
  unreal.unregister_slate_post_tick_callback(handle);r['pending']=[];save()
 handle=unreal.register_slate_post_tick_callback(tick);r['pending']=['Persistence callback'];save()
except Exception:r['error']=traceback.format_exc();save()


