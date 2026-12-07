import unreal,json,traceback,copy
from editor_toolset.toolsets.object import ObjectTools as OT
ROOT='C:/Users/vk285/Documents/New folder/'
report={'tests':[]}
def props(obj,names):return json.loads(OT.get_properties(obj,names))
def setp(obj,values):
 if not OT.set_properties(obj,json.dumps(values)):raise RuntimeError('Could not set fixture: '+str(values.keys()))
def invoke(obj,name,*args):return obj.call_method(name,args=args)
def check(name,actual,expected):report['tests'].append({'name':name,'passed':actual==expected,'actual':actual,'expected':expected})
def spawn(path):
 kinds={'/Game/Blueprints/Items/BP_Battery.BP_Battery_C':0,'/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase_C':1,'/Game/Blueprints/Items/BP_Keycard_Blue.BP_Keycard_Blue_C':2,'/Game/Blueprints/Doors/BP_Door.BP_Door_C':3,'/Game/Blueprints/Items/BP_Medkit.BP_Medkit_C':4}
 return invoke(player,'SpawnInventoryTestActor',kinds[path])
def data(kind,count=1):
 d=copy.deepcopy(battery if kind=='Battery' else medkit)
 d.update({'itemId':kind,'displayName':kind,'quantity':count})
 if kind=='Quest':d.update({'itemType':'Quest','consumable':False,'useValue':0})
 if kind=='Keycard':d.update({'itemType':'Keycard','consumable':False,'useValue':0,'canStack':False})
 return d
def fixture(items,power=40,health=35):
 counts={k:sum(d['quantity'] for d in items if d['itemType']==k) for k in ['Battery','Medkit','Keycard','Quest']}
 invoke(inv,'SetInventoryTestFixture',counts['Battery'],counts['Medkit'],counts['Keycard'],counts['Quest'],float(power),float(health))
def items():return props(inv,['InventoryItems'])['InventoryItems']
def snapshot():return {'power':props(player,['FlashlightPower'])['FlashlightPower'],'health':props(player,['Health'])['Health'],'quantities':[x['quantity'] for x in items()]}
try:
 world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()
 player=unreal.GameplayStatics.get_player_character(world,0)
 report['player']=player.get_path_name()
 inv=player.get_component_by_class(unreal.load_class(None,'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory_C'))
 report['component']=inv.get_path_name()
 battery=props(unreal.get_default_object(unreal.load_class(None,'/Game/Blueprints/Items/BP_Battery.BP_Battery_C')),['ItemData'])['ItemData']
 medkit=props(unreal.get_default_object(unreal.load_class(None,'/Game/Blueprints/Items/BP_Medkit.BP_Medkit_C')),['ItemData'])['ItemData']
 fixture([data('Battery')]);ok=invoke(inv,'UseItem',0)
 check('A Single battery',{'success':ok,**snapshot()},{'success':True,'power':65,'health':35,'quantities':[]})
 fixture([data('Battery',3)]);states=[]
 for i in range(3):states.append({'success':invoke(inv,'UseItem',0),**snapshot()})
 check('B Battery stack',states,[{'success':True,'power':65,'health':35,'quantities':[2]},{'success':True,'power':90,'health':35,'quantities':[1]},{'success':True,'power':100,'health':35,'quantities':[]}])
 fixture([data('Battery',2)],100);ok=invoke(inv,'UseItem',0)
 check('C Full power preserves battery',{'success':ok,**snapshot()},{'success':False,'power':100,'health':35,'quantities':[2]})
 fixture([data('Medkit',2)]);ok=invoke(inv,'UseItem',0)
 check('D Medkit',{'success':ok,**snapshot()},{'success':True,'power':40,'health':85,'quantities':[1]})
 fixture([data('Medkit',2)],40,100);ok=invoke(inv,'UseItem',0)
 check('E Full health preserves medkit',{'success':ok,**snapshot()},{'success':False,'power':40,'health':100,'quantities':[2]})
 fixture([data('Keycard')]);check('F Keycard manual use',[invoke(inv,'UseItem',0),len(items())],[False,1])
 fixture([data('Quest')]);check('G Quest manual use',[invoke(inv,'UseItem',0),len(items())],[False,1])
 fixture([]);pickup=spawn('/Game/Blueprints/Items/BP_Battery.BP_Battery_C')
 check('H Pickup once, duplicate rejected',[invoke(pickup,'PickupItem',player),invoke(pickup,'PickupItem',player),[x['quantity'] for x in items()]],[True,False,[1]])
 fixture([])
 for i in range(3):invoke(spawn('/Game/Blueprints/Items/BP_Battery.BP_Battery_C'),'Interact',player)
 check('I Three compatible pickups stack',[x['quantity'] for x in items()],[3])
 fixture([data('Battery',2)]);results=[invoke(inv,'UseItem',-1),invoke(inv,'UseItem',5)]
 check('J Invalid indices',{'results':results,**snapshot()},{'results':[False,False],'power':40,'health':35,'quantities':[2]})
 fixture([]);bad=spawn('/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase_C');invoke(bad,'Interact',player)
 check('H Invalid pickup stays in world',[unreal.SystemLibrary.is_valid(bad),len(items())],[True,0])
 fixture([]);realmedkit=spawn('/Game/Blueprints/Items/BP_Medkit.BP_Medkit_C');invoke(realmedkit,'Interact',player);medok=invoke(inv,'UseItem',0)
 check('H Medkit world pickup and use',[medok,snapshot()['health'],len(items())],[True,85,0])
 fixture([data('Battery',3)]);result=invoke(inv,'DropItem',0)
 drops=unreal.GameplayStatics.get_all_actors_of_class(world,unreal.load_class(None,'/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase_C'))
 matching=[a for a in drops if props(a,['ItemData'])['ItemData']['itemId']=='Battery' and props(a,['ItemData'])['ItemData']['quantity']==3 and a.get_class().get_path_name().endswith('BP_ItemBase_C')]
 check('N Drop preserves full stack in world',[result,len(items()),len(matching)>0],[True,0,True])
 fixture([data('Battery',3),data('Medkit',2)])
 invoke(player,'ToggleInventory')
 widget=player.get_editor_property('InventoryWidget')
 grid=widget.get_editor_property('ItemGrid')
 check('K Grid populated',grid.get_children_count(),2)
 invoke(widget,'SelectItem',0);invoke(widget,'UseSelectedItem')
 check('K UI use and refresh',{'power':snapshot()['power'],'quantities':snapshot()['quantities'],'slots':grid.get_children_count(),'selection':props(widget,['SelectedItemIndex'])['SelectedItemIndex']},{'power':65,'quantities':[2,2],'slots':2,'selection':-1})
 fixture([data('Battery'),data('Medkit',2)]);invoke(widget,'RefreshInventory');invoke(widget,'SelectItem',0);invoke(widget,'UseSelectedItem');invoke(widget,'UseSelectedItem')
 check('K Removed selection cannot consume shifted medkit',{'power':snapshot()['power'],'health':snapshot()['health'],'quantities':snapshot()['quantities'],'selection':props(widget,['SelectedItemIndex'])['SelectedItemIndex']},{'power':65,'health':35,'quantities':[2],'selection':-1})
 original=widget.get_path_name();invoke(player,'CloseInventory');invoke(player,'ToggleInventory')
 check('L Reopen reuses widget',[player.get_editor_property('InventoryWidget').get_path_name()==original,grid.get_children_count()],[True,1])
 invoke(player,'CloseInventory');controller=unreal.GameplayStatics.get_player_controller(world,0)
 check('L Close restores controls',[props(player,['IsInventoryOpen'])['IsInventoryOpen'],controller.is_move_input_ignored(),controller.is_look_input_ignored(),controller.get_editor_property('bShowMouseCursor')],[False,False,False,False])
 fixture([]);key=spawn('/Game/Blueprints/Items/BP_Keycard_Blue.BP_Keycard_Blue_C');invoke(key,'Interact',player)
 check('F Blue keycard authorization',[props(inv,['OwnedKeycards'])['OwnedKeycards'],len(items())],[['Blue'],1])
 result=invoke(inv,'UseItem',0)
 door=spawn('/Game/Blueprints/Doors/BP_Door.BP_Door_C');setp(door,{'RequiredKeycard':'Blue','bIsLocked':True});invoke(door,'ReceiveActorBeginOverlap',player);invoke(door,'Interact',player)
 check('F Door still unlocks after rejected manual use',[result,props(door,['bIsLocked'])['bIsLocked'],len(items())],[False,False,1])
 fixture([],40,100);unreal.GameplayStatics.apply_damage(player,20,None,None,unreal.DamageType)
 check('Damage event uses same health',snapshot()['health'],80)
 fixture([data('Battery',2)],40,35)
 light=player.get_component_by_class(unreal.SpotLightComponent);light.destroy_component(player)
 check('M Missing flashlight disables use',invoke(inv,'CanUseItem',0),False)
 ok=invoke(inv,'UseItem',0)
 check('M Missing flashlight preserves item',{'success':ok,**snapshot()},{'success':False,'power':40,'health':35,'quantities':[2]})
 report['passed']=sum(x['passed'] for x in report['tests']);report['total']=len(report['tests'])
except Exception:report['error']=traceback.format_exc()
finally:open(ROOT+'inventory-runtime-tests.json','w').write(json.dumps(report,indent=2))





