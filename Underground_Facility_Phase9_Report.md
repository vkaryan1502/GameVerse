# Underground Facility — Phase 9: Final Environment Pass

Target: existing `/Game/Maps/Underground_city_lvl` in `C:\Users\vk285\Documents\Shadow_Escape\ShadowEscape.uproject`.

## Final environment changes

- Added 62 restrained, low-opacity surface-wear overlays: one floor patch and one wall patch for each of the 31 existing floor areas. The flooded room's floor patch uses its dry perimeter. The overlays are nonblocking, share one material, cast no shadows and cull at 18 metres. Projected decals were replaced after close-range inspection found they did not render reliably.
- Added eight abandoned report sheets on existing office, dormitory, surgery and workshop furniture. These are nonblocking and use existing geometry and materials.
- Added one bounded facility post-process volume: exposure compensation −0.85 EV, reduced bloom and gradual exposure adaptation. It does not apply an unbound effect across the project.
- Balanced 19 leftover high-intensity architecture lights (6,500–8,000) to 500–600, preserving the stronger central research-array landmark. Reduced broad emergency spill in the service, quarantine and exit areas.

## Performance review

- Point-light count stays at 152. Shadow-casting point lights reduced from 111 to 56 by retaining key architectural shadows and removing redundant fill-light shadows.
- Interior lights fade between 20 and 25 metres. Small, nonblocking decorative meshes (1,088 existing actors) have shadows disabled and a 22-metre draw distance. Solid architecture and door collision remain intact.
- Retained the project's Lumen, virtual-shadow and ray-tracing configuration. No global rendering settings, input mappings or gameplay Blueprints were changed.
- Retained individually editable modular actors. No large asset pack, additional particle system or animated screen was added.

Fixed-view Play-in-Editor samples, five measured seconds after a two-second warmup at each view:

| View | Before mean frame time | After mean frame time | After approximate FPS | After 95th percentile |
|---|---:|---:|---:|---:|
| Central hall | 17.42 ms | 17.22 ms | 58.1 | 20.46 ms |
| Water chamber | 17.05 ms | 17.17 ms | 58.2 | 20.30 ms |
| Quarantine | 17.11 ms | 17.26 ms | 57.9 | 21.41 ms |

These are world-frame delta samples with editor overhead and a roughly 60 FPS cap. They do not establish a measurable speedup and are not a packaged-build or GPU benchmark. The verified optimization is the reduced shadow-light count and bounded rendering distances while retaining similar measured frame times after the added dressing.

## Assets and organization

One missing shared material was created: `/Game/Maps/Underground_City_Geometry/M_Facility_Localized_Grime_Decal`. Its final version is a simple translucent surface material used on very thin existing cylinder meshes for localized damp stains; the initial projected-decal implementation was replaced. All other assets were reused.

New actors use `P9_` labels and the folders `Underground_City/Facility_Decals`, `Facility_Environmental_Props/Final_Dressing`, and `Facility_Lighting`. No Fab import or manual editor operation is required for this pass. Equipment continues to use the modular substitutes built in earlier phases; this pass does not replace them with scanned or purchased laboratory models.

## Validation artifacts

- `phase9-final-validation.json`: saved-map preservation, collision, materials, room representation and runtime-proof checks.
- `phase9-player-traversal.json`: actual player movement tests spanning all 18 room/corridor sections, stairs, doors and full exit route.
- `phase9-runtime-navigation.json`: all 31 floor-area paths with doors open and integrated isolation-door checks.
- `phase9-profile-before.json`, `phase9-profile-after.json`: frame-time samples.
- `phase9-lighting-optimization.json`: exact per-light changes and small-prop list.
- `phase9-dressing.json`, `phase9-surface-overlays.json`, `phase9-exposure.json`: additions and local exposure bounds.
- `Facility_Phase9_Backup_20261029/Underground_city_lvl.umap`: pre-pass backup.

Final previews: `Room01_Phase9_Preview.png`, `Room03_Phase9_Preview.png`, `Room07_Phase9_Preview.png`, `Room09_Phase9_Preview.png`, `Room14_Phase9_Preview.png`, `Room16_Phase9_Preview.png`, `Room17_Phase9_Preview.png`, `Room18_Phase9_Preview.png`.



## Final saved result

All 29 actual-player movement tests passed across all 18 sections, including the continuous entrance-to-exterior route. All 31 floor-area navigation paths were complete with doors open. The eight existing doors remain saved closed and unlocked. All 4,569 pre-pass actors and their transforms were preserved. The final map contains 4,640 actors: 62 surface-wear overlays, eight report sheets and one local exposure volume were added. Collision passed for 616 architecture actors; no missing static meshes/materials or final material compile errors were found. The map was saved, reopened and checked again; no dirty map packages remain. Final profiling with the visible overlays was approximately 58 FPS at all three sampled viewpoints.

The runtime route test preceded the final visual-only overlay replacement. Replacement overlays have collision disabled and do not change navigation or architecture. Their persistence and nonblocking state were verified after reopening.

