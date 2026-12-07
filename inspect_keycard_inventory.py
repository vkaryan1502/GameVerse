import json
O='editor_toolset.toolsets.object.ObjectTools.'
def run():
 out={}
 for n in ['BP_Keycard_Base','BP_Keycard','BP_Keycard_Blue','BP_Keycard_Red','BP_Keycard_Green']:
  p='/Game/Blueprints/Items/'+n+'.'+n
  out[n]=execute_tool(O+'get_properties',json.dumps({'instance':{'refPath':p},'properties':['ItemData','KeycardType']}))['returnValue']
 return out
