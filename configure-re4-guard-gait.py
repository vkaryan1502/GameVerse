import json
O='editor_toolset.toolsets.object.ObjectTools.'
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def o(n,a):return execute_tool(O+n,json.dumps(a))['returnValue']
def run():
 dst={'refPath':'/Game/Animations/BS_Guard_AlertLocomotion.BS_Guard_AlertLocomotion'}
 d=json.loads(o('get_properties',{'instance':dst,'properties':['blendParameters','sampleData','interpolationParam']}))
 counts={'walk':0,'run':0,'idle':0}
 for sample in d['sampleData']:
  y=sample['sampleValue']['y']
  if y==300:sample['sampleValue']['y']=220;sample['rateScale']=220.0/300.0;counts['walk']+=1
  elif y==600:sample['sampleValue']['y']=520;sample['rateScale']=520.0/600.0;counts['run']+=1
  else:counts['idle']+=1
 d['blendParameters'][1]['max']=520;d['blendParameters'][1]['bSnapToGrid']=False
 for item in d['interpolationParam'][:2]:item['interpolationTime']=0.12;item['interpolationType']='BSIT_ExponentialDecay'
 d['targetWeightInterpolationSpeedPerSec']=8.0;d['bTargetWeightInterpolationEaseInOut']=True
 tuned=o('set_properties',{'instance':dst,'values':json.dumps(d)})
 p={'refPath':'/Game/Animations/ABP_Guard.ABP_Guard:AnimGraph.AnimGraphNode_StateMachine_0.Locomotion.AnimStateNode_2.Walk / Run.AnimGraphNode_BlendSpacePlayer_0'}
 n=json.loads(o('get_properties',{'instance':p,'properties':['node']}));n['node']['blendSpace']=dst
 linked=o('set_properties',{'instance':p,'values':json.dumps(n)})
 execute_tool(B+'compile_blueprint',json.dumps({'blueprint':{'refPath':'/Game/Animations/ABP_Guard.ABP_Guard'}}))
 return {'guard_only_blendspace_tuned':tuned,'guard_animation_linked':linked,'sample_counts':counts,'compiled':True}
