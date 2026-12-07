import json
O='editor_toolset.toolsets.object.ObjectTools.'
def run():
 p='/Game/Blueprints/AI/BehaviourTree/BT_Guard_Stealth.BT_Guard_Stealth:BTComposite_Selector_2'
 return {'root':execute_tool(O+'get_properties',json.dumps({'instance':{'refPath':p},'properties':['children','services','nodeName']}))['returnValue']}
