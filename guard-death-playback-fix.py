import unreal as u,pathlib,json,traceback,shutil
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
p='/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard'
out={}
def info(n):return B._get_node_info(n)
def pin(n,name,output=False):return next(x for x in (info(n).output_pins if output else info(n).input_pins) if x.name==name)
def ep(n,output=False):return next(x for x in (info(n).output_pins if output else info(n).input_pins) if x.type_id=='Exec')
try:
 bp=u.load_asset(p)
 g=u.load_object(None,p+':DieGuard')
 out['nodes']=[info(n).type_id for n in B.find_nodes(g)]
 plays=[n for n in B.find_nodes(g) if info(n).type_id.endswith('|PlayAnimation')]
 assert len(plays)==1
 play=plays[0]
 incoming=list(ep(play).connected_pins)
 target=pin(play,'self').connected_pins[0]
 out['upstream']=[info(x.node).type_id for x in incoming]
 src=pathlib.Path('C:/Users/vk285/Documents/Shadow_Escape/Content/Blueprints/AI/AI_Character/BP_Guard.uasset')
 bak=r/'BP_Guard_before_death_playback_fix.uasset'
 if not bak.exists():shutil.copy2(src,bak)
 previous=None
 for i,(typ,param,value) in enumerate([
  ('Class|SkinnedMeshComponent|SetVisibilityBasedAnimTickOption','VisibilityBasedAnimTickOption','AlwaysTickPoseAndRefreshBones'),
  ('Class|SkeletalMeshComponent|SetPauseAnims','bPauseAnims','false')]):
  pos=play.get_node_pos()
  n=B.create_node(g,typ,u.IntPoint(pos.x-620+i*290,pos.y+200))
  assert n,typ
  B.set_pin_value(pin(n,param).pin_id,value)
  B.connect_pins(target,pin(n,'self').pin_id)
  if previous:B.connect_pins(ep(previous,True).pin_id,ep(n).pin_id)
  else:
   for link in incoming:
    B.break_pins(link,ep(play).pin_id)
    B.connect_pins(link,ep(n).pin_id)
  previous=n
 B.connect_pins(ep(previous,True).pin_id,ep(play).pin_id)
 assert len(ep(play).connected_pins)==1
 B.compile_blueprint(bp,True)
 assert u.EditorAssetLibrary.save_loaded_asset(bp,False)
 out['saved']=True
except:out['error']=traceback.format_exc()
(r/'guard-death-playback-fix.json').write_text(json.dumps(out,indent=2))
