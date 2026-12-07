import json
O='editor_toolset.toolsets.object.ObjectTools.'
def run():
 paths={'mesh':'/Game/Blueprints/AI/BP_Guard.Default__BP_Guard_C:CharacterMesh0','move':'/Game/Blueprints/AI/BP_Guard.Default__BP_Guard_C:CharMoveComp','controller':'/Game/Blueprints/AI/Controller/BP_GuardAIController.Default__BP_GuardAIController_C','montage':'/Game/Characters/Mannequins/Anims/Unarmed/Attack/MM_Attack_01_Montage.MM_Attack_01_Montage'}
 out={}
 for n,p in paths.items():
  props=['animClass','skeletalMeshAsset'] if n=='mesh' else ['maxWalkSpeed','maxStepHeight'] if n=='move' else ['skeleton','sequenceLength'] if n=='montage' else ['bSetControlRotationFromPawnOrientation']
  out[n]=execute_tool(O+'get_properties',json.dumps({'instance':{'refPath':p},'properties':props}))['returnValue']
 return out

