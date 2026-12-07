# Panam skeletal conversion for CombatPVP

## Delivered workflow

Source is preserved in Downloads and copied to Input/panam.glb. Blender 5.2.3 LTS and Unreal Engine 5.8.4 were detected. Input has nine mesh chunks, 555,119 vertices, one material, three embedded textures, four UV channels per mesh, no skins, and no animation. Render inspection confirms a humanoid T-pose, with separated arms and legs. Original front is +X and lateral axis is Y. The mesh is a dense triangulated surface split into export chunks, not cleanly separated clothing objects. Individual fingers are not reliably separated enough for this basic automated rig.

The working copy rotates into Blender's -Y forward convention, moves the soles to ground, and scales to 1.70 m total height. Vertex count, faces, UVs and material slots are preserved. No original vertices are deleted. A separate disposable proxy is joined, welded and voxel remeshed at 9 mm, weighted with Blender's built-in bone heat solver, then used for nearest-surface interpolated weight transfer. Original meshes receive up to four normalized influences. The proxy is excluded from export. Rigify is installed, but its full control rig is unnecessary for this basic UE-named deformation skeleton; it was not used or represented as an auto-fitting system. Bone locations were fitted from the inspected front and side previews and are explicitly recorded in the script.

There are 23 Blender bones, including root, pelvis, three spine bones, neck, head and bilateral clavicle/upper arm/forearm/hand/thigh/calf/foot/ball chains. Unreal imports an additional armature wrapper above root (24 bones total). This is a new skeleton, not the Unreal mannequin skeleton. Retargeting must map its body chains; use the root/pelvis chain deliberately rather than assuming mannequin compatibility.

## Files and execution

Run from PowerShell in `C:\Users\vk285\Documents\New folder\PanamPipeline`:

```powershell
& 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe' -b --python-exit-code 1 --python '.\Blender\prepare_character.py'
& 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe' -b --python-exit-code 1 --python '.\Blender\rig_character.py'
& 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe' -b --python-exit-code 1 --python '.\Blender\verify_fbx.py'
```

Preparation imports the copied GLB, writes inspection.json, prepared.blend and two orthographic previews. Rigging calls validate_character.py and export_character.py after binding. Validation checks binding, root hierarchy, finite and normalized weights, matching transforms and UV/material presence, and renders five body pose tests. Export produces Output/Panam_Rigged.fbx with all nine meshes and deform hierarchy, no leaf bones, no animation, and embedded/copied textures. The separate verify_fbx.py reimports that FBX and verifies all nine meshes, 23 bones, four UV channels and zero unweighted vertices.

For standalone validation/export, open Output/rigged.blend in Blender before running their scripts. For corrections edit the explicit joint coordinates in rig_character.py and rerun it. Working outputs are replaceable; the source GLB is never overwritten.

## Unreal import

The automated import script is import_unreal.py. It creates a new folder `/Game/Characters/Panam_Rigged_20261026` and refuses to run if that folder already exists. Do not rerun it against completed assets; choose a fresh DEST for another version.

```powershell
& 'C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor-Cmd.exe' 'C:\Users\vk285\Documents\Unreal Projects\CombatPVP\CombatPVP.uproject' -EnablePlugins=PythonScriptPlugin -run=pythonscript '-script=C:\Users\vk285\Documents\New folder\PanamPipeline\import_unreal.py' -unattended -nosplash -nullrhi -NoSound '-ExecCmds=Interchange.FeatureFlags.Import.FBX 0'
```

This invokes UE's Python commandlet and temporarily enables Python without editing the .uproject. The legacy FBX importer is selected for deterministic FbxImportUI settings.

For manual import select Output/Panam_Rigged.fbx into a new Content Browser folder. Use Skeletal Mesh enabled, Skeleton None (new skeleton), Import Mesh enabled, Import Animations disabled, Physics Asset creation enabled, import scale 1, translation/rotation 0, Convert Scene and Convert Scene Unit enabled, Force Front X Axis disabled, Import Meshes in Bone Hierarchy enabled, Import Normals, no LOD import, no reference-pose update, Use T0 As Ref Pose disabled. Materials/textures are handled separately by this workflow; disable their FBX import. The FBX is already in meters with scene units; do not add a 100x multiplier.

The supplied script imports the three PNGs and creates M_Panam: base color uses UV0, packed roughness G/metallic B uses UV1, normal uses UV2. Base color is sRGB, packed data and normals are linear; normal green is flipped for Unreal's convention. It assigns the material to every skeletal material slot. Keep all four imported UV channels. Texture handling comes from the original glTF material definition, rather than relying on FBX to translate Blender shader nodes.

## Validation and manual follow-up

- Input inspection and original preservation: completed.
- Mesh preparation, skeleton creation and heat weighting: completed.
- Every vertex weighted, normalized, maximum four influences: completed.
- Arm, elbow, hip, knee and head pose tests: completed; previews inspected, no severe tearing observed at these modest test angles.
- FBX export and round-trip skin/UV checks: completed.
- Unreal import and fresh-process reload validation: completed. Seven assets saved under `/Game/Characters/Panam_Rigged_20261026`; 24 imported bones, one assigned material slot, height 170.00005 cm. See Output/unreal_import_report.json. Early import attempts encountered Python API differences; final assets and references passed reload checks. Incomplete first-attempt assets were removed. The final verification log includes a cleanup error after asset validation passed; its remaining temporary file and folder were subsequently removed separately.
- Extreme-pose polish, independent fingers, facial rig, IK retargeter, animation blueprint, player replacement and gameplay integration: manual/not performed.

The previews test a basic deformation rig, not production animation quality. Inspect shoulders, elbows, crotch, straps and hair with your actual animations. Body collision generated by Unreal needs gameplay-specific review. The dense source has no optimized LODs; generate and profile LODs before deploying many players. Clothing and hair remain part of the original chunks rather than becoming cloth simulations.

If automatic weighting fails, the script stops on unweighted proxy vertices. Check joint placement, closed surfaces and proxy voxel size; repair only a proxy copy and rerun. Never substitute rigid bone parenting and call it smooth skinning. If joints pinch, adjust placement or paint weights in rigged.blend and rerun validation/export. If UE imports a static mesh, verify the FBX contains an armature modifier and weights using verify_fbx.py, then use the explicit skeletal import script. If scale/orientation is wrong, reset added import rotation/scale and use the settings above. If textures look wrong, verify UV indices, packed G/B channels and normal green flip. Do not assign the mannequin skeleton directly; create a new skeleton and use IK retargeting.

## Attribution and references

Source metadata: “Panam Palmer (Cyberpunk 2077) T-Pose 3D Model”, Yosef Kimura, https://sketchfab.com/3d-models/panam-palmer-cyberpunk-2077-t-pose-3d-model-935dd04c9d3840a7861d09f8e6395621 . The embedded metadata lists CC-BY-4.0, https://creativecommons.org/licenses/by/4.0/ . Modifications: skeleton, automatic skin weights, transforms and Unreal material reconstruction. Metadata attribution is retained here; underlying franchise rights were not independently assessed.

Official API references: https://dev.epicgames.com/documentation/en-us/unreal-engine/python-api/class/FbxImportUI and https://dev.epicgames.com/documentation/en-us/unreal-engine/python-api/class/FbxSkeletalMeshImportData . Installed 5.8 headers and actual commandlet execution determine compatibility for this project.
