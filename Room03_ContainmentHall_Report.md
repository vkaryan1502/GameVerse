# Room 03 — Animal Observation / Experiment Laboratory

Target: `/Game/Maps/LVL_Z13_ContainmentHall`. Saved successfully and reopened independently.

Inspected the Room03 brief, existing lab construction helpers, project materials and the saved hall layout. Added a 10 × 16 metre room east of the central hall, at the same Z240 floor elevation. A roofed 240cm-wide side connection joins the hall through a controlled opening in its east wall. Only that wall was split; Room02 remains intact. Backup: `Z13_Before_Room03.umap`.

Built four framed glass containment units, labelled A-04, A-03, P-02 and B-02, in two rows around a clear central aisle. Added examination pads, status indicators, cool internal fixtures and selective warning lights. The far wall has a large diagnostic screen and observation desks. Added an entrance-side sample-analysis bench and microscope assembly, specimen cabinet with six jars, side workstation, drainage grates, pipes, ceiling beams and cable tray. Full room and connection roofs remain visible and blocking.

Reused existing laboratory materials, glass, Poly Haven desks and existing SketchFab LED displays. No imports, C++, new Blueprints or sounds were added. Environmental record labels use the existing text-render system; they do not introduce new gameplay interactions.

Validation found 233 room actors, exactly four enclosure bases, both preserved Room02 tanks, visible BlockAll floors and roofs, and no blocking actor bounds within a 100cm-wide central route. Reviewed the actual saved room in `Z13_Room03_Interior.png`, with its roof intact. These bounds checks do not replace full character traversal or AI navigation tests.

Play mode started, but the existing BP_ShadowEscapeGameInstance StartGameplayMusic function raised an Accessed None error at FadeIn after SpawnSound2D. Stopped PIE safely; a clean gameplay test is therefore outstanding.

Remaining reference differences: no suitable animal asset was found by the asset-name search, so the pads are empty. Bespoke creature diagnostics, realistic blood/crack decals and the concept's dense small-prop detail are not reproduced. Room05 and a research corridor have not been built in this map; no exits into empty space were cut. The implemented composition is a playable-scale environment using available assets, not an exact reproduction of the concept artwork.
