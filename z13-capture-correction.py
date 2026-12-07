import unreal,json,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder')
task=unreal.AutomationLibrary.take_high_res_screenshot(1536,1024,str(R/'Z13_Reference_Comparison.png'),force_game_view=False)
(R/'Z13_Correction_Report.md').write_text('''# Z13 containment hall correction

Target: /Game/Maps/LVL_Z13_ContainmentHall. Reference image opened and visually inspected. Original map backed up as Z13_Correction_Backup_20261101.umap before editing.

Corrected platform center to normalized (50%,47%), outer diameter 938.4 cm (46.9% of room width). Both containment bay assemblies resized to 85% and moved to X=±410,Y=-700, preserving a visible central rear doorway. Front research stations moved inward; southern door assemblies moved to X=±520; front wall segments resized around the corrected openings. The main staircase remains centered and attached to the room floor.

Added architectural wall infills, reinforced rear entrance, clipped central hatch grille, concentric mechanism trims, radial access plates and staircase lamp housings. Reused existing project meshes and materials. No new audio. Added two low-intensity front fill lights for doorway/stair visibility. Roof and selected front walls are hidden temporarily in the editor comparison view; gameplay geometry remains present.

Saved successfully. Nine principal circulation samples have supporting floor collision. Elevated editor captures were visually compared with the reference after the position and architectural passes.

Remaining differences: containment bays use empty specimen platforms, perimeter equipment remains less dense and less bespoke than the reference, wall material breakup/glass presentation need additional art refinement. Full player traversal and target-hardware performance have not been verified. This correction improves composition but is not a finished one-to-one reproduction.
''')
