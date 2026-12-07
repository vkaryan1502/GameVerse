import json
O='editor_toolset.toolsets.object.ObjectTools.'
def run():
 result={}
 for p in ['/Game/Input/IMC_Default.IMC_Default','/Game/Input/IMC_MouseLook.IMC_MouseLook']:
  d=json.loads(execute_tool(O+'get_properties',json.dumps({'instance':{'refPath':p},'properties':['defaultKeyMappings']}))['returnValue'])
  result[p]=[{'action':x['action'],'key':x['key']} for x in d['defaultKeyMappings']['mappings']]
 return result
