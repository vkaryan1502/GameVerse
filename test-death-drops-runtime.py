import unreal,json,traceback,time,copy,math
from editor_toolset.toolsets.object import ObjectTools as OT
ROOT='C:/Users/vk285/Documents/New folder/'
r={'tests':[]}; spawned=[]
def prop(o,n):return json.loads(OT.get_properties(o,n))
def setp(o,d):
 if not OT.set_properties(o,json.dumps(d)):raise RuntimeError('Fixture write failed '+str(d))
def call(o,n,*a):return o.call_method(n,args=a)
def check(n,a,e):r['tests'].append({'name':n,'passed':a==e,'actual':a,'expected':e})
def save():
 r['passed']=sum(t['passed'] for t in r['tests']);r['total']=len(r['tests']);open(ROOT+'death-drop-runtime-tests.json','w').write(json.dumps(r,indent=2))
def cls(n):return unreal.load_class(None,n)
def valid(a):return unreal.SystemLibrary.is_valid(a)
def spawn(kind,loc=None,count=None):
 a=call(player,'ValidationSpawnActor',kind,loc or far);spawned.append(a)
 if count is not None:
  d=prop(a,['ItemData'])['ItemData'];d['quantity']=count;setp(a,{'ItemData':d})
 return a
def worlditems():return unreal.GameplayStatics.get_all_actors_of_class(world,cls('/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase_C'))
def drop(index,count):
 before={a.get_path_name() for a in worlditems()};ok=call(inv,'DropItemQuantity',index,count);new=[a for a in worlditems() if a.get_path_name() not in before];spawned.extend(new);return ok,new
def reset():
 call(inv,'ValidationClearInventory')
 for a in spawned:
  if valid(a):a.destroy_actor()
 spawned.clear()
def pickup(kind,count=None):
 a=spawn(kind,count=count);call(a,'Interact',player);return a
def qty(id):return call(inv,'GetItemQuantity',id)
try:
 world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world();player=unreal.GameplayStatics.get_player_character(world,0)
 controller=unreal.GameplayStatics.get_player_controller(world,0)
 inv=player.get_component_by_class(cls('/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory_C'))
 session=unreal.GameplayStatics.get_game_state(world);mesh=player.get_component_by_class(unreal.SkeletalMeshComponent)
 for guard in unreal.GameplayStatics.get_all_actors_of_class(world,cls('/Game/Blueprints/AI/BP_Guard.BP_Guard_C')):
  guard.set_actor_tick_enabled(False)
 origin=player.get_actor_location();far=origin+unreal.Vector(1500,1500,0)
 r['runtime']={'player':player.get_path_name(),'origin':str(origin)}
 check('Fresh player can act',call(player,'CanPerformGameplay'),True)
 reset();a=pickup(1);check('One standard ammo box gives five',qty('Ammo'),5);a=pickup(1);check('Second ammo box reaches capacity10',qty('Ammo'),10)
 a=pickup(1);check('Full capacity preserves all five in world',[qty('Ammo'),valid(a),prop(a,['ItemData'])['ItemData']['quantity']],[10,True,5])
 reset();pickup(1,8);a=pickup(1);check('Partial ammo pickup keeps remainder3',[qty('Ammo'),valid(a),prop(a,['ItemData'])['ItemData']['quantity']],[10,True,3]);call(a,'Interact',player);check('Repeated full pickup does not duplicate',qty('Ammo'),10)
 ok,drops=drop(0,4);check('Ammo drop transactional quantity4',[ok,len(drops),qty('Ammo')],[True,1,6])
 if drops:
  d=drops[0];check('Dropped ammo keeps quantity4',prop(d,['ItemData'])['ItemData']['quantity'],4);call(d,'Interact',player);check('Ammo recollection restores10',qty('Ammo'),10)
 for kind,id in [(0,'Battery'),(2,'Medkit')]:
  reset();pickup(kind);ok,drops=drop(0,1);check(id+' drop creates one live actor',[ok,len(drops),qty(id)],[True,1,0])
  if drops:
   d=drops[0];sm=d.get_component_by_class(unreal.StaticMeshComponent);center,ext=sm.get_world_location(),sm.get_local_bounds()
   check(id+' visible with no lifespan',[not prop(d,['bHidden'])['bHidden'],sm.is_visible(),round(d.get_life_span(),2)],[True,True,0.0])
   r[id+' placement']={'location':str(d.get_actor_location()),'meshBounds':str(sm.get_local_bounds()),'scale':str(sm.get_editor_property('relative_scale3d'))}
   call(d,'Interact',player);check(id+' recollect restores exact unit',[qty(id),valid(d)],[1,False])
 for kind,color in [(3,'Blue'),(4,'Green'),(5,'Red')]:
  reset();pickup(kind);check(color+' pickup ownership',prop(inv,['OwnedKeycards'])['OwnedKeycards'],[color])
  door=spawn(6);setp(door,{'RequiredKeycard':color,'bIsLocked':True});call(door,'ReceiveActorBeginOverlap',player);call(door,'Interact',player);check(color+' door unlocks with card',prop(door,['bIsLocked'])['bIsLocked'],False)
  ok,drops=drop(0,1);check(color+' drop removes ownership',[ok,len(drops),prop(inv,['OwnedKeycards'])['OwnedKeycards']],[True,1,[]])
  setp(door,{'bIsLocked':True});call(door,'Interact',player);check(color+' locked door rejects missing card',prop(door,['bIsLocked'])['bIsLocked'],True)
  if drops:
   card=drops[0];check(color+' dropped type',prop(card,['KeycardType'])['KeycardType'],color);call(card,'Interact',player);check(color+' recollect restores correct ownership',prop(inv,['OwnedKeycards'])['OwnedKeycards'],[color]);call(door,'Interact',player);check(color+' door unlocks after recollection',prop(door,['bIsLocked'])['bIsLocked'],False)
 reset();pickup(0);before=qty('Battery');check('Invalid requested quantity preserves item',[call(inv,'DropItemQuantity',0,99),qty('Battery')],[False,before])
 r['pending']='geometry and timed death checks';save()
except Exception:r['error']=traceback.format_exc();save()
