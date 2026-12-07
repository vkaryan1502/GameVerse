import json
S='editor_toolset.toolsets.scene.SceneTools.'
A='editor_toolset.toolsets.actor.ActorTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
def call(n,a):return execute_tool(n,json.dumps(a))['returnValue']
def run():
 out=[]
 for label,targets in [('Lock_Block',[((1750,1704,360),(.12,.1,.3))]),('Handle',[((1750,1695,360),(.05,.05,.25))]),('Door_Reinforcement',[((1800,1706,290),(1.26,.05,.12)),((1800,1706,440),(1.26,.05,.12))]),('Door_Hinge',[((1865,1706,280),(.08,.1,.28)),((1865,1706,450),(.08,.1,.28))])]:
  actors=call(S+'find_actors',{'name':'R04_Z13_'+label,'tag':'','collision_channels':[]})
  for actor,(pos,scale) in zip(actors,targets):
   c={'refPath':actor['refPath']+'.StaticMeshComponent0'}
   # Set each reflected property separately; this records the relative override.
   rel=((pos[0]-1800)/1.4,(pos[1]-1716)/.16,(pos[2]-365)/2.5)
   sc=(scale[0]/1.4,scale[1]/.16,scale[2]/2.5)
   for name,v in [('RelativeLocation',rel),('RelativeScale3D',sc)]:call(O+'set_properties',{'instance':c,'values':json.dumps({name:'(X='+str(v[0])+',Y='+str(v[1])+',Z='+str(v[2])+')'})})
   call(A+'set_actor_transform',{'actor':actor,'xform':{'location':dict(zip(['x','y','z'],pos)),'rotation':{'pitch':0,'yaw':0,'roll':0},'scale':dict(zip(['x','y','z'],scale))},'worldspace':True})
   out.append({'actor':actor,'transform':call(A+'get_actor_transform',{'actor':actor})})
 return {'fitted':out}

