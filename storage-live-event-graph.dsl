(event EventBeginPlay
  (CallFunction|InitializeStorage))

(event EventInteract (Interactor)
  (if (|GetbIsLocked)
    (bind _asbp_player (Utilities|Casting|CastToBP_Player Interactor))
    (bind _haskey (Class|BPCInventory|HasKeycard (|GetBPC_Inventory _asbp_player) (Variables|Default|GetRequiredKeycard)))
    (if _haskey
      (Audio|PlaySoundAtLocation (Variables|Audio|GetUnlockSound) (Transformation|GetActorLocation))
      (|SetbIsLocked false)
      (Class|BPDoor|UpdateDoorLight)
      (Class|BPDoor|OpenDoor)
      (else
        (Audio|PlaySoundAtLocation (Variables|Audio|GetLockedSound))
        (Class|BPDoor|FlashAccessDenied)
        (Development|PrintString "Access Denied")))
    (else
      (Class|BPDoor|OpenDoor))))

(event Custom|PlayDoorTimeline
  (Audio|PlaySoundAtLocation (Variables|Audio|GetDoorOpenSound))
  (bind _alpha (|TL_DoorRotation 0.0)
    (:Update
      (Transformation|SetRelativeRotation (Variables|Default|GetDoorPivot) (Math|Rotator|Lerp(Rotator) (Variables|Default|GetClosedRotation) (Variables|Default|GetOpenRotation) _alpha)))))

(event Custom|CloseDoorTimeline
  (Audio|PlaySoundAtLocation (Variables|Audio|GetDoorCloseSound))
  (bind _alpha (|TL_DoorRotation 0.0)
    (:Update
      (Transformation|SetRelativeRotation (Variables|Default|GetDoorPivot) (Math|Rotator|Lerp(Rotator) (Variables|Default|GetClosedRotation) (Variables|Default|GetOpenRotation) _alpha)))))

(event Custom|FlashAccessDenied
  (Audio|PlaySoundAtLocation (Variables|Audio|GetLockedSound))
  (bind _flash (|TL_FlashIndicator 0.0)
    (:Update
      (Rendering|Material|SetScalarParameterValue (Variables|Default|GetDoorIndicatorMaterial) (Variables|Default|GetEmissiveIntensity) (Math|Float|Lerp 20.000000 80.000000 _flash)))))

(event OnComponentBeginOverlap(InteractionBox) (OverlappedComponent OtherActor OtherComp OtherBodyIndex bFromSweep SweepResult)
  (bind _asbp_player (Utilities|Casting|CastToBP_Player OtherActor))
  (bind _output_get (Variables|Default|SetCurrentPlayer _asbp_player))
  (Variables|Default|SetCanInteract true)
  (Class|BPPlayer|ShowInteractionWidget _output_get)
  (Class|BPDoor|UpdateDoorPrompt))

(event EventTick (DeltaSeconds)
  (CallFunction|UpdateStorageMotion DeltaSeconds))

(event OnComponentEndOverlap(InteractionBox) (OverlappedComponent OtherActor OtherComp OtherBodyIndex)
  (bind _asbp_player (Utilities|Casting|CastToBP_Player OtherActor))
  (Class|BPPlayer|HideInteractionWidget _asbp_player)
  (Variables|Default|SetCanInteract false)
  (Variables|Default|SetCurrentPlayer 0))

