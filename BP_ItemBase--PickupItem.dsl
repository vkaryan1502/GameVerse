(fn PickupItem (Player)
  (bind _success (ListView|AddItem (Actor|GetComponentByClass Player "/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory_C") (Variables|Default|GetItemData)))
  (return _success))

