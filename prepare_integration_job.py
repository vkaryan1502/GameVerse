import json
PLAYER='/Game/Blueprints/Characters/BP_Player.BP_Player'
INV='/Game/UI/WBP_Inventory.WBP_Inventory'
COMP='/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory'
BASE='/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase'
functions={'Fn|InitializeInventory':INV+'_C:InitializeInventory','Fn|RefreshInventory':INV+'_C:RefreshInventory','Fn|ConfigureDrop':BASE+'_C:ConfigureWorldDrop'}
toggle='''(fn ToggleInventory ()
 (if (Variables|Default|GetIsInventoryOpen) (CallFunction|CloseInventory) (return))
 (bind controller (Game|GetPlayerController :PlayerIndex 0))
 (Utilities|IsValid (Variables|Default|GetInventoryWidget)
  (:"Is Valid")
  (:"Is Not Valid"
   (bind widget (UserInterface|CreateWidget :Class "/Game/UI/WBP_Inventory.WBP_Inventory_C" :OwningPlayer controller))
   (Variables|Default|SetInventoryWidget widget)
   (Fn|InitializeInventory :self widget)
   (UserInterface|Viewport|AddToViewport :self widget :ZOrder 20)))
 (Widget|SetVisibility :self (Variables|Default|GetInventoryWidget) :InVisibility "Visible")
 (Fn|InitializeInventory :self (Variables|Default|GetInventoryWidget))
 (Variables|Default|SetIsInventoryOpen true)
 (Class|PlayerController|SetShowMouseCursor :self controller :bShowMouseCursor true)
 (Input|SetIgnoreMoveInput :self controller :bNewMoveInput true)
 (Input|SetIgnoreLookInput :self controller :bNewLookInput true)
 (Input|SetInputModeGameAndUI :PlayerController controller :InWidgetToFocus (Variables|Default|GetInventoryWidget) :InMouseLockMode "DoNotLock" :bHideCursorDuringCapture false))'''
# Macro continuations terminate the enclosing DSL flow; keep the open flow in a separate function call after the validity branch.
# The validity macro's two exec outputs each continue with the shared open function.
openbody='''(fn ShowInventory ()
 (bind controller (Game|GetPlayerController :PlayerIndex 0))
 (Widget|SetVisibility :self (Variables|Default|GetInventoryWidget) :InVisibility "Visible")
 (Fn|InitializeInventory :self (Variables|Default|GetInventoryWidget))
 (Variables|Default|SetIsInventoryOpen true)
 (Class|PlayerController|SetShowMouseCursor :self controller :bShowMouseCursor true)
 (Input|SetIgnoreMoveInput :self controller :bNewMoveInput true)
 (Input|SetIgnoreLookInput :self controller :bNewLookInput true)
 (Input|SetInputModeGameAndUI :PlayerController controller :InWidgetToFocus (Variables|Default|GetInventoryWidget) :InMouseLockMode "DoNotLock" :bHideCursorDuringCapture false))'''
toggle='''(fn ToggleInventory ()
 (if (Variables|Default|GetIsInventoryOpen)
  (CallFunction|CloseInventory)
  (else
   (Utilities|IsValid (Variables|Default|GetInventoryWidget)
    (:"Is Valid" (CallFunction|ShowInventory))
    (:"Is Not Valid"
     (bind widget (UserInterface|CreateWidget :Class "/Game/UI/WBP_Inventory.WBP_Inventory_C" :OwningPlayer (Game|GetPlayerController :PlayerIndex 0)))
     (Variables|Default|SetInventoryWidget widget)
     (UserInterface|Viewport|AddToViewport :self widget :ZOrder 20)
     (CallFunction|ShowInventory))))))'''
close='''(fn CloseInventory ()
 (if (not (Variables|Default|GetIsInventoryOpen)) (return))
 (Variables|Default|SetIsInventoryOpen false)
 (Widget|SetVisibility :self (Variables|Default|GetInventoryWidget) :InVisibility "Collapsed")
 (bind controller (Game|GetPlayerController :PlayerIndex 0))
 (Class|PlayerController|SetShowMouseCursor :self controller :bShowMouseCursor false)
 (Input|SetIgnoreMoveInput :self controller :bNewMoveInput false)
 (Input|SetIgnoreLookInput :self controller :bNewLookInput false)
 (Input|SetInputModeGameOnly :PlayerController controller :bFlushInput true))'''
drop='''(fn DropItem (Index)
 (Variables|Default|SetLastFailureReason "Unable to drop this item.")
 (bind items (Variables|Default|GetInventoryItems))
 (if (not (Utilities|Array|IsValidIndex items Index)) (return false))
 (bind data (Utilities|Array|Get(aref) items Index))
 (bind (id label category count stack icon consumable usevalue description) (Utilities|Struct|BreakSTInventoryItem data))
 (if (or (<= count 0) (Utilities|Enum|Equal(Enum) category (Utilities|Enum|LiteralenumE_ItemType :Enum "NewEnumerator0")))
  (Variables|Default|SetLastFailureReason "Keycards remain in your inventory for door access.")
  (return false))
 (bind owner (Components|GetOwner))
 (bind location (+ (+ (Transformation|GetActorLocation :self owner) (* (Transformation|GetActorForwardVector :self owner) 140.0)) (Math|Vector|MakeVector :Z -70.0)))
 (bind drop (Game|SpawnActorfromClass :Class "/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase_C" :SpawnTransform (Math|Transform|MakeTransform :Location location) :CollisionHandlingOverride "AdjustIfPossibleButDontSpawnIfColliding" :Owner owner))
 (Utilities|IsValid drop
  (:"Is Valid"
   (Fn|ConfigureDrop :self drop :Data data)
   (Variables|Default|SetLastFailureReason "")
   (return (CallFunction|RemoveItem :Index Index :Quantity count)))
  (:"Is Not Valid" (return false))))'''
destruct='''(event UserInterface|EventDestruct
 (Utilities|IsValid (Variables|Default|GetInventoryComponent)
  (:"Is Valid"
   (Default|UnbindEventfromOnInventoryChanged :self (Variables|Default|GetInventoryComponent) :Delegate (Handler|RefreshInventory :self self))
   (Default|UnbindEventfromOnVitalsChanged :self (Variables|Default|GetPlayerReference) :Delegate (Handler|UpdateVitals :self self))
   (Variables|Default|SetUIInitialized false))
  (:"Is Not Valid")))'''
json.dump({'functions':functions,'graphs':{PLAYER+':ShowInventory':openbody,PLAYER+':ToggleInventory':toggle,PLAYER+':CloseInventory':close,COMP+':DropItem':drop,INV+':EventGraph':destruct}},open('inventory-integration-job.json','w'),indent=2)
