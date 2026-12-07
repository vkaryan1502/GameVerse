(fn AddItem (NewItem)
  (Variables|Default|SetFoundIndex (Variables|Default|GetFoundIndex))
  (for _array_element (Variables|Default|GetInventoryItems)
    (if (Utilities|Name|Equal(Name) (Utilities|Struct|BreakSTInventoryItem _array_element) (Utilities|Struct|BreakSTInventoryItem NewItem))
      (Variables|Default|SetFoundIndex (Utilities|Array|ForEachLoop (Variables|Default|GetInventoryItems)))
      (Utilities|Array|ForEachLoopwithBreak 0)))
  (if (== (Variables|Default|GetFoundIndex) -1)
    (Utilities|Array|Add (Variables|Default|GetInventoryItems) NewItem)
    (return true)
    (else
      (if (Utilities|Struct|BreakSTInventoryItem NewItem)
        (Utilities|Array|SetArrayElem (Variables|Default|GetInventoryItems) (Variables|Default|GetFoundIndex) (Utilities|Struct|MakeSTInventoryItem (Utilities|Struct|BreakSTInventoryItem (Utilities|Array|Get(aref) (Variables|Default|GetInventoryItems) (Variables|Default|GetFoundIndex))) (Utilities|Struct|BreakSTInventoryItem (Utilities|Array|Get(aref) (Variables|Default|GetInventoryItems) (Variables|Default|GetFoundIndex))) (Utilities|Struct|BreakSTInventoryItem (Utilities|Array|Get(aref) (Variables|Default|GetInventoryItems) (Variables|Default|GetFoundIndex))) (+ (Utilities|Struct|BreakSTInventoryItem (Utilities|Array|Get(aref) (Variables|Default|GetInventoryItems) (Variables|Default|GetFoundIndex))) (Utilities|Struct|BreakSTInventoryItem NewItem)) (Utilities|Struct|BreakSTInventoryItem (Utilities|Array|Get(aref) (Variables|Default|GetInventoryItems) (Variables|Default|GetFoundIndex))) (Utilities|Struct|BreakSTInventoryItem (Utilities|Array|Get(aref) (Variables|Default|GetInventoryItems) (Variables|Default|GetFoundIndex)))))
        (return true)
        (else
          (return false))))))

