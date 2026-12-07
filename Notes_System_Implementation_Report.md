# Shadow Escape — Notes and Documents System

Completed and saved on 3 November 2026. Project: `C:\Users\vk285\Documents\Shadow_Escape\ShadowEscape.uproject`.
Runtime implementation is Blueprint-only. No C++ source was created or modified. Editor Python scripts were used for authoring and verification.

## Existing systems inspected and reused

- `/Game/Blueprints/Characters/BP_Player`: existing E interaction, nearby-item detection/prompt, inventory state, gameplay gates and death flow.
- `/Game/Blueprints/Items/BP_ItemBase`: existing mesh, pickup collision and proximity mechanism.
- `/Game/Blueprints/Interfaces/BPI_Interactable`: inherited interaction contract.
- `/Game/UI/WBP_Interaction`: existing world interaction prompt and widget scaffold.
- `/Game/UI/WBP_Inventory`, `/Game/UI/WBP_GameplayHUD`: existing UI architecture, fonts, menu input behavior and HUD integration.
- `/Game/Input/IMC_Default`, `/Game/Input/Actions/IA_Interact`: existing Enhanced Input configuration.
- Existing third-person player controller/game mode and `/Game/Blueprints/BP_ShadowEscapeGameInstance`: existing game architecture retained. No SaveGame asset/system was found.

## Created assets

| Asset | Purpose |
|---|---|
| `/Game/Blueprints/Items/BP_InteractableNote` | Child of the existing BP_ItemBase, using its interaction interface and proximity detection |
| `/Game/UI/WBP_NoteReader` | Shared document reader and discovered-notes journal |
| `/Game/UI/WBP_NoteJournalEntry` | Clickable journal row that opens its discovered document |
| `/Game/Input/Actions/IA_NotesJournal` | Boolean action, J key, Started once per press |

Existing assets modified: `BP_Player`, `IMC_Default` and `/Game/Maps/LVL_Facility`.
No existing room layout or level prop was replaced. The original prompt, doors, inventory, health and weapon systems remain in use.

## Controls and behavior

- **E** uses the existing IA_Interact and BPI_Interactable path. Nearby readable notes show **E — Read Note** and the note title.
- Reading validates eligibility, player state and distance, then passes the note data to one reusable reader instance.
- Notes remain in the world. Reading marks them discovered and records them by NoteID, preventing duplicate journal entries.
- **J** opens the discovered-notes journal. Undiscovered documents remain hidden. Clicking a row rereads its document without a world-distance requirement.
- **Escape** and the **ESC / CLOSE** button call the same CloseNoteReader logic. The Escape event is handled by the widget, including after scrolling.
- Reading uses UI-only input and balanced movement/look input locks. Movement, camera, interaction, firing and competing player menus are blocked while reading; the world is not paused.
- Closing removes the reader from the viewport, restores the previous cursor visibility, restores game input and releases the input locks.
- Player death closes the reader before the existing game-over flow takes over.

## Widget structure and styling

The reader follows the reference's dark, two-column composition:

- Full-screen translucent dark overlay.
- Responsive ScaleBox with a 1280 × 680 design canvas.
- Left sepia paper panel with category, title and clipped document preview; an optional image replaces the printed preview and retains its proportions.
- Right title/category, divider, and scrollable full message body.
- Muted gold accents, regular body text and bold headings using the existing widget font.
- Close and Journal controls at the bottom.
- Journal mode replaces the left preview with discovered-note buttons and an empty-state message when appropriate.

Button delegates are explicitly wired to CloseReader, ToggleJournal and SelectNote. The root widgets allow child hit-testing. Keyboard and mouse behavior were verified in the viewport.

## Example notes placed

Saved in `LVL_Facility`, under the `Gameplay/Notes` Outliner folder, near the existing PlayerStart:

1. **Containment Protocol** — ID `Z13_DIRECTIVE_04`, Research. A 4,194-character document for long-text scrolling.
2. **The Last Observation** — ID `Z13_OBSERVATION_17`, Personal Log.
3. **Lower Gate Route** — ID `Z13_LOWER_GATE_ROUTE`, Logistics. Uses the existing `/Game/UI/Maps/T_UndergroundFacilityMap` as an optional image.

All three are saved as readable and undiscovered. Default world representation is A4-sized paper using the existing cube mesh and `/Game/Maps/Underground_City_Geometry/M_Lab_Document_Paper` material.

## Designer usage

Drag BP_InteractableNote into a level and edit:

- NoteID — give each distinct document a unique ID.
- NoteTitle and NoteContent — Text fields; multiline content is supported.
- NoteCategory — Name.
- NoteImage — optional Texture2D.
- NoteMesh — optional replacement mesh; adjust actor transform for the chosen asset.
- bPlayerCanRead — eligibility switch.
- NoteInteractionRange — interaction radius/distance, in Unreal centimeters.

No node-level manual setup remains for the supplied map and assets.

## Verification

**41 automated assertions passed:**

- 30 reader/journal checks: placement, existing E interaction, correct title and complete content, discovery, retained world note, one reader instance, movement/look blocking, unpaused world, duplicate prevention, scroll extent, journal filtering, rereading, optional image, closing and repeated input restoration.
- 5 existing-system regressions: E door open, E door close, ammo pickup, pistol pickup and keycard pickup after reading.
- 6 edge cases: unreadable notes, out-of-range rejection, clearing the note target when leaving range, successful reading after rejected attempts, and reader cleanup on death.

Actual viewport checks also passed for E, Escape, J, mouse Close, clicking a journal entry and mouse-wheel scrolling. Mouse Close and Escape restored gameplay without ending PIE.

Final compile audit used warnings as errors. BP_Player, BP_InteractableNote, WBP_NoteReader and WBP_NoteJournalEntry are all UP_TO_DATE. Exactly one J mapping and one Started event connection exist.

Evidence in this workspace:
`notes-runtime-test.json`, `notes-regression-results.json`, `notes-edge-tests.json`, `notes-physical-close-passed.json`, `notes-physical-selection-passed.json`, `notes-physical-scroll-passed.json`, `notes-physical-escape-passed.json`, `notes-final-audit.json`.
Backups: `Notes_Backup_20261103`.

## Persistence and existing limitation

Discovery is stored on the existing player for the current level/play session. It resets when that player is recreated or the level is reloaded. There is no disk persistence yet. A future Blueprint SaveGame can store discovered NoteIDs and restore them when placed notes initialize; a content-data record/catalog would support rereading across level travel. No complex save system was added.

The existing StartGameplayMusic missing SpawnSound2D/FadeIn reference still reports at PIE startup; it predates this notes work. No audio assets or sound behavior were added by the notes system.
