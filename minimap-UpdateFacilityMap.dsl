(fn UpdateFacilityMap ()
 (if (and (Variables|Default|GetFacilityMapVisible) (Variables|Default|GetHUDInitialized))
  (bind (px py pz) (Math|Vector|BreakVector (Transformation|GetActorLocation (Variables|Default|GetPlayerReference))))
  (Layout|CanvasSlot|SetPosition (Variables|Default|GetFacilityPlayerMarkerSlot) (Math|Vector2D|MakeVector2D (+ 90.0 (* 0.058 (+ px 3600.0))) (+ 104.0 (* 0.058 (+ py 7500.0)))))))

