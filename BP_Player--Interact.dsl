(fn Interact (Interactor)
  (bind _hitactor (Collision|BreakHitResult (Collision|LineTraceByChannel (Variables|Default|SetStart (Transformation|GetWorldLocation (Variables|Camera|GetFollowCamera))) (Math|Vector|vector+vector (Variables|Default|SetStart (Transformation|GetWorldLocation (Variables|Camera|GetFollowCamera))) (Math|Vector|vector*vector (Transformation|GetForwardVector (Variables|Camera|GetFollowCamera)) (Variables|Default|GetInteractionDistance))) "TraceTypeQuery1" false 0 "ForDuration" false)))
  (bind _followcamera (Variables|Camera|GetFollowCamera))
  (bind _output_get (Variables|Default|SetStart (Transformation|GetWorldLocation _followcamera)))
  (bind (_outhit _returnvalue) (Collision|LineTraceByChannel _output_get (Math|Vector|vector+vector _output_get (Math|Vector|vector*vector (Transformation|GetForwardVector _followcamera) (Variables|Default|GetInteractionDistance))) "TraceTypeQuery1" false 0 "ForDuration" false))
  (if _returnvalue
    (if (Utilities|DoesObjectImplementInterface _hitactor "/Game/Blueprints/Interfaces/BPI_Interactable.BPI_Interactable_C")
      (Development|PrintString "\"TRACE HIT\"")
      (Class|BPIInteractable|Interact _hitactor self))
    (else
      (Development|PrintString "\"TRACE Miss"))))

