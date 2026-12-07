import unreal,json,traceback
from editor_toolset.toolsets.object import ObjectTools as OT
r={}
try:
 w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();nav=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.RecastNavMesh)[0]
 r['nav_settings']=json.loads(OT.get_properties(nav,['runtimeGeneration','navMeshResolutionParams','agentRadius','agentHeight','tileSizeUU']))
 r['map_saved']=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()
 r['map']=w.get_path_name()
except Exception:r['error']=traceback.format_exc()
open('C:/Users/vk285/Documents/New folder/doorway-fix-save.json','w').write(json.dumps(r,indent=2))
