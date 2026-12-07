import json
root='/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory:'
player='/Game/Blueprints/Characters/BP_Player.BP_Player_C:'
base='/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase:'
functions={'Fn|Recharge':player+'RechargeFlashlight','Fn|Heal':player+'Heal','Fn|AddItem':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory_C:AddItem'}
use='''(fn UseItem (Index)
 (Variables|Default|SetLastFailureReason "Select an item that can be used.")
 (bind items (Variables|Default|GetInventoryItems))
 (if (not (Utilities|Array|IsValidIndex items Index)) (return false))
 (bind current (Utilities|Array|Get(aref) items Index))
 (bind (id label category count stack icon consumable usevalue description) (Utilities|Struct|BreakSTInventoryItem current))
 (if (or (<= count 0) (or (not consumable) (<= usevalue 0.0))) (return false))
 (bind player (Utilities|Casting|CastToBP_Player (Components|GetOwner))
  (:then
   (Utilities|FlowControl|Switch|SwitchonE_ItemType category
    (:NewEnumerator0 (return false))
    (:NewEnumerator1
     (Variables|Default|SetLastFailureReason "Flashlight is full or unavailable.")
     (bind applied (Fn|Recharge :self player :Amount usevalue))
     (if applied
      (Variables|Default|SetLastFailureReason "")
      (return (CallFunction|RemoveItem :Index Index :Quantity 1))
      (else (return false))))
    (:NewEnumerator2
     (Variables|Default|SetLastFailureReason "Health is full or healing is unavailable.")
     (bind healed (Fn|Heal :self player :Amount usevalue))
     (if healed
      (Variables|Default|SetLastFailureReason "")
      (return (CallFunction|RemoveItem :Index Index :Quantity 1))
      (else (return false))))
    (:NewEnumerator3 (return false))
    (:NewEnumerator4 (return false))
    (:NewEnumerator5 (return false))
    (:NewEnumerator6 (return false))
    (:NewEnumerator7 (return false))))
  (:CastFailed
   (Variables|Default|SetLastFailureReason "Inventory owner is not the player.")
   (return false))))'''
can='''(fn CanUseItem (Index)
 (bind items (Variables|Default|GetInventoryItems))
 (if (not (Utilities|Array|IsValidIndex items Index)) (return false))
 (bind current (Utilities|Array|Get(aref) items Index))
 (bind (id label category count stack icon consumable usevalue description) (Utilities|Struct|BreakSTInventoryItem current))
 (if (or (<= count 0) (or (not consumable) (<= usevalue 0.0))) (return false))
 (bind player (Utilities|Casting|CastToBP_Player (Components|GetOwner))
  (:then
   (Utilities|FlowControl|Switch|SwitchonE_ItemType category
    (:NewEnumerator0 (return false))
    (:NewEnumerator1 (return (< (Class|BPPlayer|GetFlashlightPower :self player) (Class|BPPlayer|GetMaxFlashlightPower :self player))))
    (:NewEnumerator2 (return (and (> (Class|BPPlayer|GetHealth :self player) 0.0) (< (Class|BPPlayer|GetHealth :self player) (Class|BPPlayer|GetMaxHealth :self player)))))
    (:NewEnumerator3 (return false)) (:NewEnumerator4 (return false)) (:NewEnumerator5 (return false)) (:NewEnumerator6 (return false)) (:NewEnumerator7 (return false))))
  (:CastFailed (return false))))'''
pickup='''(fn PickupItem (Player)
 (if (Variables|Default|GetIsCollected) (return false))
 (bind inventory (Utilities|Casting|CastToBPC_Inventory (Actor|GetComponentbyClass :self Player :ComponentClass "/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory_C"))
  (:then
   (bind accepted (Fn|AddItem :self inventory :NewItem (Variables|Default|GetItemData)))
   (if accepted (Variables|Default|SetIsCollected true))
   (return accepted))
  (:CastFailed (return false))))'''
event='''(event EventInteract (Interactor)
 (bind player (Utilities|Casting|CastToBP_Player Interactor)
  (:then (if (CallFunction|PickupItem :Player player) (Actor|DestroyActor)))
  (:CastFailed)))'''
json.dump({'functions':functions,'graphs':{root+'UseItem':use,root+'CanUseItem':can,base+'PickupItem':pickup,base+'EventGraph':event},'inspect_widgets':{'inventory':'/Game/UI/WBP_Inventory','slot':'/Game/UI/WBP_InventorySlot'}},open('inventory-editor-job.json','w'),indent=2)

