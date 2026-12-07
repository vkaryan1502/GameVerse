from pathlib import Path
import json
j=json.load(open('underground-facility-phase1-inspection.json'))
floors={a['label']:a for a in j['actors'] if a['label'].startswith('Floor_')}
rows=[]
for name in ['Upper_Main','Upper_Right_Annex','Central_Hall','Left_Middle_Chamber','Right_Main_Chamber','Right_Upper_Chamber','Right_Upper_Nook','Sleeping_Main','Lower_Right_North','Lower_Right_South','Lower_West_Chamber','Lower_Central_Chamber']:
 a=floors['Floor_'+name];s=a['bounds_size'];z=a['bounds_center'][2]+s[2]/2
 rows.append(f"| {name} | {s[0]/100:.2f} × {s[1]/100:.2f} m | {z:.0f} cm |")
text='''# Underground research facility — Phase 1 inspection and construction plan

Inspected 29 October 2026. **This pass is inspection only**, following the brief's “Begin with Phase 1 only” instruction. No room has been claimed complete, no replacement level was created, and construction has not started.

## Confirmed project and target

- Project: `C:\\Users\\vk285\\Documents\\Shadow_Escape\\ShadowEscape.uproject`.
- Existing target: `/Game/Maps/Underground_city_lvl`.
- File: `Content/Maps/Underground_city_lvl.umap`.
- The target was already open in Unreal Editor. It was inspected directly, including the upper main hall at approximately player eye height.
- Installed editor reports **5.8.4-58902052, UE5 Release5.8**. The project association is5.8. No engine version was changed.
- World Settings has `worldPartition=None`. The level API returned the single persistent level. No sublevel was loaded; the private streaming-level array was not exposed through the inspected property API.
- No level GameMode override. The project inherits `/Game/ThirdPerson/Blueprints/BP_ThirdPersonGameMode`.
- Editor startup and game default maps remain `/Game/Maps/LVL_Facility`; opening the underground map did not change those settings.
- Existing rendering configuration includes Lumen GI/reflections, virtual shadow maps, mesh distance fields, DX12/SM6, ray tracing and Substrate. Static lighting is disabled. Those settings were inspected and retained.

## Backup and preservation

Backup folder: `C:\\Users\\vk285\\Documents\\New folder\\Facility_Phase1_Backup_20261029`.

It contains the original `Underground_city_lvl.umap`, both existing `Underground_City_Geometry` mesh assets, and a SHA-256 manifest. The target has no corresponding external-actor directory that needed copying. At the end of inspection:

- Map source hash matched the backup hash.
- Actor count remained728.
- Dirty map package list was empty.
- No geometry, actor placement, material, Blueprint, input mapping, GameMode or project setting was changed.
- Temporary viewport inspection views were returned to the captured starting view.

The backup is outside Content. It is not a replacement gameplay level.

## Existing level contents

| Existing content | Count |
| --- | ---: |
| Total actors | 728 |
| Static mesh actors | 609 |
| Wall sections | 367 |
| Flat floor sections | 31 |
| Stair mesh pieces | 84 across11 stair groups |
| Ceiling/roof sections | 127, including29 stair-roof repair pieces |
| Point lights | 111 |
| Landscape | 1 actor,6 components |
| PlayerStart | 1 |
| Mannequin scale-reference skeletal actor | 1 |

The remaining actors are the existing directional light, skylight, sky atmosphere, volumetric cloud and height fog.

All609 static mesh actors use the existing `/Game/Maps/Underground_City_Geometry/SM_Playable_Modeling_Box`. It loaded successfully and has a simple box collider. All609 components report QueryAndPhysics collision. The mesh has no explicit material slots/assigned surface materials in this inspection; the viewport shows the prototype grid appearance. The landscape also has no assigned landscape material.

The architecture is already organized under `Underground_City/Floors`, `Walls`, `Stairs`, `Ceilings`, `Landscape`, `Gameplay` and `Interior_Lighting`. This organization and the repaired stair/roof relationships should be retained.

There are no placed laboratory props, animal cages, water basin, security-door Blueprints, guard actors, NavMeshBoundsVolume or RecastNavMesh in this map. The existing mannequin is a scale reference, not an animal or infected character. No existing city/building district or road network was found in this actor inventory; the current scene is an enclosed underground-style blockout over a landscape.

### Dimensions and elevation

Coordinates use Unreal centimetres, X/Y horizontal and Z up. Existing floor surface elevations include0,180,360,540,720 and900 cm. All31 flat-floor centres have500 cm of vertical clearance to the sampled overhead ceiling. That is a centre-point geometric audit, not a full capsule sweep or traversal certification.

Standard walls are30 cm thick. There are319 walls with500 cm height and48 transition/support walls with540 cm height. The landscape bounds are approximately126 ×189 metres. Existing passage widths include360 cm and420 cm corridors, plus810 cm widened routes and stair approaches.

| Existing space | Floor footprint | Floor surface Z |
| --- | --- | --- |
'''+ '\n'.join(rows)+'''

The existing `Upper_Main` room is the strongest candidate for Room01. Its footprint is larger than the brief's suggested20 ×20 metres, leaving enough space for a circular landmark, workstations and clear circulation without rebuilding the shell. Preserve its720 cm floor datum and the existing stair connections.

The raised floors are intentional previous work. Do not flatten the facility, reset its elevations, move the landscape or replace the stairs merely to match the reference perspective. A convincing buried-facility exterior/entry treatment still needs planning; currently the landscape actor's origin is at Z=-60 cm and there is no abandoned-city art above the rooms.

### Lighting and navigation findings

The111 point lights are movable and shadow-casting:96 at intensity8000 and15 at6500. There is also a movable directional light and a skylight. The present look is evenly lit prototype geometry, not the reference's cold, worn laboratory environment.

Room01 should reuse and retune its12 existing point lights rather than add another complete lighting layer. Later passes should review shadow overlap and use fewer important shadow sources, with inexpensive accents/emissive fixtures where appropriate. No FPS or GPU performance claim is made by this inspection.

Navigation is enabled in World Settings, but this map has no navigation bounds or Recast actor. The earlier doorway/navigation fix in LVL_Facility does not establish navigation in this separate map. A new bounds volume/navmesh will be needed during architectural validation, using the existing player/guard dimensions and sufficiently wide doorways. No AI or gameplay logic needs replacement.

## Available assets verified

The project asset registry returned89 static meshes,2 skeletal meshes,72 materials,30 material instances and1 Niagara system. Static mesh distribution:50 Starter Content,20 SketchFab,13 LevelPrototyping,4 map/modeling assets and2 Blueprint-folder meshes.

Imported SketchFab content is the existing battery set, health potion and flashlight. The other imported prop is the sword. These are not a laboratory environment kit. The visible Fab/Vault cache contained Game Animation Sample content, not a downloaded laboratory kit.

Seventeen selected architectural/prop meshes were loaded and their bounds/collision queried. Eight selected surface materials loaded successfully. Examples:

| Use | Existing verified assets |
| --- | --- |
| Modular shell and supports | `/Game/Maps/Underground_City_Geometry/SM_Playable_Modeling_Box`; `/Game/StarterContent/Architecture/Floor_400x400`, `Wall_Door_400x400`, `Pillar_50x500` |
| Basic furnishings | `/Game/StarterContent/Props/SM_Chair`, `SM_Shelf` |
| Door/window art | `/Game/StarterContent/Props/SM_Door`, `SM_DoorFrame`, `SM_GlassWindow` |
| Fixtures | `/Game/StarterContent/Props/SM_Lamp_Ceiling`, `SM_Lamp_Wall`, `SM_PillarFrame` |
| Pipes and circular landmark parts | `/Game/StarterContent/Shapes/Shape_Pipe`, `Shape_Pipe_90`, `Shape_Pipe_180`, `Shape_Cylinder`, `Shape_Torus`, `Shape_Cube` |
| Concrete surfaces | `/Game/StarterContent/Materials/M_Concrete_Poured`, `M_Concrete_Panels`, `M_Concrete_Grime`, `M_Concrete_Tiles` |
| Metal/glass/water | `/Game/StarterContent/Materials/M_Metal_Steel`, `M_Metal_Rust`, `M_Glass`, `M_Water_Lake` |

Names grouped in a row share its stated folder. Loading confirms the assets exist; their final surface scale, lighting and shader appearance still need validation when applied.

Mounted plugin content includes `/Fab`, `/Water`, Geometry Scripting and Modeling Tools. Water plugin inventory was recorded separately; there are no WaterBody actors configured in this map. A separate basin and editable surface using an existing material are the simplest first water-lab approach.

The installed APIs were checked: `GeometryScript_Primitives.append_box`, `GeometryScript_NewAssetUtils.create_new_static_mesh_asset_from_mesh` and `EditorActorSubsystem.spawn_actor_from_class` are available. They were not used to construct anything in this phase.

### Assets missing from the current project

No suitable specialist meshes were found for microscopes, centrifuges, specimen tanks, scientific consoles, medical carts, autopsy tables, bunk beds, lockers, toilets, laboratory instruments or research animals. Construct reusable modular substitutes where sensible. Use empty cages and occupancy/escape evidence unless suitable animal meshes are acquired; do not represent animals with distorted mannequins.

### Optional Fab candidates — not downloaded

These are selective prop sources, not replacement maps:

- **Modular Laboratory Equipment Pack — Suhad Ghaith.** The listing includes laboratory instruments, benches, glassware and pipe/wire tools. Unreal Engine format is listed. [Fab listing](https://www.fab.com/listings/5f0b97fd-8fd5-4ce0-9c7f-71472bcd9b3c?lang=en).
- **Laboratory Equipment Props -70+ Assets — Volodymyr Stepaniuk.** A scientific-prop source listed in Unreal Engine format. [Fab listing](https://www.fab.com/listings/74bd3229-8689-4c2c-abb8-006bc4fcb23a).
- **Medical Props Pack1 — Bad Rhino Studios.** Medical props and an adjustable overhead-light Blueprint are listed, in Unreal Engine format. [Fab listing](https://www.fab.com/listings/76e0924f-fbb3-423e-a1b5-ae1a794dfad1).

The accessible listing text did not establish explicit5.8.4 compatibility. Verify the selected engine version, delivery type and dependencies in Fab before acquisition/import. No purchase, download, import or compatibility test was performed. Optional imports are not required to begin modular architecture or Room01.

If imported later: open **Window → Get Content → Fab**, or **Content Drawer → Fab**. Select the exact product, inspect its technical details, and use **My Library → +** to add compatible content to the current ShadowEscape project. Keep publisher folders as delivered, select individual assets and leave demo maps/configuration out of the facility. Do not choose a delivery path that creates a new project. Confirm collision, scale and materials in Underground_city_lvl before broad placement. These UI entry points are documented in [Epic's Fab window guide](https://dev.epicgames.com/documentation/unreal-engine/fab-window-in-unreal-engine).

## Reference-image corrections

Use the visible captions and written room brief as the authority for room identity. The filenames become offset:

-01–05 match their room subjects.
-06 shows the control room with part of the animal holding area;07 contains a control-room edge and part of the water lab.
-08 still shows the water-lab/pool scene, despite its workshop filename.
-09 shows the research workshop;10 shows the office;11 the dormitory;12 the bathroom;13 surgery;14 utility;15 the tool room;16 corridor A;17 corridor B;18 isolation cells.
-There is no clear Room18 lower-exit/gate image in this attached set. Its written brief is sufficient for provisional planning.

The “ritual” reference should become scientific containment equipment, without fantasy-temple symbols. Individual perspective images provide atmosphere and room contents; they are not a dimensioned connected floor plan.

## Proposed staged construction

These assignments are a planning proposal, not completed room construction:

| Target | Proposed existing space |
| --- | --- |
|01 Main entrance/central research hall | Upper_Main |
|02 Secret research chamber | Upper_Right_Annex |
|03 Observation/experiment laboratory | Existing Central_Hall and its recesses |
|04 Small storage | Right_Upper_Nook |
|05 Animal holding | Right_Upper_Chamber |
|06 Control room | Partitioned portion of Left_Middle_Chamber |
|07 Infected-water experiment chamber | Right_Main_Chamber |
|08 Main research workshop | Remaining Left_Middle_Chamber area |
|09 Office/records | Lower_Right_North |
|10 Staff dormitory | Sleeping_Main |
|11 Bathroom/showers | Lower_Right_South |
|12 Surgery/autopsy | Lower_West_Chamber |
|13 Utility/maintenance | Sleeping_East_Vestibule and adjacent service space |
|14 Tool workshop | Western portion of Lower_Central_Chamber |
|15 Security corridor | Existing main links and Middle_Lower_Across |
|16 Damaged service corridor | Lower_Right_Spine and Lower_Central_West_Spine |
|17 Quarantine cells | Existing four Sleeping_Cell spaces and crosspassage |
|18 Lower security exit | Eastern/southern Lower_Central_Chamber and existing entrance-step endpoint |

The rooms sharing a large chamber require local partitions and aligned internal doorways, not disconnected additions. Confirm entrances before committing these subdivisions. Existing main routes and stairs remain the circulation backbone.

### Next stage — modular architecture, then Room01

1. Audit and label existing room entrances, floor/stair transitions and repaired roof edges. Retain the30 cm shell walls and5 metre clear height. Use a local modular grid for additions, without snapping the entire existing level and undoing alignment repairs.
2. Establish reusable concrete wall/ceiling treatment, steel supports, door-frame trim, pipe/duct sections, cable trays and grates from existing meshes. Create a new mesh/material only when no suitable equivalent exists. Confirm safe material overrides on the existing modeling-box mesh before treating the room.
3. Add/check navigation coverage and perform capsule/movement checks through corridors and stairs. Keep at least300–400 cm through primary routes and size new security portals for the existing human player and guard.
4. Complete Room01 in Upper_Main. Preserve the floor at Z720 cm, its connections to the annex and observation hall, and PlayerStart. Add a circular metal research/service landmark roughly8–10 metres across, with broad clear routes around it. Use a non-destructive floor treatment before considering any recess into the existing floor.
5. Place perimeter workstations, containment/display equipment, cabinets, supports, ceiling pipes, real light fixtures and readable safety signage. Keep the centre and connected exits open. Reuse existing concrete/steel/glass assets; model restrained equipment substitutes or use selected imported props as available.
6. Retune the existing Room01 lights to cold blue/neutral illumination, with limited red emergency accents. Check exposure, shadows and readability from the player camera; do not alter the project's global rendering setup.
7. Inspect collision, materials, doorway alignment and movement, then save the existing level and report Room01's actual results. Only then proceed through Rooms02–05,06–08,09–12,13–16, and17–18 in the brief's order.

For the water chamber, keep basin structure, walkways/railings and water surface separate. Preserve surrounding floor connections and dry routes. Avoid flooding other rooms or cutting their supporting geometry without a verified need.

## Validation limits and evidence

This phase inspected the live editor scene, actor transforms/bounds, collision modes, world settings, asset registry, selected asset loads, plugin content and backup integrity. No complete player walkthrough, AI navigation test, environment performance benchmark, packaged build or finished-room validation was performed. Those remain stage-specific work after construction begins.

Evidence files beside this report:

- `underground-facility-phase1-inspection.json` — full728-actor inventory and settings.
- `facility-project-asset-registry.json` — actual project asset paths/counts.
- `underground-facility-phase1-asset-verification.json` — selected loaded meshes/materials and persistent-level check.
- `underground-facility-phase1-geometry-audit.json` — floor-centre headroom, elevations, walls and collision counts.
- `phase1-supported-modeling-api.json`, `phase1-plugin-content-roots.json`, `phase1-water-plugin-inventory.json`.
- `underground-facility-phase1-final-state.json`, `facility-phase1-map-hash-check.json` — unchanged state and backup match.
'''
for a,b in [('actor count remained728','actor count remained 728'),('All609','All 609'),('All31','All 31'),('The111','The 111'),('There are319','There are 319'),('with500','with 500'),('with540','with 540'),('at6500','at 6500'),('at intensity8000','at intensity 8000'),('-01','- 01'),('-06','- 06'),('-08','- 08'),('-09','- 09'),('-There','- There'),('Z720','Z 720')]:text=text.replace(a,b)
Path('Underground_Facility_Phase1_Inspection.md').write_text(text,encoding='utf-8')
