import unreal as u,pathlib,json,traceback,shutil
import toolset_registry
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
content=pathlib.Path('C:/Users/vk285/Documents/Shadow_Escape/Content')
p='/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol'
gp='/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard'
out={}
def info(n):return B._get_node_info(n)
def pin(n,name,out=False):return next(x for x in (info(n).output_pins if out else info(n).input_pins) if x.name==name)
def ep(n,out=False):return next(x for x in (info(n).output_pins if out else info(n).input_pins) if x.type_id=='Exec')
def wire(a,b):B.connect_pins(a.pin_id,b.pin_id)
def write(g,s):
 with toolset_registry.tool_raising_exceptions():B.write_graph_dsl(g,s)
def insert_after(a,b):
 old=list(ep(a,True).connected_pins)
 for q in old:B.break_pins(ep(a,True).pin_id,q)
 wire(ep(a,True),ep(b))
 for q in old:B.connect_pins(ep(b,True).pin_id,q)
try:
 for path in ['Blueprints/Weapons/BP_Pistol','Blueprints/AI/AI_Character/BP_Guard']:
  bak=r/(path.split('/')[-1]+'_before_impact_audio.uasset')
  if not bak.exists():shutil.copy2(content/(path+'.uasset'),bak)
 bullet=u.load_asset('/Game/Audio/Kenney/u_68csiaifb5-bulletimpact2-442718')
 punch=u.load_asset('/Game/Audio/Kenney/impactPunch_medium_000')
 assert bullet and punch
 attenuation='/Game/Audio/SA_Gameplay.SA_Gameplay'
 bp=u.load_asset(p)
 f=B.add_function_graph(bp,'PlayPistolDamageImpact')
 B.add_object_function_param(f,'Victim',u.Actor.static_class(),True)
 B.add_function_param(f,'AppliedDamage','float',True)
 sound=f'(Audio|PlaySoundatLocation :Sound "{bullet.get_path_name()}" :Location (Transformation|GetActorLocation :self Victim) :VolumeMultiplier 0.75 :AttenuationSettings "{attenuation}")'
 write(f,f'''(fn PlayPistolDamageImpact (Victim AppliedDamage)
  (if (<= AppliedDamage 0.0) (return))
  (bind player (Utilities|Casting|CastToBP_Player Victim)
   (:then {sound})
   (:CastFailed
    (bind guard (Utilities|Casting|CastToBP_Guard Victim)
     (:then {sound})
     (:CastFailed)))))''')
 B.compile_blueprint(bp,True)
 g=u.load_object(None,p+':TryFire')
 matches=[n for n in B.find_nodes(g) if info(n).type_id.endswith('|ApplyDamage') and ep(n).connected_pins]
 for n in matches:
  target=pin(n,'DamagedActor').connected_pins[0]
  call=u.BlueprintGraphEditor.get_graph_editor(g).add_call_function_node(p+'_C:PlayPistolDamageImpact')
  pos=n.get_node_pos();call.set_node_pos(u.IntPoint(pos.x+350,pos.y+230))
  B.connect_pins(target,pin(call,'Victim').pin_id)
  wire(pin(n,'ReturnValue',True),pin(call,'AppliedDamage'))
  insert_after(n,call)
 assert matches
 out['damage_hooks']=len(matches)
 guard=u.load_asset(gp)
 f=B.add_function_graph(guard,'PlayRearTakedownImpact')
 write(f,f'''(fn PlayRearTakedownImpact ()
  (Audio|PlaySoundatLocation :Sound "{punch.get_path_name()}" :Location (Transformation|GetActorLocation) :VolumeMultiplier 0.7 :AttenuationSettings "{attenuation}"))''')
 B.compile_blueprint(guard,True)
 g=u.load_object(None,gp+':BeginRearTakedown')
 mark=next(n for n in B.find_nodes(g) if info(n).type_id.endswith('|SetUseRearTakedownFall') and ep(n).connected_pins)
 call=u.BlueprintGraphEditor.get_graph_editor(g).add_call_function_node(gp+'_C:PlayRearTakedownImpact')
 pos=mark.get_node_pos();call.set_node_pos(u.IntPoint(pos.x+290,pos.y+180))
 insert_after(mark,call)
 for a in [bp,guard]:
  B.compile_blueprint(a,True)
  assert u.EditorAssetLibrary.save_loaded_asset(a,False)
 out.update(saved=True,bullet=bullet.get_name(),punch=punch.get_name())
except:out['error']=traceback.format_exc()
(r/'combat-impact-audio-result.json').write_text(json.dumps(out,indent=2))
