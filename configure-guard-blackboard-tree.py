import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
A='editor_toolset.toolsets.actor.ActorTools.'
def o(n,a):return execute_tool(O+n,json.dumps(a))['returnValue']
def run():
 board={'refPath':'/Game/Blueprints/AI/Blackboard/BB_Guard.BB_Guard'}
 d=json.loads(o('get_properties',{'instance':board,'properties':['keys']}))
 for k in d['keys']:
  if k['entryName']=='CurrentPatrolPoint':k['bInstanceSynced']=False
 # The serialized schema uses instanceSynced; preserve actual spelling returned by get_properties.
 for k in d['keys']:
  if k.get('entryName',k.get('EntryName'))=='CurrentPatrolPoint':
   for key in list(k):
    if 'synced' in key.lower():k[key]=False
   if 'bInstanceSynced' in k and 'instanceSynced' in k:del k['bInstanceSynced']
 result={'blackboard':o('set_properties',{'instance':board,'values':json.dumps(d)})}
 base='/Game/Blueprints/AI/BehaviourTree/BT_Guard_Stealth.BT_Guard_Stealth:'
 for n in ['BTDecorator_Blackboard_2','BTD_PlayerDetected_C_3','BTD_PlayerDetected_C_2','BTD_CanHearNoise_C_4','BTDecorator_Blackboard_1']:
  result[n]=o('set_properties',{'instance':{'refPath':base+n},'values':json.dumps({'flowAbortMode':'Both'})})
 result['search_wait']=o('set_properties',{'instance':{'refPath':base+'BTTask_Wait_5'},'values':json.dumps({'waitTime':{'defaultValue':0.5,'key':'None'}})})
 result['controller_components']=execute_tool(A+'get_components',json.dumps({'actor':{'refPath':'/Game/Blueprints/AI/Controller/BP_GuardAIController.Default__BP_GuardAIController_C'}}))['returnValue']
 return result
