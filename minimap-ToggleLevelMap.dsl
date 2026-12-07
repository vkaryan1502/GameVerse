(fn ToggleLevelMap ()
 (bind widgets (Widget|GetAllWidgetsOfClass "/Game/UI/WBP_GameplayHUD.WBP_GameplayHUD_C" true))
 (for widget widgets
  (bind hud (Utilities|Casting|CastToWBP_GameplayHUD widget)
   (:then (Class|WBPGameplayHUD|ToggleFacilityMap hud))
   (:CastFailed))))
