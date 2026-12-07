import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def run():
 bp={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'}
 for n in json.loads("[\"MeleeRange\",\"AttackFacingDot\",\"AttackDamage\",\"AttackWindup\",\"AttackRecovery\",\"AttackCooldown\",\"DetectionReleaseThreshold\",\"VisionDotThreshold\",\"CrouchVisibilityMultiplier\",\"MovingVisibilityMultiplier\",\"PeripheralVisibilityMultiplier\",\"SearchDuration\",\"SearchRadius\",\"SearchPointCount\",\"PatrolSpeed\",\"InvestigateSpeed\",\"ChaseSpeed\",\"NoiseMemoryDuration\",\"CloseDetectionSpeed\",\"MediumDetectionSpeed\",\"FarDetectionSpeed\",\"FarRange\",\"InstantDetectionRange\",\"AIState\",\"DebugAI\",\"UseTimedAttackFallback\"]"):execute_tool(B+'set_variable_category',json.dumps({'blueprint':bp,'variable_name':n,'category':''}))
 return {'ready':True}
