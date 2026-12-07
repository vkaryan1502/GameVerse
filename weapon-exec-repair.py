import unreal,json,pathlib,traceback
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
R=pathlib.Path('C:/Users/vk285/Documents/New folder');out=[]
def info(n):return BT._get_node_info(n)
def execin(n):return next((p for p in info(n).input_pins if p.type_id=='Exec'),None)
def consumers(n,seen=None):
 seen=set() if seen is None else seen;r=[]
 for p in info(n).output_pins:
  if p.type_id=='Exec':continue
  for q in p.connected_pins:
   k=q.node.get_path_name()
   if k in seen:continue
   seen.add(k);e=execin(q.node)
   if e:r.append(q.node)
   else:r+=consumers(q.node,seen)
 return r
for row in json.loads((R/'weapon-orphan-calls.json').read_text()):
 n=unreal.load_object(None,row['node']);ep=execin(n);cs=consumers(n)
 if len(cs)!=1:out.append({'type':row['type'],'consumers':[info(a).type_id for a in cs],'skipped':True});continue
 dst=execin(cs[0]);old=list(dst.connected_pins)
 for p in old:BT.break_pins(p,dst.pin_id);BT.connect_pins(p,ep.pin_id)
 eo=next(p for p in info(n).output_pins if p.type_id=='Exec');BT.connect_pins(eo.pin_id,dst.pin_id);out.append({'type':row['type'],'target':info(cs[0]).type_id,'old':len(old)})
for p in ['/Game/Blueprints/Weapons/BP_Pistol','/Game/Blueprints/Weapons/BP_GuardPistol']:BT.compile_blueprint(unreal.load_asset(p))
(R/'weapon-exec-repair-result.json').write_text(json.dumps(out,indent=2))
