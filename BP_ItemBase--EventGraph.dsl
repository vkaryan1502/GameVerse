(event EventBeginPlay)

(event Collision|EventActorBeginOverlap (OtherActor))

(event EventTick (DeltaSeconds))

(event EventInteract (Interactor)
  (bind _asbp_player (Utilities|Casting|CastToBP_Player Interactor))
  (CallFunction|PickupItem _asbp_player)
  (Actor|DestroyActor))

