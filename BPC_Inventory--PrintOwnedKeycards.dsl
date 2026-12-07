(fn PrintOwnedKeycards ()
  (for _array_element (Variables|Default|GetOwnedKeycards)
    (Development|PrintString (Utilities|String|EnumtoString _array_element))))

