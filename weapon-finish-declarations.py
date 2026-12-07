import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 p='/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol';g='/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard'
 c('add_function_graph',{'blueprint':{'refPath':g},'graph_name':'InitializeGuardPistol'})
 code='''(fn InitializeGuardPistol ()
 (if (or (not (Variables|Default|GetUsePistol)) (Variables|Default|GetGuardIsDead)) (return))
 (if (CallFunction|IsWeaponReferenceValid :Reference (Variables|Default|GetRangedPistol)) (return))
 (bind pistol (Game|SpawnActorfromClass :Class "/Game/Blueprints/Weapons/BP_GuardPistol.BP_GuardPistol_C" :SpawnTransform (Transformation|GetActorTransform) :CollisionHandlingOverride "AlwaysSpawn" :Owner self))
 (Variables|Default|SetRangedPistol pistol)
 (Class|BPPistol|EquipGuard :self pistol :Guard self))'''
 c('write_graph_dsl',{'graph':{'refPath':g+':InitializeGuardPistol'},'code':code})
 code='''(fn ConstructionScript ()
 (bind mesh (Variables|Default|GetItemMesh))
 (Variables|Default|SetNewMesh "/Game/Blueprints/Weapons/SM_Pistol_Blockout.SM_Pistol_Blockout")
 (Components|StaticMesh|SetStaticMesh :self mesh :NewMesh "/Game/Blueprints/Weapons/SM_Pistol_Blockout.SM_Pistol_Blockout")
 (Transformation|SetRelativeScale3D :self mesh :NewScale3D (Math|Vector|MakeVector 1.0 1.0 1.0))
 (Transformation|SetRelativeLocation :self mesh :NewLocation (Math|Vector|MakeVector 0.0 0.0 0.0))
 (Transformation|SetRelativeRotation :self mesh :NewRotation (Math|Rotator|MakeRotator 0.0 0.0 0.0))
 (Collision|SetCollisionEnabled :self mesh :NewType "QueryOnly")
 (Collision|SetCollisionResponseToAllChannels :self mesh :NewResponse "ECR_Ignore")
 (Collision|SetCollisionResponseToChannel :self mesh :Channel "ECC_Visibility" :NewResponse "ECR_Block")
 (Variables|Default|SetItemData (Utilities|Struct|MakeSTInventoryItem "Pistol" "Pistol" "NewEnumerator3" 1 false 0 false 0.0 "12-round semi-automatic pistol. LMB fire / R reload."))
 (CallFunction|ConfigureNearbyPickup))'''
 c('write_graph_dsl',{'graph':{'refPath':p+':UserConstructionScript'},'code':code})
 return {'pistol_construction':True,'guard_initialization':True}
