import json
O='editor_toolset.toolsets.object.ObjectTools.'
def run():
 vals={'navMovementProperties':{'fixedPathBrakingDistance':200,'bUpdateNavAgentWithOwnersCollision':True,'bUseAccelerationForPaths':True,'bUseFixedBrakingDistanceForPaths':True,'bStopMovementAbortPaths':True},'bRequestedMoveUseAcceleration':True,'maxAcceleration':1500,'brakingDecelerationWalking':1500,'groundFriction':8,'brakingFrictionFactor':1,'rotationRate':{'pitch':0,'yaw':540,'roll':0}}
 out={}
 for n,p in [('placed','/Game/Maps/LVL_Facility.LVL_Facility:PersistentLevel.BP_Guard_C_7.CharMoveComp'),('live','/Game/Maps/UEDPIE_0_LVL_Facility.LVL_Facility:PersistentLevel.BP_Guard_C_7.CharMoveComp')]:
  out[n]=execute_tool(O+'set_properties',json.dumps({'instance':{'refPath':p},'values':json.dumps(vals)}))['returnValue']
  out[n+'_readback']=execute_tool(O+'get_properties',json.dumps({'instance':{'refPath':p},'properties':['navMovementProperties','maxAcceleration','rotationRate']}))['returnValue']
 return out

