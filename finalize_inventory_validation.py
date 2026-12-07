import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def call(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 code="(fn CanUseItem (Index)\n (bind items (Variables|Default|GetInventoryItems))\n (if (not (Utilities|Array|IsValidIndex items Index)) (return false))\n (bind current (Utilities|Array|Get(aref) items Index))\n (bind (id label category count stack icon consumable usevalue description) (Utilities|Struct|BreakSTInventoryItem current))\n (if (or (<= count 0) (or (not consumable) (<= usevalue 0.0))) (return false))\n (bind player (Utilities|Casting|CastToBP_Player (Components|GetOwner))\n  (:then\n   (Utilities|FlowControl|Switch|SwitchonE_ItemType category\n    (:NewEnumerator0 (return false))\n    (:NewEnumerator1 (Utilities|IsValid (Class|BPPlayer|GetFlashlight :self player)\n (:\"Is Valid\" (return (< (Class|BPPlayer|GetFlashlightPower :self player) (Class|BPPlayer|GetMaxFlashlightPower :self player))))\n (:\"Is Not Valid\" (return false))))\n    (:NewEnumerator2 (return (and (> (Class|BPPlayer|GetHealth :self player) 0.0) (< (Class|BPPlayer|GetHealth :self player) (Class|BPPlayer|GetMaxHealth :self player)))))\n    (:NewEnumerator3 (return false)) (:NewEnumerator4 (return false)) (:NewEnumerator5 (return false)) (:NewEnumerator6 (return false)) (:NewEnumerator7 (return false))))\n  (:CastFailed (return false))))"
 call('write_graph_dsl',{'graph':{'refPath':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory:CanUseItem'},'code':code})
 toggle='''(fn ToggleFlashlight ()
 (Utilities|IsValid (Variables|Default|GetFlashlight)
  (:"Is Valid"
   (Variables|Default|SetIsFlashlightOn (and (> (Variables|Default|GetFlashlightPower) 0.0) (not (Variables|Default|GetIsFlashlightOn))))
   (Rendering|SetVisibility :self (Variables|Default|GetFlashlight) :bNewVisibility (Variables|Default|GetIsFlashlightOn))
   (Default|CallOnVitalsChanged))
  (:"Is Not Valid" (Variables|Default|SetIsFlashlightOn false))))'''
 call('write_graph_dsl',{'graph':{'refPath':'/Game/Blueprints/Characters/BP_Player.BP_Player:ToggleFlashlight'},'code':toggle})
 medkit='''(fn ConstructionScript () (CallFunction|ConfigureWorldDrop :Data (Variables|Default|GetItemData)))'''
 call('write_graph_dsl',{'graph':{'refPath':'/Game/Blueprints/Items/BP_Medkit.BP_Medkit:UserConstructionScript'},'code':medkit})
 return {'CanUseItem':'compiled','ToggleFlashlight':'compiled','Medkit visual':'compiled'}

