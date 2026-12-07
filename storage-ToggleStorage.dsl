(fn ToggleStorage ()
 (Variables|Default|SetIsOpen (not (Variables|Default|GetIsOpen)))
 (Variables|Default|SetStorageGoal (select (Variables|Default|GetIsOpen) 1.0 0.0))
 (Utilities|Time|SetTimerbyFunctionName :Object self :FunctionName "StepStorageAnimation" :Time 0.02 :bLooping true)
 (CallFunction|UpdateDoorPrompt))



