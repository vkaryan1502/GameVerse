import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
P='/Game/Blueprints/Components/BPC_GameplayAudio.BPC_GameplayAudio'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bp={'refPath':P}; out={}
 for n in ['HealSound','DamageSound','DeathSound','OpenSound','CloseSound','InventorySound','WalkSound','RunSound','SprintSound','CrouchSound','LandSound','JumpSound']:
  c('add_object_variable',{'blueprint':bp,'name':n,'object_class':{'refPath':'/Script/Engine.SoundBase'}})
  c('set_variable_instance_editable',{'blueprint':bp,'variable_name':n,'instance_editable':True})
 c('add_object_variable',{'blueprint':bp,'name':'SpatialAttenuation','object_class':{'refPath':'/Script/Engine.SoundAttenuation'}})
 c('add_variable',{'blueprint':bp,'name':'LastFootstepAt','type_name':'float'})
 c('compile_blueprint',{'blueprint':bp})
 for action in ['Heal','Damage','Death','Open','Close','Inventory','Land','Jump']:
  g=c('add_function_graph',{'blueprint':bp,'graph_name':'Play'+action})
  code='(fn Play'+action+' () (Audio|PlaySoundatLocation :Sound (Variables|Default|Get'+action+'Sound) :Location (Transformation|GetActorLocation (Components|GetOwner)) :VolumeMultiplier 0.7 :AttenuationSettings (Variables|Default|GetSpatialAttenuation)))'
  out[action]=c('write_graph_dsl',{'graph':g,'code':code})
 return out
