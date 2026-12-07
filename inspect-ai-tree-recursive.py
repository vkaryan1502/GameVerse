import json
O='editor_toolset.toolsets.object.ObjectTools.'
def c(n,a):return execute_tool(O+n,json.dumps(a))['returnValue']
def run():
 root='/Game/Blueprints/AI/BehaviourTree/BT_Guard_Stealth.BT_Guard_Stealth:BTComposite_Selector_2'; q=[root]; out={}
 while q and len(out)<80:
  p=q.pop(0)
  if p in out:continue
  props=json.loads(c('list_properties',{'instance':{'refPath':p}}))
  d=c('get_properties',{'instance':{'refPath':p},'properties':list(props.keys())});out[p]=json.loads(d)
  def refs(v):
   if isinstance(v,dict):
    if 'refPath' in v and v['refPath'].startswith(root.split(':')[0]+':'):q.append(v['refPath'])
    for a in v.values():refs(a)
   elif isinstance(v,list):
    for a in v:refs(a)
  refs(out[p])
 return out
