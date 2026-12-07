import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
A='editor_toolset.toolsets.actor.ActorTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 med='/Game/Blueprints/Items/BP_Medkit.BP_Medkit';base='/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase'
 return {'medkit_construction':c('read_graph_dsl',{'graph':{'refPath':med+':UserConstructionScript'}}),'configure_drop':c('read_graph_dsl',{'graph':{'refPath':base+':ConfigureWorldDrop'}}),'medkit_components':execute_tool(A+'get_components',json.dumps({'actor':{'refPath':'/Game/Blueprints/Items/BP_Medkit.Default__BP_Medkit_C'}}))['returnValue'],'mesh_properties':execute_tool(O+'list_properties',json.dumps({'instance':{'refPath':'/Game/SketchFab/health_potion/StaticMeshes/health_potion.health_potion'}}))['returnValue']}
