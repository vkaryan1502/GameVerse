import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bp={'refPath':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory'}

 codes={
 'GetMaximumQuantity':'''(fn GetMaximumQuantity (Data)
 (bind (id label category count stack icon consumable value description) (Utilities|Struct|BreakSTInventoryItem Data))
 (if (Utilities|Enum|Equal(Enum) category (Utilities|Enum|LiteralenumE_ItemType :Enum "NewEnumerator1")) (return (Math|Integer|Max(Integer) (Variables|Default|GetBatteryCapacity) 0)))
 (if (Utilities|Enum|Equal(Enum) category (Utilities|Enum|LiteralenumE_ItemType :Enum "NewEnumerator6")) (return (Math|Integer|Max(Integer) (Variables|Default|GetAmmunitionCapacity) 0)))
 (if (Utilities|Enum|Equal(Enum) category (Utilities|Enum|LiteralenumE_ItemType :Enum "NewEnumerator2")) (return (Math|Integer|Max(Integer) (Variables|Default|GetMedkitCapacity) 0)))
 (return 2147483647))''',
 'GetTypeQuantity':'''(fn GetTypeQuantity (Data)
 (Variables|Default|SetTypeTotal 0)
 (bind (id label category count stack icon consumable value description) (Utilities|Struct|BreakSTInventoryItem Data))
 (for item (Variables|Default|GetInventoryItems)
  (bind (cid clabel ctype qty cs ci cc cv cd) (Utilities|Struct|BreakSTInventoryItem item))
  (if (Utilities|Enum|Equal(Enum) ctype category) (Variables|Default|SetTypeTotal (+ (Variables|Default|GetTypeTotal) qty))))
 (return (Variables|Default|GetTypeTotal)))''',
 'GetRemainingCapacity':'''(fn GetRemainingCapacity (Data)
 (bind maximum (CallFunction|GetMaximumQuantity :Data Data))
 (bind total (CallFunction|GetTypeQuantity :Data Data))
 (return (Math|Integer|Max(Integer) (- maximum total) 0)))''',
 'CanAddItem':'''(fn CanAddItem (Data)
 (bind (id label category count stack icon consumable value description) (Utilities|Struct|BreakSTInventoryItem Data))
 (bind space (CallFunction|GetRemainingCapacity :Data Data))
 (return (and (> count 0) (and (not (== id (Utilities|Name|MakeLiteralName "None"))) (> space 0)))))''',
 'AddItemQuantity':'''(fn AddItemQuantity (NewItem)
 (bind (id label category requested stack icon consumable usevalue description) (Utilities|Struct|BreakSTInventoryItem NewItem))
 (Variables|Default|SetLastFailureReason "Inventory full or invalid pickup.")
 (if (or (== id (Utilities|Name|MakeLiteralName "None")) (<= requested 0)) (return 0))
 (bind space (CallFunction|GetRemainingCapacity :Data NewItem))
 (Variables|Default|SetAcceptedQuantity (Math|Integer|Min(Integer) requested space))
 (bind count (Variables|Default|GetAcceptedQuantity))
 (if (<= count 0) (return 0))
 (if (< count requested)
  (Variables|Default|SetLastFailureReason "Partial pickup: inventory capacity reached. Remaining items stay here.")
  (else (Variables|Default|SetLastFailureReason "Item collected.")))
 (bind items (Variables|Default|GetInventoryItems))
 (if stack
  (for i (range (Utilities|Array|Length items))
   (bind current (Utilities|Array|Get(aref) items i))
   (bind (cid cname ctype qty cstack cicon cconsumable cusevalue cdescription) (Utilities|Struct|BreakSTInventoryItem current))
   (if (and cstack (and (== cid id) (and (Utilities|Enum|Equal(Enum) ctype category) (and (== cconsumable consumable) (== cusevalue usevalue)))))
    (if (> count (- 2147483647 qty)) (return 0))
    (Utilities|Array|SetArrayElem items i (Utilities|Struct|MakeSTInventoryItem cid cname ctype (+ qty count) cstack cicon cconsumable cusevalue cdescription) false)
    (Default|CallOnInventoryChanged)
    (return count))))
 (Utilities|Array|Add items (Utilities|Struct|MakeSTInventoryItem id label category count stack icon consumable usevalue description))
 (Default|CallOnInventoryChanged)
 (return count))''',
 'AddItem':'''(fn AddItem (NewItem)
 (bind (id label category count stack icon consumable value description) (Utilities|Struct|BreakSTInventoryItem NewItem))
 (bind capacity (CallFunction|GetRemainingCapacity :Data NewItem))
 (if (or (<= count 0) (> count capacity))
  (Variables|Default|SetLastFailureReason "Inventory full. Pickup was not collected.")
  (return false))
 (bind added (CallFunction|AddItemQuantity :NewItem NewItem))
 (return (== added count)))'''
 }
 out={}
 for f,code in codes.items():
  c('write_graph_dsl',{'graph':{'refPath':bp['refPath']+':'+f},'code':code});out[f]='compiled'
 return out


