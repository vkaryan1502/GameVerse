(fn UpdateDoorPrompt ()
 (Utilities|IsValid (Variables|Default|GetCurrentPlayer)
  (:"Is Valid"
   (if (Variables|Default|GetIsOpen)
    (Class|BPPlayer|UpdateInteractionPrompt (Variables|Default|GetCurrentPlayer) "Press E to Close" (Variables|Default|GetStorageLabel))
    (else (Class|BPPlayer|UpdateInteractionPrompt (Variables|Default|GetCurrentPlayer) "Press E to Open" (Variables|Default|GetStorageLabel)))))))

