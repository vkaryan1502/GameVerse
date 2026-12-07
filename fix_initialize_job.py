import json
p=json.load(open('inventory-editor-job.json'))
inv='/Game/UI/WBP_Inventory.WBP_Inventory'
init='''(fn InitializeInventory ()
 (CallFunction|BuildInventoryUI)
 (if (Variables|Default|GetUIInitialized)
  (CallFunction|RefreshInventory)
  (else
   (bind player (Utilities|Casting|CastToBP_Player (Player|GetOwningPlayerPawn :self self))
    (:then
     (Variables|Default|SetPlayerReference player)
     (Variables|Default|SetInventoryComponent (Class|BPPlayer|GetBPCInventory :self player))
     (Default|BindEventtoOnInventoryChanged :self (Variables|Default|GetInventoryComponent) :Delegate (Handler|RefreshInventory :self self))
     (Default|BindEventtoOnVitalsChanged :self player :Delegate (Handler|UpdateVitals :self self))
     (Variables|Default|SetUIInitialized true)
     (CallFunction|RefreshInventory))
    (:CastFailed)))))'''
p['graphs'][inv+':InitializeInventory']=init
json.dump(p,open('inventory-editor-job.json','w'),indent=2)
