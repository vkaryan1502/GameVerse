import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def call(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 g={'refPath':'/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase:ConfigureWorldDrop'}
 code='''(fn ConfigureWorldDrop (Data)
 (Variables|Default|SetItemData Data)
 (Variables|Default|SetIsCollected false)
 (Components|StaticMesh|SetStaticMesh :self (Variables|Default|GetItemMesh) :NewMesh "/Engine/BasicShapes/Cube.Cube")
 (Transformation|SetRelativeScale3D :self (Variables|Default|GetItemMesh) :NewScale3D (Math|Vector|MakeVector :X 0.2 :Y 0.2 :Z 0.2))
 (Collision|SetCollisionEnabled :self (Variables|Default|GetItemMesh) :NewType "QueryOnly")
 (Collision|SetCollisionResponsetoAllChannels :self (Variables|Default|GetItemMesh) :NewResponse "ECR_Ignore")
 (Collision|SetCollisionResponsetoChannel :self (Variables|Default|GetItemMesh) :Channel "ECC_Visibility" :NewResponse "ECR_Block"))'''
 call('write_graph_dsl',{'graph':g,'code':code})
 return {'ConfigureWorldDrop':'compiled'}
