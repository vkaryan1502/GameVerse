import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
G='/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 g=c('add_function_graph',{'blueprint':{'refPath':G},'graph_name':'FootstepContact'})
 code='''(fn FootstepContact ()
 (if (and (> (Math|Vector|VectorLengthXY (Transformation|GetVelocity)) 10.0) (not (AI|Components|NavMovement|IsFalling (Variables|Character|GetCharacterMovement))))
 (bind audio (Utilities|Casting|CastToBPC_GameplayAudio (Actor|GetComponentByClass self "/Game/Blueprints/Components/BPC_GameplayAudio.BPC_GameplayAudio_C")))
 (Class|BPCGameplayAudio|PlayFootstep :self audio :Sprinting false :Crouching false)))'''
 c('write_graph_dsl',{'graph':g,'code':code})
 g={'refPath':'/Game/Animations/Notifies/BP_AN_FootstepContact.BP_AN_FootstepContact:Received_Notify'}
 code='''(fn Received_Notify (MeshComp Animation EventReference)
 (bind owner (Components|GetOwner MeshComp))
 (bind player (Utilities|Casting|CastToBP_Player :Object owner)
  (:then (Class|BPPlayer|FootstepContact :self player) (return true))
  (:CastFailed
   (bind guard (Utilities|Casting|CastToBP_Guard :Object owner)
    (:then (Class|BPGuard|FootstepContact :self guard) (return true))
    (:CastFailed (return false))))))'''
 c('write_graph_dsl',{'graph':g,'code':code})
 return {'notify':c('read_graph_dsl',{'graph':g})}
