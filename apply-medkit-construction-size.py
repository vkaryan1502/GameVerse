import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
M='editor_toolset.toolsets.static_mesh.StaticMeshTools.'
def run():
 bounds=execute_tool(M+'get_bounds',json.dumps({'mesh':{'refPath':'/Game/SketchFab/health_potion/StaticMeshes/health_potion.health_potion'}}))['returnValue'];scale=20/(bounds['max']['z']-bounds['min']['z']);z=-bounds['min']['z']*scale
 code='''(fn ConstructionScript ()
 (CallFunction|ConfigureWorldDrop :Data (Variables|Default|GetItemData))
 (bind originalLocation (Class|SceneComponent|GetRelativeLocation :self (Variables|Default|GetItemMesh)))
 (Transformation|SetRelativeScale3D :self (Variables|Default|GetItemMesh) :NewScale3D (Math|Vector|MakeVector SCALE SCALE SCALE))
 (Transformation|SetRelativeLocation :self (Variables|Default|GetItemMesh) :NewLocation (Math|Vector|MakeVector :X (.x originalLocation) :Y (.y originalLocation) :Z OFFSET)))'''.replace('SCALE',str(scale)).replace('OFFSET',str(z))
 execute_tool(B+'write_graph_dsl',json.dumps({'graph':{'refPath':'/Game/Blueprints/Items/BP_Medkit.BP_Medkit:UserConstructionScript'},'code':code}))
 return {'medkit_construction_size_enforced':True,'height_cm':20}
