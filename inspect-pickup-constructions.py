import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
M='editor_toolset.toolsets.static_mesh.StaticMeshTools.'
def run():
 out={}
 for n in ['BP_Battery','BP_Ammo','BP_Medkit','BP_Keycard_Base']:
  bp='/Game/Blueprints/Items/'+n+'.'+n
  graphs=execute_tool(B+'list_graphs',json.dumps({'blueprint':{'refPath':bp}}))['returnValue'];own=[g for g in graphs if ':UserConstructionScript' in g['refPath']]
  out[n]=[execute_tool(B+'read_graph_dsl',json.dumps({'graph':g}))['returnValue'] for g in own]
 out['battery_mesh_bounds']={}
 for n in ['Object_8','Object_7','Object_5','Object_4','Object_29','Object_28','Object_26','Object_25','Object_23','Object_22','Object_20','Object_19','Object_17','Object_16','Object_14','Object_13','Object_11','Object_10']:
  path='/Game/SketchFab/battery__rechargeable_battery_set/StaticMeshes/'+n+'.'+n
  out['battery_mesh_bounds'][n]=execute_tool(M+'get_bounds',json.dumps({'mesh':{'refPath':path}}))['returnValue']
 return out
