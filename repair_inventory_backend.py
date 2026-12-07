import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def call(n,a): return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 root='/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory:'
 codes={
 'AddItem':'''(fn AddItem (NewItem)
 (bind (id label category count stack icon consumable usevalue description) (Utilities|Struct|BreakSTInventoryItem NewItem))
 (if (or (== id (Utilities|Name|MakeLiteralName "None")) (<= count 0)) (return false))
 (bind items (Variables|Default|GetInventoryItems))
 (if stack
  (for i (range (Utilities|Array|Length items))
   (bind current (Utilities|Array|Get(aref) items i))
   (bind (cid cname ctype qty cstack cicon cconsumable cusevalue cdescription) (Utilities|Struct|BreakSTInventoryItem current))
   (if (and cstack (and (== cid id) (and (Utilities|Enum|Equal(Enum) ctype category) (and (== cconsumable consumable) (== cusevalue usevalue)))))
    (if (> count (- 2147483647 qty)) (return false))
    (Utilities|Array|SetArrayElem items i (Utilities|Struct|MakeSTInventoryItem cid cname ctype (+ qty count) cstack cicon cconsumable cusevalue cdescription) false)
    (Default|CallOnInventoryChanged)
    (return true))))
 (Utilities|Array|Add items NewItem)
 (Default|CallOnInventoryChanged)
 (return true))''',
 'RemoveItem':'''(fn RemoveItem (Index Quantity)
 (bind items (Variables|Default|GetInventoryItems))
 (if (not (Utilities|Array|IsValidIndex items Index)) (return false))
 (if (<= Quantity 0) (return false))
 (bind current (Utilities|Array|Get(aref) items Index))
 (bind (id label category count stack icon consumable usevalue description) (Utilities|Struct|BreakSTInventoryItem current))
 (if (> Quantity count) (return false))
 (if (== Quantity count)
  (Utilities|Array|RemoveIndex items Index)
  (else (Utilities|Array|SetArrayElem items Index (Utilities|Struct|MakeSTInventoryItem id label category (- count Quantity) stack icon consumable usevalue description) false)))
 (Default|CallOnInventoryChanged)
 (return true))''',
 'GetItemQuantity':'''(fn GetItemQuantity (ItemID)
 (Variables|Default|SetTotalQuantity 0)
 (for item (Variables|Default|GetInventoryItems)
  (bind (id label category count stack icon consumable usevalue description) (Utilities|Struct|BreakSTInventoryItem item))
  (if (== id ItemID)
   (Variables|Default|SetTotalQuantity (+ (Variables|Default|GetTotalQuantity) count))))
 (return (Variables|Default|GetTotalQuantity)))''',
 'HasItem':'''(fn HasItem (ItemID)
 (for item (Variables|Default|GetInventoryItems)
  (bind (id label category count stack icon consumable usevalue description) (Utilities|Struct|BreakSTInventoryItem item))
  (if (and (== id ItemID) (> count 0)) (return true)))
 (return false))''',
 'GetInventory':'''(fn GetInventory () (return (Variables|Default|GetInventoryItems)))'''
 }
 results={}
 for f,code in codes.items():
  call('write_graph_dsl',{'graph':{'refPath':root+f},'code':code})
  results[f]='compiled'
 return results




