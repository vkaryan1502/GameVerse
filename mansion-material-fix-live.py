import json
def run():
 names=['Limestone','InteriorPlaster','Travertine','Walnut','GraphiteMetal','BrushedBronze','CharcoalStone','OutdoorPaving','Garden','Concrete','PoolBasin','Glass','PoolWater']
 M='editor_toolset.toolsets.material.MaterialTools.'
 O='editor_toolset.toolsets.object.ObjectTools.'
 result=[];paths=[]
 for name in names:
  p='/Game/MansionEstate/Materials/Masters/M_Master_'+name;asset={'refPath':p+'.M_Master_'+name};paths.append(p)
  nodes=execute_tool(M+'get_expressions',json.dumps({'material_or_function':asset}))['returnValue']
  for n in nodes:
   if 'MaterialExpressionComponentMask' not in n['refPath']:continue
   props=json.loads(execute_tool(O+'get_properties',json.dumps({'instance':n,'properties':['A']}))['returnValue'])
   if props.get('A'):
    execute_tool(O+'set_properties',json.dumps({'instance':n,'values':json.dumps({'R':False,'G':False,'B':False,'A':True})}))
  execute_tool(M+'recompile',json.dumps({'material_or_function':asset}))
  result.append({'master':name,'compiled':True})
 saved=execute_tool('editor_toolset.toolsets.asset.AssetTools.save_assets',json.dumps({'asset_paths':paths}))['returnValue']
 return {'saved':saved,'masters':result}
