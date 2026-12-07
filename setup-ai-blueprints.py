import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
E='EditorToolset.EditorAppToolset.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 if execute_tool(E+'IsPIERunning','{}')['returnValue']:return {'blocked':'PIE running'}
 bp={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'}
 existing=c('list_variables',{'blueprint':bp})
 vs={'AIState':'name','HasLastKnownLocation':'bool','DetectionReleaseThreshold':'float','VisionDotThreshold':'float','CrouchVisibilityMultiplier':'float','MovingVisibilityMultiplier':'float','PeripheralVisibilityMultiplier':'float','AttackRange':'float','AttackFacingDot':'float','AttackDamage':'float','AttackWindup':'float','AttackRecovery':'float','AttackCooldown':'float','AttackStartedAt':'float','NextAttackTime':'float','AttackHitConsumed':'bool','SearchDuration':'float','SearchEndsAt':'float','PatrolSpeed':'float','InvestigateSpeed':'float','ChaseSpeed':'float','DebugAI':'bool','LastStimulusTime':'float','NoiseMemoryDuration':'float'}
 for n,t in vs.items():
  if n not in existing:c('add_variable',{'blueprint':bp,'name':n,'type_name':t})
 fns={'EvaluateStealthSight':[('Visible','bool',False)],'UpdateStealthAI':[('DeltaSeconds','float',True)],'PublishStealthState':[],'CanAttackTarget':[('Allowed','bool',False)],'TryStartAttack':[('Started','bool',False)],'TickGuardAttack':[],'CancelGuardAttack':[],'BuildSearchPoints':[],'FinishGuardInvestigation':[]}
 for n,ps in fns.items():
  g=c('add_function_graph',{'blueprint':bp,'graph_name':n})
  for pn,pt,inp in ps:c('add_function_param',{'graph':g,'param_name':pn,'param_type':pt,'input_param':inp})
 c('compile_blueprint',{'blueprint':bp})
 return {'added_variables':list(vs),'functions':list(fns)}
