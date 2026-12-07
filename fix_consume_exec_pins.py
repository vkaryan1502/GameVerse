import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def call(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bp={'refPath':'/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory'};out={}
 for f in ['UseItem','DropItem']:
  g={'refPath':bp['refPath']+':'+f};ns=call('get_node_infos',{'nodes':call('find_nodes',{'graph':g,'title':'','entry_points_only':False})})
  indexed={n['node']['refPath']:n for n in ns};patched=0
  for n in ns:
   if not n['type_id'].endswith('|RemoveItem'):continue
   if not {'Index','Quantity'}.issubset({p['name'] for p in n['input_pins']}):continue
   execin=next(p for p in n['input_pins'] if p['type_id']=='Exec')
   if execin['connected_pins']:continue
   success=next(p for p in n['output_pins'] if p['name']=='Success')
   for dest in success['connected_pins']:
    ret=indexed[dest['node']['refPath']]
    if 'FunctionResult' not in ret['node']['refPath']:continue
    retin=next(p for p in ret['input_pins'] if p['type_id']=='Exec')
    for source in retin['connected_pins']:
     call('break_pins',{'output_pin':source,'input_pin':retin['pin_id']})
     call('connect_pins',{'output_pin':source,'input_pin':execin['pin_id']})
    then=next(p for p in n['output_pins'] if p['type_id']=='Exec')
    call('connect_pins',{'output_pin':then['pin_id'],'input_pin':retin['pin_id']});patched+=1
  out[f]=patched
 call('compile_blueprint',{'blueprint':bp})
 return out
