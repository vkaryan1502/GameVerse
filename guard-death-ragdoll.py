import unreal as u,pathlib,json,traceback
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
l=u.get_editor_subsystem(u.LevelEditorSubsystem)
p='/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard'
out={}
def info(n):return B._get_node_info(n)
def pin(n,name,output=False):return next(x for x in (info(n).output_pins if output else info(n).input_pins) if x.name==name)
def ep(n,output=False):return next(x for x in (info(n).output_pins if output else info(n).input_pins) if x.type_id=='Exec')
def run(dt):
 if l.is_in_play_in_editor():return
 u.unregister_slate_post_tick_callback(handle)
 try:
  bp=u.load_asset(p)
  g=u.load_object(None,p+':DieGuard')
  play=next(n for n in B.find_nodes(g) if info(n).type_id.endswith('|PlayAnimation'))
  anim=u.load_asset('/Game/Characters/Mannequins/Anims/Death/MM_Death_Front_01')
  fn=B.add_function_graph(bp,'FinishGuardDeathFall')
  profile=next(t for t in B.find_node_types(fn,'SetCollisionProfileName',[]) if t.endswith('|SetCollisionProfileName'))
  simulate=next(t for t in B.find_node_types(fn,'SetSimulatePhysics',[]) if t.endswith('|SetSimulatePhysics'))
  B.write_graph_dsl(fn,f'''(fn FinishGuardDeathFall ()
   (if (not (Variables|Default|GetGuardIsDead)) (return))
   (bind mesh (Variables|Character|GetMesh))
   ({profile} :self mesh :InCollisionProfileName "Ragdoll" :bUpdateOverlaps true)
   ({simulate} :self mesh :bSimulate true))''')
  out['function']=[info(n).type_id for n in B.find_nodes(fn)]
  assert any(t.endswith('|SetSimulatePhysics') for t in out['function'])
  timer=B.create_node(g,'Utilities|Time|SetTimerbyFunctionName',u.IntPoint(play.get_node_pos().x+330,play.get_node_pos().y+180))
  for key,val in {'FunctionName':'FinishGuardDeathFall','Time':str(anim.get_play_length()),'bLooping':'false'}.items():B.set_pin_value(pin(timer,key).pin_id,val)
  old=list(ep(play,True).connected_pins)
  for link in old:B.break_pins(ep(play,True).pin_id,link)
  B.connect_pins(ep(play,True).pin_id,ep(timer).pin_id)
  for link in old:B.connect_pins(ep(timer,True).pin_id,link)
  B.compile_blueprint(bp,True)
  assert u.EditorAssetLibrary.save_loaded_asset(bp,False)
  out['saved']=True
 except:out['error']=traceback.format_exc()
 (r/'guard-death-ragdoll-result.json').write_text(json.dumps(out,indent=2))
handle=u.register_slate_post_tick_callback(run)
if l.is_in_play_in_editor():l.editor_request_end_play()
