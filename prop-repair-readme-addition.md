
### Prop repair follow-up — 30 October 2026

- Raised both surgery-room tool carts from Z=0 to the room floor at Z=180 cm. Their monitors, vials, caps, record sheets and monitor fasteners now form supported assemblies instead of floating above buried carts.
- Enabled two-sided rendering on the imported storage materials so cabinet backs, side panels and opened doors remain visible from inside. The fix applies to every placed instance sharing these materials.
- Restored blocking collision on imported furniture and storage bodies/moving panels. Static meshes use their actual triangle geometry for static collision, including double-sided triangle collision. Decorative lamps and small shelf dressing keep their existing settings.
- Validation: all 12 chairs blocked player-sized capsule sweeps, and the real player was stopped by a chair. All 249 tested solid mesh components had collision enabled in a fresh play session. Both carts touched the correct floor and all nine cart-top monitor/vial/record support traces passed. All 100 storage units still reached their open and closed targets, with intermediate animation and player E-interaction checks passing.
