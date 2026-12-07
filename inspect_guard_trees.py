import json
O='editor_toolset.toolsets.object.ObjectTools.'
def run():
 out={}
 for name,p in [('tree','/Game/Blueprints/AI/BehaviourTree/BT_Guard'),('stealth_tree','/Game/Blueprints/AI/BehaviourTree/BT_Guard_Stealth'),('blackboard','/Game/Blueprints/AI/Blackboard/BB_Guard'),('stealth_blackboard','/Game/Blueprints/AI/Blackboard/BB_Guard_Stealth')]:
  ref={'refPath':p+'.'+p.rsplit('/',1)[1]}
  props=['rootNode','blackboardAsset','rootDecorators'] if 'tree' in name else ['parent','keys']
  out[name]=execute_tool(O+'get_properties',json.dumps({'instance':ref,'properties':props}))['returnValue']
 return out
