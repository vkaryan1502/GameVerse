import unreal,json,pathlib
from editor_toolset.toolsets.blueprint import BlueprintTools as BT
r=[]
paths=json.loads(pathlib.Path('C:/Users/vk285/Documents/New folder/weapon-graph-job.json').read_text()).keys()
for path in paths:
 g=unreal.load_object(None,path)
 if not g:continue
 for n in BT.find_nodes(g):
  i=BT._get_node_info(n);ep=[p for p in i.input_pins if p.type_id=='Exec'];vals=[p for p in i.output_pins if p.type_id!='Exec' and p.connected_pins]
  if ep and not ep[0].connected_pins and vals:r.append({'graph':path,'node':n.get_path_name(),'type':i.type_id,'outputs':[p.name for p in vals]})
pathlib.Path('C:/Users/vk285/Documents/New folder/weapon-orphan-calls.json').write_text(json.dumps(r,indent=2))
