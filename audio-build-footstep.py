import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
C='/Game/Blueprints/Components/BPC_GameplayAudio.BPC_GameplayAudio'
P='/Game/Blueprints/Characters/BP_Player.BP_Player'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 g=c('add_function_graph',{'blueprint':{'refPath':C},'graph_name':'PlayFootstep'})
 for n,t in [('Sprinting','bool'),('Crouching','bool')]:c('add_function_param',{'graph':g,'param_name':n,'param_type':t,'input_param':True})
 code='''(fn PlayFootstep (Sprinting Crouching)
 (bind owner (Components|GetOwner))
 (bind now (Utilities|Time|GetGameTimeInSeconds))
 (bind speed (Math|Vector|VectorLengthXY (Transformation|GetVelocity owner)))
 (if (and (> speed 10.0) (> (- now (Variables|Default|GetLastFootstepAt)) 0.16))
  (Variables|Default|SetLastFootstepAt now)
  (Audio|PlaySoundatLocation :Sound (select Crouching (Variables|Default|GetCrouchSound) (select Sprinting (Variables|Default|GetSprintSound) (select (> speed 250.0) (Variables|Default|GetRunSound) (Variables|Default|GetWalkSound)))) :Location (Transformation|GetActorLocation owner) :VolumeMultiplier (select Crouching 0.18 (select Sprinting 0.8 0.45)) :PitchMultiplier (Math|Random|RandomFloatinRange 0.94 1.06) :AttenuationSettings (Variables|Default|GetSpatialAttenuation))))'''
 c('write_graph_dsl',{'graph':g,'code':code})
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
