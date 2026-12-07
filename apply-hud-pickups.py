import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 root='/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase:'
 code='''(fn PickupItem (Player)
 (if (or (Variables|Default|GetIsCollected) (Variables|Default|GetPickupInProgress)) (return false))
 (bind inventory (Utilities|Casting|CastToBPC_Inventory (Actor|GetComponentByClass :self Player :ComponentClass "/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory_C")))
 (Utilities|IsValid inventory
  (:"Is Valid"
   (Variables|Default|SetPickupInProgress true)
   (bind (id label category count stack icon consumable value description) (Utilities|Struct|BreakSTInventoryItem (Variables|Default|GetItemData)))
   (Variables|Default|SetOriginalPickupQuantity count)
   (bind accepted (Class|BPCInventory|AddItemQuantity :self inventory :NewItem (Variables|Default|GetItemData)))
   (Variables|Default|SetAcceptedPickupQuantity accepted)
   (if (> accepted 0)
    (Variables|Default|SetItemData (Utilities|Struct|MakeSTInventoryItem id label category (- (Variables|Default|GetOriginalPickupQuantity) accepted) stack icon consumable value description))
    (Variables|Default|SetIsCollected (<= (- (Variables|Default|GetOriginalPickupQuantity) accepted) 0)))
   (Class|BPCInventory|PublishFeedback :self inventory)
   (Variables|Default|SetPickupInProgress false)
   (return (> (Variables|Default|GetAcceptedPickupQuantity) 0)))
  (:"Is Not Valid" (return false))))'''
 c('write_graph_dsl',{'graph':{'refPath':root+'PickupItem'},'code':code})
 c('write_graph_dsl',{'graph':{'refPath':root+'EventGraph'},'code':'''(event EventInteract (Interactor)
 (bind player (Utilities|Casting|CastToBP_Player Interactor))
 (bind accepted (CallFunction|PickupItem :Player player))
 (if (and accepted (Variables|Default|GetIsCollected)) (Actor|DestroyActor)))'''})
 return {'pickup':'compiled','event':'compiled'}


