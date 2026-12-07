# Shadow Escape — The Nocturne Heist

A complete browser stealth adventure rendered in first-person 3D using a dependency-free Canvas raycasting engine. Walls are textured vertical geometry; characters and props use procedural billboard sprites. No external game engine or image assets are required. Optional Google fonts fall back to installed fonts offline.

## Run

Open `index.html` directly in a modern desktop browser, or serve this directory:

```sh
python -m http.server 8000
```

Then open http://localhost:8000. Keyboard and mouse are required. Click the scene for mouse look; the arrow keys also turn the camera. Browser pointer-lock support is optional.

## Controls

| Key | Action |
| --- | --- |
| WASD / up & down | Move |
| Mouse / left & right arrows | Look |
| Shift | Sprint |
| C / Ctrl | Toggle crouch |
| E | Interact / open and close doors / enter and leave wardrobes |
| Q | Throw a bottle forward |
| X | Break a nearby vase |
| H | Use medicine |
| I / J | Inventory / clue journal |
| Escape | Close panel / pause |

## Mission

1. Read the groundskeeper’s note just ahead of the start. It identifies the three randomized key locations in unlocked rooms.
2. Find the Library, Study and Gallery keys. The entrance is in the center of the south facade; alternate entrances are on the east and west sides.
3. Unlock these rooms, read their notes and solve their shelf compartments. Notes are saved in the journal. Each new run randomizes all three puzzle solutions.
4. Combine all three fragments with **Assemble master key** in the inventory.
5. Unlock the central treasure room and take the Nocturne artifact.
6. Evade the heightened patrols and return to the south gate, where you started.

Read the room names on the HUD and reveal the minimap as you explore. The map never displays guards or undiscovered items. A key-shaped golden sprite on the floor marks each chamber key. Solid bookshelves, wardrobes, tables, beds, doors and walls block sight and projectiles. Closed unlocked doors can be used by guards. Every door into a locked chamber requires its matching key; there is no back-door bypass.

The journal and inventory pause the game. Shelf puzzles stay live: guard patrols and projectiles continue. Darkness and crouching reduce detection rate; they do not guarantee invisibility. Hiding after a guard saw you will compromise the wardrobe. Guards investigate noisy doors, footsteps, glass, bottles and shots, search the last known position, then return to their routes. Sprinting consumes stamina and can break nearby vases. Glass stays noisy underfoot. Medicine heals 40 health; bottles and medicine stack to five per slot. Quest items occupy protected storage outside the eight-slot consumable bag.

## Files

- `index.html`: game canvas, HUD and UI shell.
- `style.css`: responsive interface and overlays.
- `game.js`: world generation, simulation, audio, AI, puzzles, inventory and renderer.
- `verify.cjs`: headless simulation regression checks using Node.js built-ins (no dependencies).

## Technical notes

The renderer uses DDA grid traversal, pinhole camera projection, per-column sprite occlusion, procedural textures, distance fog, a sampled floor, a distant city skyline and flashlight pools. Sprites face the camera; this is a first-person 2.5D raycast presentation rather than a polygon-mesh engine. There are twelve connected mansion rooms and a walkable garden loop.

Movement and projectiles use substepped collision. Guards use breadth-first grid pathfinding and open unlocked doors. A centralized noise-event list controls hearing, with closed doors and walls attenuating sound. Simulation uses clamped delta time, and restart rebuilds all mutable world state. Sound initializes after Play. Sound and ambience toggles are in Pause.

The read-only `window.ShadowEscape` diagnostic interface exposes state and geometry queries for inspection. All progress stays in the current browser session; there is no save system.
