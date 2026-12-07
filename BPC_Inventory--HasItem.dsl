(fn HasItem (ItemID)
  (for _array_element (Variables|Default|GetInventoryItems)
    (if (Utilities|Name|Equal(Name) ItemID (Utilities|Struct|BreakSTInventoryItem _array_element))
      (return true)
      (else
        (Utilities|Array|ForEachLoopwithBreak 0
          (:Completed
            (return false)))))))

