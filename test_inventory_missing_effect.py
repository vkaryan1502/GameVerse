import unreal,json,traceback
ROOT='C:/Users/vk285/Documents/New folder/'
r=json.load(open(ROOT+'inventory-runtime-tests.json'))
r.pop('error',None)
try:
 from editor_toolset.toolsets.object import ObjectTools as OT
 world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_game_world()
 p=unreal.GameplayStatics.get_player_character(world,0)
 inv=p.get_component_by_class(unreal.load_class(None,'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory_C'))
 inv.call_method('SetInventoryTestFixture',args=(2,0,0,0,40.0,35.0))
 light=p.get_component_by_class(unreal.SpotLightComponent)
 light.destroy_component(p)
 ok=inv.call_method('UseItem',args=(0,))
 actual={'success':ok,'power':json.loads(OT.get_properties(p,['FlashlightPower']))['FlashlightPower'],'quantities':[x['quantity'] for x in json.loads(OT.get_properties(inv,['InventoryItems']))['InventoryItems']]}
 r['tests'].append({'name':'M Missing flashlight preserves item','passed':actual=={'success':False,'power':40,'quantities':[2]},'actual':actual,'expected':{'success':False,'power':40,'quantities':[2]}})
 r['passed']=sum(x['passed'] for x in r['tests']);r['total']=len(r['tests'])
except Exception:r['error']=traceback.format_exc()
open(ROOT+'inventory-runtime-tests.json','w').write(json.dumps(r,indent=2))
