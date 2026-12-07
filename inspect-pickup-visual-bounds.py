import unreal,json,traceback
from editor_toolset.toolsets.static_mesh import StaticMeshTools as SM
from editor_toolset.toolsets.object import ObjectTools as OT
r={}
for name,path in [('key','/Game/Blueprints/Items/key/StaticMeshes/key.key'),('battery','/Game/SketchFab/battery__rechargeable_battery_set/StaticMeshes/Object_4.Object_4')]:
 m=unreal.load_asset(path);b=m.get_bounds();r[name]={'origin':str(b.origin),'extent':str(b.box_extent),'sphere':b.sphere_radius}
world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
for a in unreal.GameplayStatics.get_all_actors_of_class(world,unreal.load_class(None,'/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase_C')):
 r[a.get_name()]={'data':json.loads(OT.get_properties(a,['ItemData'])),'bounds':str(a.get_actor_bounds(False))}
open('C:/Users/vk285/Documents/New folder/pickup-visual-bounds.json','w').write(json.dumps(r,indent=2))
