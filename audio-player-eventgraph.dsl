(event EventBeginPlay
  (bind _returnvalue (UserInterface|CreateWidget "/Game/UI/WBP_Interaction.WBP_Interaction_C" (Game|GetPlayerController 0)))
  (bind _output_get (Variables|Default|SetInteractionWidget _returnvalue))
  (UserInterface|Viewport|AddToViewport _output_get)
  (Widget|SetVisibility _output_get "Hidden")
  (CallFunction|InitializeInventorySystems))

(event EnhancedInputActionIA_Move (ActionValue_X ActionValue_Y ElapsedSeconds TriggeredSeconds InputAction))

(event EnhancedInputActionIA_Look (ActionValue_X ActionValue_Y ElapsedSeconds TriggeredSeconds InputAction))

(event Touch|EventPrimaryThumbstick (Axis_X Axis_Y)
  (Class|BPGuard|Move Axis_X Axis_Y))

(event Touch|EventSecondaryThumbstick (Axis_X Axis_Y)
  (CallFunction|Aim Axis_X Axis_Y))

(event EnhancedInputActionIA_MouseLook (ActionValue_X ActionValue_Y ElapsedSeconds TriggeredSeconds InputAction))

(event EnhancedInputActionIA_Jump (ActionValue ElapsedSeconds TriggeredSeconds InputAction))

(event EnhancedInputActionIA_Sprint (ActionValue ElapsedSeconds TriggeredSeconds InputAction))

(event EnhancedInputActionIA_Crouch (ActionValue ElapsedSeconds TriggeredSeconds InputAction))

(event Touch|EventTouchJumpStart
  (Character|Jump))

(event Touch|EventTouchJumpEnd
  (Character|StopJumping))

(event EnhancedInputActionIA_Interact (ActionValue ElapsedSeconds TriggeredSeconds InputAction))

(event N (Key))

(event Custom|ShowInteractionWidget
  (Widget|SetVisibility (Variables|Default|GetInteractionWidget)))

(event Custom|HideInteractionWidget
  (Widget|SetVisibility (Variables|Default|GetInteractionWidget) "Hidden"))

(event I (Key))

(event F (Key))

(event Game|Damage|EventAnyDamage (Damage DamageType InstigatedBy DamageCauser)
  (CallFunction|ApplyHealthDamage Damage))

(event M (Key))

(event H (Key))

