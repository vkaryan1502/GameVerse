import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def run():
 out={}
 groups={'/Game/Blueprints/Characters/BP_Player.BP_Player':['EventGraph','Interact','RefreshNearbyItemPrompt','TryInteractNearbyItem','UpdateInteractionPrompt','ApplyHealthDamage'], '/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard':['EventGraph','TryStartAttack','TickGuardAttack','UpdateStealthAI','CanAttackTarget','CleanupGuardResources'], '/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory':['RemoveItem','GetAmmunitionQuantity','GetItemQuantity','AddItemQuantity'], '/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase':['PickupItem','ConfigureNearbyPickup','EventGraph'], '/Game/UI/WBP_GameplayHUD.WBP_GameplayHUD':['UpdateWeapon','SetWeaponPresentation','EventGraph'], '/Game/Animations/ABP_Player.ABP_Player':['AnimGraph'], '/Game/Animations/ABP_Guard.ABP_Guard':['AnimGraph']}
 for path,names in groups.items():
  for name in names:
   g=path+':'+name;out[g]=execute_tool(B+'read_graph_dsl',json.dumps({'graph':{'refPath':g}})).get('returnValue')
 return out
