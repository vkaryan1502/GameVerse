import json
O='editor_toolset.toolsets.object.ObjectTools.';A='editor_toolset.toolsets.actor.ActorTools.'
def call(t,n,a):return execute_tool(t+n,json.dumps(a)).get('returnValue')
def setp(path,v):
 for key,value in v.items():
  if key in ['RelativeLocation','RelativeScale3D','RelativeRotation']:
   value='('+','.join(k.capitalize()+'='+str(x) for k,x in value.items())+')'
  call(O,'set_properties',{'instance':{'refPath':path},'values':json.dumps({key:value})})
def run():
 actors=call('editor_toolset.toolsets.scene.SceneTools.','find_actors',{'name':'Electrical_Panel','tag':'','collision_channels':[]});out=[]
 for actor in actors:
  path=actor['refPath'];label=call(A,'get_label',{'actor':actor})
  if label not in ['R01_Electrical_Panel_0_Interactive','R01_Electrical_Panel_1_Interactive','R04_Electrical_Panel_Interactive']:continue
  height=160 if label.startswith('R01') else 140;scale=height/50.31427764892578
  transform=call(A,'get_actor_transform',{'actor':actor});yaw=0 if label.startswith('R01') else 90
  # Preserve the former attachment plane while correcting the source model's open-door orientation.
  if label.startswith('R01'):transform['location']['y']=-7078+20.9228515625*scale
  else:transform['location']['x']=2460-20.9228515625*scale
  transform['rotation']={'pitch':0,'yaw':yaw,'roll':0};call(A,'set_actor_transform',{'actor':actor,'xform':transform})
  setp(path,{'StorageMotion':0,'StorageAngle':90,'StorageAlpha':0,'StorageGoal':0})
  s={'x':scale,'y':scale,'z':scale};pivot={'x':-18.874603509902954*scale,'y':-12.167989730834961*scale,'z':0.6109848618507385*scale}
  setp(path+'.DoorFrame',{'StaticMesh':{'refPath':'/Game/Art/PolyHaven/power_box_01/SM_power_box_01_body.SM_power_box_01_body'},'RelativeLocation':{'x':0,'y':0,'z':0},'RelativeRotation':{'pitch':0,'yaw':0,'roll':0},'RelativeScale3D':s})
  setp(path+'.DoorPivot',{'RelativeLocation':pivot,'RelativeRotation':{'pitch':0,'yaw':0,'roll':0}})
  # Rotating the original open leaf -90 degrees closes it against the fixed enclosure.
  setp(path+'.DoorMesh',{'StaticMesh':{'refPath':'/Game/Art/PolyHaven/power_box_01/SM_power_box_01_moving.SM_power_box_01_moving'},'RelativeLocation':{'x':-pivot['y'],'y':pivot['x'],'z':-pivot['z']},'RelativeRotation':{'pitch':0,'yaw':-90,'roll':0},'RelativeScale3D':s})
  out.append(label)
 return {'corrected':out}



