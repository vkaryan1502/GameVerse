(fn HasKeycard (KeycardType)
  (return (Utilities|Array|ContainsItem (Variables|Default|GetOwnedKeycards) KeycardType)))

