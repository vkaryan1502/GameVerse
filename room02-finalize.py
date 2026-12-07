import unreal,json,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder');world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();sub=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
camera=sub.spawn_actor_from_class(unreal.CameraActor,unreal.Vector(1140,-4000,3000),unreal.Rotator(pitch=-58,yaw=-90));camera.set_actor_label('R02_Z13_Reference_Comparison_Camera');camera.set_folder_path('Facility/Room02_SecretResearch');camera.camera_component.set_field_of_view(65)
saved=unreal.EditorLoadingAndSavingUtils.save_packages([world.get_outermost()],False)
unreal.AutomationLibrary.take_high_res_screenshot(1536,1024,str(R/'Room02_Z13_Rebuilt.png'),camera=camera,force_game_view=False)
rebuild=json.loads((R/'room02-rebuild-result.json').read_text());validation=json.loads((R/'room02-validation.json').read_text())
(R/'Room02_Z13_Report.md').write_text('''# Room 02 — Secret Research Chamber

Edited /Game/Maps/Underground_city_lvl as explicitly requested in the supplied brief. LVL_Z13_ContainmentHall was not changed by this room build. Backup: Room02_Reference_Backup_20261101.umap.

The existing 13.2 × 23.4 m room was retained to preserve its original west stair opening and nearby architecture. Existing containment frames, glass and examination platforms were reshaped into horizontal tanks centered at X=1140, Y=-6225 and -4500, floor Z=900. Removed obsolete pressure-vessel silhouettes from visibility and collision. Added a central geometric floor path, west genetic-analysis desks/screens, east synthesis vessels and control terminal, hazard floor markings, dark wall inserts, Z-13 signs and four research clues. Reused project assets and materials; no audio or replacement gameplay system added.

The editor overview was visually compared with the concept board. Both tanks, the central axis, west analysis equipment and east process equipment are present. Existing room connections were retained; a direct Room08 connection was not verified and no doorway was cut to an unverified destination.

Limitations: the retained room is longer than the 12 × 14 m target; tanks contain examination platforms rather than creature assets. Specialized equipment and detailed wear remain simpler than the concept. Roof and overhead landscape were hidden temporarily for comparison only. Full player traversal and target-hardware frame rate are unverified.

Saved successfully. Floor-support samples: '''+str(sum(x['floor_support'] for x in validation['floor_checks']))+'/'+str(len(validation['floor_checks']))+'.\n')
(R/'room02-final-result.json').write_text(json.dumps({'saved':saved,'reused_parts':len(rebuild['reused']),'new_parts':len(rebuild['created']),'floor_checks':validation['floor_checks']},indent=2))
