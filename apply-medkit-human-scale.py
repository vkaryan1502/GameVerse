import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
M='editor_toolset.toolsets.static_mesh.StaticMeshTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bounds=execute_tool(M+'get_bounds',json.dumps({'mesh':{'refPath':'/Game/SketchFab/health_potion/StaticMeshes/health_potion.health_potion'}}))['returnValue']
 height=bounds['max']['z']-bounds['min']['z'];scale=20.0/height;z=-bounds['min']['z']*scale
 code='''(fn ConfigureWorldDrop (Data)
 (Variables|Default|SetItemData Data)
 (Variables|Default|SetIsCollected false)
 (Components|StaticMesh|SetStaticMesh :self (Variables|Default|GetItemMesh) :NewMesh (Variables|Default|GetNewMesh))
 (bind (id label category count stack icon consumable value description) (Utilities|Struct|BreakSTInventoryItem Data))
 (if (Utilities|Enum|Equal(Enum) category (Utilities|Enum|LiteralenumE_ItemType :Enum "NewEnumerator2"))
  (bind originalLocation (Class|SceneComponent|GetRelativeLocation :self (Variables|Default|GetItemMesh)))
  (Transformation|SetRelativeScale3D :self (Variables|Default|GetItemMesh) :NewScale3D (Math|Vector|MakeVector :X SCALE :Y SCALE :Z SCALE))
  (Transformation|SetRelativeLocation :self (Variables|Default|GetItemMesh) :NewLocation (Math|Vector|MakeVector :X (.x originalLocation) :Y (.y originalLocation) :Z OFFSET))
  (else (Transformation|SetRelativeScale3D :self (Variables|Default|GetItemMesh) :NewScale3D (Math|Vector|MakeVector 0.2 0.2 0.2))))
 (Collision|SetCollisionEnabled :self (Variables|Default|GetItemMesh) :NewType "QueryOnly")
 (Collision|SetCollisionResponseToAllChannels :self (Variables|Default|GetItemMesh))
 (Collision|SetCollisionResponseToChannel :self (Variables|Default|GetItemMesh) :Channel "ECC_Visibility" :NewResponse "ECR_Block"))'''.replace('SCALE',str(scale)).replace('OFFSET',str(z))
 c('write_graph_dsl',{'graph':{'refPath':'/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase:ConfigureWorldDrop'},'code':code})
 c('compile_blueprint',{'blueprint':{'refPath':'/Game/Blueprints/Items/BP_Medkit.BP_Medkit'}})
 return {'compiled':True,'target_height_cm':20.0,'uniform_component_scale':scale,'mesh_bottom_offset_cm':z,'bottle_dimensions_cm':{axis:(bounds['max'][axis]-bounds['min'][axis])*scale for axis in ['x','y','z']},'human_capsule_height_cm':180.0,'height_increase_over_old_pickup':scale/0.2}

