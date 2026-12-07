import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
C='/Game/Blueprints/Components/BPC_GameplayAudio.BPC_GameplayAudio'
P='/Game/Blueprints/Characters/BP_Player.BP_Player'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 g=c('add_function_graph',{'blueprint':{'refPath':P},'graph_name':'FootstepContact'})
 code='''(fn FootstepContact ()
 (bind allowed (CallFunction|CanPerformGameplay))
 (if (and allowed (not (AI|Components|NavMovement|IsFalling (Variables|Character|GetCharacterMovement))))
  (bind audio (Utilities|Casting|CastToBPC_GameplayAudio (Actor|GetComponentByClass self "/Game/Blueprints/Components/BPC_GameplayAudio.BPC_GameplayAudio_C")))
  (if (and (> (Math|Vector|VectorLengthXY (Transformation|GetVelocity)) 10.0) (> (- (Utilities|Time|GetGameTimeInSeconds) (Class|BPCGameplayAudio|GetLastFootstepAt audio)) 0.16))
   (Class|BPCGameplayAudio|PlayFootstep audio (Variables|Default|GetIsSprinting) (Variables|Default|GetIsCrouched))
   (CallFunction|ReportFootstepNoise :self self :Loudness (select (Variables|Default|GetIsCrouched) 0.15 (select (Variables|Default|GetIsSprinting) 1.0 0.45))))))'''
 c('write_graph_dsl',{'graph':g,'code':code})
 return {'footstep_graph':c('read_graph_dsl',{'graph':g})}

