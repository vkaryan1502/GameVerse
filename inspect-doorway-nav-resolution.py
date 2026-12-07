import unreal,json
from editor_toolset.toolsets.object import ObjectTools as OT
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();nav=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.RecastNavMesh)[0]
s=json.loads(OT.list_properties(nav));r={k:v for k,v in s.items() if any(n in k.lower() for n in ['resolution','cell','runtime','agent','tile'])}
open('C:/Users/vk285/Documents/New folder/doorway-nav-resolution-schema.json','w').write(json.dumps(r,indent=2))
