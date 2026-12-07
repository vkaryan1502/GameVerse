(event EventBeginPlay
 (Variables|Default|SetIsOpen false)
 (Variables|Default|SetStorageAlpha 0.0)
 (Variables|Default|SetStorageGoal 0.0)
 (Rendering|SetVisibility (Variables|Default|GetDoorIndicatorMesh) false)
 (Actor|Tick|SetActorTickEnabled false))
(event EventTick (DeltaSeconds) (CallFunction|UpdateStorageMotion :DeltaSeconds DeltaSeconds))
(event EventInteract (Interactor)
 (bind player (Utilities|Casting|CastToBP_Player Interactor)
  (:then
   (if (Class|BPPlayer|CanPerformGameplay player) (CallFunction|ToggleStorage)))
  (:CastFailed)))


(event EventUpdateDoorPrompt
 (Utilities|IsValid (Variables|Default|GetCurrentPlayer)
  (:"Is Valid"
   (if (Variables|Default|GetIsOpen)
    (Class|BPPlayer|UpdateInteractionPrompt (Variables|Default|GetCurrentPlayer) "Press E to Close" (Variables|Default|GetStorageLabel))
    (else (Class|BPPlayer|UpdateInteractionPrompt (Variables|Default|GetCurrentPlayer) "Press E to Open" (Variables|Default|GetStorageLabel)))))))



