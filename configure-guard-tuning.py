import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def run():
 bp={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'}
 for n in ['AttackHitRequested','UseTimedAttackFallback','ReturningToPatrol']:c('add_variable',{'blueprint':bp,'name':n,'type_name':'bool'})
 vals={'MeleeRange':175.0,'AttackFacingDot':0.5,'AttackDamage':20.0,'AttackWindup':0.3,'AttackRecovery':0.8,'AttackCooldown':1.8,'DetectionReleaseThreshold':55.0,'VisionDotThreshold':0.5,'CrouchVisibilityMultiplier':0.45,'MovingVisibilityMultiplier':1.35,'PeripheralVisibilityMultiplier':0.5,'SearchDuration':18.0,'SearchRadius':650.0,'SearchPointCount':4,'PatrolSpeed':180.0,'InvestigateSpeed':250.0,'ChaseSpeed':430.0,'NoiseMemoryDuration':8.0,'CloseDetectionSpeed':120.0,'MediumDetectionSpeed':60.0,'FarDetectionSpeed':25.0,'FarRange':1600.0,'InstantDetectionRange':125.0,'AIState':'Patrol','DebugAI':False,'UseTimedAttackFallback':False}
 # Compile new properties before assigning class defaults.
 c('compile_blueprint',{'blueprint':bp})
 ok=execute_tool(O+'set_properties',json.dumps({'instance':bp,'values':json.dumps(vals)}))['returnValue']
 for n in vals:
  c('set_variable_category',{'blueprint':bp,'variable_name':n,'category':'Stealth AI|Tuning'})
  c('set_variable_instance_editable',{'blueprint':bp,'variable_name':n,'instance_editable':True})
 return {'defaults_set':ok,'tuning':vals}
