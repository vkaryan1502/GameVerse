import unreal,json,traceback
from editor_toolset.toolsets.object import ObjectTools as OT
R='C:/Users/vk285/Documents/New folder/';r={'tests':[]}
def props(o,n):return json.loads(OT.get_properties(o,n))
def call(o,n,*a):return o.call_method(n,args=a)
def check(n,actual,expected):r['tests'].append({'name':n,'passed':actual==expected,'actual':actual,'expected':expected})
try:
 w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];p=unreal.GameplayStatics.get_player_character(w,0);inv=p.get_component_by_class(unreal.load_class(None,'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory_C'));h=unreal.GameplayStatics.get_game_mode(w).get_editor_property('GameplayHUD')
 med=unreal.get_default_object(unreal.load_class(None,'/Game/Blueprints/Items/BP_Medkit.BP_Medkit_C')).get_editor_property('ItemData');bat=unreal.get_default_object(unreal.load_class(None,'/Game/Blueprints/Items/BP_Battery.BP_Battery_C')).get_editor_property('ItemData')
 def qty():return call(inv,'GetItemQuantity','Medkit')
 call(p,'ApplyHealthDamage',60.0);check('No medkit gives no free healing',[call(p,'QuickHeal'),props(p,['Health'])['Health']],[False,40.0]);check('No-medkit feedback',props(inv,['LastFailureReason'])['LastFailureReason'],'No medkits available.')
 call(p,'Heal',100.0);call(p,'ApplyHealthDamage',40.0);call(inv,'AddItem',bat);call(inv,'AddItem',med);call(inv,'AddItem',med)
 check('Heal uses medkit after other item',[call(p,'QuickHeal'),props(p,['Health'])['Health'],qty(),call(inv,'GetItemQuantity','Battery')],[True,85.0,1,1]);check('Health HUD updates',round(h.get_editor_property('HealthBar').get_editor_property('percent'),2),.85)
 check('Second heal clamps and consumes one',[call(p,'QuickHeal'),props(p,['Health'])['Health'],qty()],[True,100.0,0]);check('Empty repeat does not heal',[call(p,'QuickHeal'),props(p,['Health'])['Health']],[False,100.0])
 call(inv,'AddItem',med);check('Full health preserves medkit',[call(p,'QuickHeal'),qty()],[False,1]);check('Full-health feedback',props(inv,['LastFailureReason'])['LastFailureReason'],'Health is already full.')
 call(p,'ApplyHealthDamage',200.0);count=qty();check('Dead player cannot heal or consume',[call(p,'QuickHeal'),props(p,['Health'])['Health'],qty()],[False,0.0,count])
 r['passed']=all(t['passed'] for t in r['tests']);r['blueprint_status']=str(unreal.load_asset('/Game/Blueprints/Characters/BP_Player').get_editor_property('status'))
except Exception:r['error']=traceback.format_exc()
json.dump(r,open(R+'heal-runtime-tests.json','w'),indent=2)
