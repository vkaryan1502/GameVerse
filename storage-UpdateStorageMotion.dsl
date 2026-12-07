(fn UpdateStorageMotion (DeltaSeconds)
 (Variables|Default|SetStorageAlpha (Math|Interpolation|FInterptoConstant (Variables|Default|GetStorageAlpha) (Variables|Default|GetStorageGoal) DeltaSeconds 2.5))
 (bind angle (* (Variables|Default|GetStorageAlpha) (Variables|Default|GetStorageAngle)))
 (if (< (Variables|Default|GetStorageMotion) 1)
  (Transformation|SetRelativeRotation (Variables|Default|GetDoorPivot) (Math|Rotator|MakeRotator :Roll 0.0 :Pitch 0.0 :Yaw angle) false true)
  (elif (< (Variables|Default|GetStorageMotion) 2)
   (Transformation|SetRelativeRotation (Variables|Default|GetDoorPivot) (Math|Rotator|MakeRotator :Roll angle :Pitch 0.0 :Yaw 0.0) false true)
   (else (Transformation|SetRelativeLocation (Variables|Default|GetDoorPivot) (Math|Vector|MakeVector 0.0 (* (Variables|Default|GetStorageAlpha) (Variables|Default|GetStorageTravel)) 0.0) false true))))
 (if (<= (* (- (Variables|Default|GetStorageAlpha) (Variables|Default|GetStorageGoal)) (- (Variables|Default|GetStorageAlpha) (Variables|Default|GetStorageGoal))) 0.0001) (Utilities|Time|ClearTimerbyFunctionName :Object self :FunctionName "StepStorageAnimation")))


