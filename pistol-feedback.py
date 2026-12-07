import unreal as u,pathlib,json,traceback,shutil
from editor_toolset.toolsets.blueprint import BlueprintTools as B
import toolset_registry
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
p='/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol'
o={}
def i(n):return B._get_node_info(n)
def pin(n,name,out=False):return next(x for x in (i(n).output_pins if out else i(n).input_pins) if x.name==name)
def ep(n,out=False):return next(x for x in (i(n).output_pins if out else i(n).input_pins) if x.type_id=='Exec')
def wire(a,b):B.connect_pins(a.pin_id,b.pin_id)
def before(target,added):
 for old in list(ep(target).connected_pins):
  B.break_pins(old,ep(target).pin_id)
  B.connect_pins(old,ep(added).pin_id)
 wire(ep(added,True),ep(target))
try:
 src=pathlib.Path('C:/Users/vk285/Documents/Shadow_Escape/Content/Blueprints/Weapons/BP_Pistol.uasset')
 dest=r/'BP_Pistol_before_audio_vfx.uasset'
 if not dest.exists():shutil.copy2(src,dest)
 bp=u.load_asset(p)
 sounds={}
 for k,tail in [('fire','shot-6349'),('reload','load-and-chamber-98830')]:
  path='/Game/Audio/Kenney/freesound_community-9mm-pistol-'+tail
  a=u.load_asset(path)
  assert a
  sounds[k]=a.get_path_name()
  o[k]={'path':a.get_path_name(),'duration':a.get_editor_property('duration'),'saved':u.EditorAssetLibrary.save_loaded_asset(a,True)}
 particle=u.load_asset('/Game/StarterContent/Particles/P_Explosion')
 assert particle
 def fn(name,body,result=None):
  g=next((g for g in B.list_graphs(bp) if g.get_name()==name),None)
  if not g:
   g=B.add_function_graph(bp,name)
   if result:B.add_function_param(g,result,'bool',False)
  with toolset_registry.tool_raising_exceptions():B.write_graph_dsl(g,f'(fn {name} () {body})')
  o[name]=[i(n).type_id for n in B.find_nodes(g)]
  return g
 att='/Game/Audio/SA_Gameplay.SA_Gameplay'
 fn('PlayPistolShotFeedback',f'''
  (bind flash (Math|Transform|TransformLocation :T (Transformation|GetActorTransform) :Location (Math|Vector|MakeVector -10.9 0.0 -5.3)))
  (Audio|PlaySoundatLocation :Sound "{sounds['fire']}" :Location flash :VolumeMultiplier 0.8 :AttenuationSettings "{att}")
  (Effects|SpawnEmitteratLocation :EmitterTemplate "{particle.get_path_name()}" :Location flash :Scale (Math|Vector|MakeVector 0.075 0.075 0.075) :bAutoDestroy true)''')
 fn('PlayPistolReloadFeedback',f'''
  (Audio|PlaySoundatLocation :Sound "{sounds['reload']}" :Location (Transformation|GetActorLocation) :VolumeMultiplier 0.75 :AttenuationSettings "{att}")''')
 fn('FinishGuardMagazineReload','''
  (Variables|Default|SetCurrentMagazineAmmo (Variables|Default|GetMagazineCapacity))
  (Variables|Default|SetIsReloading false)''')
 B.compile_blueprint(bp,True)
 fn('ConsumeGuardRound','''
  (if (not (Variables|Default|GetInfiniteAmmo)) (return true))
  (if (<= (Variables|Default|GetCurrentMagazineAmmo) 0)
   (Variables|Default|SetIsReloading true)
   (CallFunction|PlayPistolReloadFeedback)
   (Utilities|Time|SetTimerbyFunctionName :Object self :FunctionName "FinishGuardMagazineReload" :Time (Variables|Default|GetReloadDuration) :bLooping false)
   (return false))
  (Variables|Default|SetCurrentMagazineAmmo (- (Variables|Default|GetCurrentMagazineAmmo) 1))
  (return true)''','CanShoot')
 B.compile_blueprint(bp,True)
 def call(g,n,target,dy):
  a=u.BlueprintGraphEditor.get_graph_editor(g).add_call_function_node(p+'_C:'+n)
  pos=target.get_node_pos();a.set_node_pos(u.IntPoint(pos.x-240,pos.y+dy))
  return a
 for graph_name,anchor,helper in [('TryFire','SetIsFiring','PlayPistolShotFeedback'),('Reload','SetTimerbyFunctionName','PlayPistolReloadFeedback')]:
  g=u.load_object(None,p+':'+graph_name)
  matches=[n for n in B.find_nodes(g) if i(n).type_id.endswith('|'+anchor) and ep(n).connected_pins]
  assert matches
  for n in matches:before(n,call(g,helper,n,120))
  o[graph_name+'_feedback_calls']=len(matches)
 g=u.load_object(None,p+':TryFire')
 matches=[n for n in B.find_nodes(g) if i(n).type_id.endswith('|SetNextFireTime') and ep(n).connected_pins]
 for n in matches:
  gate=call(g,'ConsumeGuardRound',n,-160)
  pos=n.get_node_pos()
  branch=B.create_node(g,'Utilities|FlowControl|Branch',u.IntPoint(pos.x-20,pos.y-180))
  ret=B.create_node(g,'|AddReturnNode...',u.IntPoint(pos.x+230,pos.y-230))
  assert ret
  for inp in i(ret).input_pins:
   if inp.type_id=='Boolean':B.set_pin_value(inp.pin_id,'false')
  before(n,gate)
  B.break_pins(ep(gate,True).pin_id,ep(n).pin_id)
  wire(ep(gate,True),ep(branch))
  wire(pin(gate,'CanShoot',True),pin(branch,'Condition'))
  wire(pin(branch,'then',True),ep(n))
  wire(pin(branch,'else',True),ep(ret))
 o['guard_gates']=len(matches)
 B.compile_blueprint(bp,True)
 assert u.EditorAssetLibrary.save_loaded_asset(bp,False)
 o['saved']=True
except:o['error']=traceback.format_exc()
(r/'pistol-feedback-result.json').write_text(json.dumps(o,indent=2))
