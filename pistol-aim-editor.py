import unreal as u, pathlib, json, traceback
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
U='/Game/Blueprints/Characters/BP_Player.BP_Player'
P='/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol'
I='/Game/Input/IMC_Default'
out={}
def pin(node,name,output=False):
 i=B._get_node_info(node)
 return next(p for p in (i.output_pins if output else i.input_pins) if p.name==name)
try:
 bp=u.load_asset(U)
 graphs={g.get_name():g for g in B.list_graphs(bp)}
 for n in ['StartPistolAim','StopPistolAim']:
  if n not in graphs:graphs[n]=B.add_function_graph(bp,n)
 if 'IsPistolAiming' not in [str(v) for v in B.list_variables(bp)]:B.add_variable(bp,'IsPistolAiming','bool')
 B.compile_blueprint(bp,True)
 g=graphs['StartPistolAim']
 types=B.find_node_types(g,'SetFieldOfView',[])
 out['types']=types
 setter=next(t for t in types if t.endswith('|SetFieldOfView'))
 getters=list(B.find_node_types(g,'GetFollowCamera',[]))
 out['getters']=getters
 getter=next((t for t in getters if t.endswith('|GetFollowCamera')), 'Class|BPPlayer|GetFollowCamera')
 for n,fov in [('StartPistolAim',65.0),('StopPistolAim',90.0)]:
  body='(Variables|Default|SetIsPistolAiming false)'
  if n=='StartPistolAim':
   body='''(if (or (not (CallFunction|CanPerformGameplay)) (Variables|Default|GetIsInventoryOpen)) (return))
   (bind pistol (Variables|Default|GetEquippedPistol))
   (Utilities|IsValid pistol (:"Is Not Valid" (return)) (:"Is Valid"
   (if (not (Class|BPPistol|GetIsEquipped :self pistol)) (return))
   (Variables|Default|SetIsPistolAiming true)'''
  else:body='(if (not (Variables|Default|GetIsPistolAiming)) (return)) '+body
  end='))' if n=='StartPistolAim' else ''
  B.write_graph_dsl(graphs[n],f'(fn {n} () {body} ({setter} :self ({getter}) :InFieldOfView {fov}){end})')
  nodes=[B._get_node_info(x).type_id for x in B.find_nodes(graphs[n])]
  out[n]=nodes
  assert any(t.endswith('|SetFieldOfView') for t in nodes)
 B.compile_blueprint(bp,True)
 imc=u.load_asset(I)
 data=imc.get_editor_property('default_key_mappings')
 mappings=list(data.get_editor_property('mappings'))
 name='IA_AimPistol'
 action_path='/Game/Input/Actions/'+name
 action=u.load_asset(action_path) if u.EditorAssetLibrary.does_asset_exist(action_path) else None
 if not action:
  factory=u.DataAssetFactory()
  factory.set_editor_property('data_asset_class',u.InputAction)
  action=u.AssetToolsHelpers.get_asset_tools().create_asset(name,'/Game/Input/Actions',u.InputAction,factory)
 action.set_editor_property('value_type',u.InputActionValueType.BOOLEAN)
 assert not any(str(m.key.get_editor_property('key_name'))=='RightMouseButton' and m.action!=action for m in mappings)
 if not any(m.action==action and str(m.key.get_editor_property('key_name'))=='RightMouseButton' for m in mappings):
  key=u.Key()
  key.set_editor_property('key_name','RightMouseButton')
  mapping=u.EnhancedActionKeyMapping()
  mapping.set_editor_property('action',action)
  mapping.set_editor_property('key',key)
  data.set_editor_property('mappings',mappings+[mapping])
  imc.set_editor_property('default_key_mappings',data)
 eg=graphs['EventGraph']
 event_type='Input|EnhancedActionEvents|'+name
 event=next((x for x in B.find_nodes(eg) if B._get_node_info(x).type_id==event_type),None)
 if not event:event=B.create_node(eg,event_type,u.IntPoint(0,5300))
 for output,fn,y in [('Started','StartPistolAim',5300),('Completed','StopPistolAim',5400),('Canceled','StopPistolAim',5500)]:
  pp=pin(event,output,True)
  if not pp.connected_pins:
   call=u.BlueprintGraphEditor.get_graph_editor(eg).add_call_function_node(U+'_C:'+fn)
   call.set_node_pos(u.IntPoint(400,y))
   B.connect_pins(pp.pin_id,pin(call,'execute').pin_id)
   assert pin(call,'execute').connected_pins
 B.write_graph_dsl(graphs['ToggleOwnedPistol'],'''(fn ToggleOwnedPistol ()
  (bind pistol (Variables|Default|GetEquippedPistol))
  (Utilities|IsValid pistol (:"Is Valid" (Class|BPPistol|TogglePlayerPistol :self pistol)
   (if (not (Class|BPPistol|GetIsEquipped :self pistol)) (CallFunction|StopPistolAim))) (:"Is Not Valid")))''')
 B.compile_blueprint(bp,True)
 for a in [action,imc,bp]:assert u.EditorAssetLibrary.save_loaded_asset(a,False),a.get_path_name()
 out['saved']=True
except:out['error']=traceback.format_exc()
(r/'pistol-aim-result.json').write_text(json.dumps(out,indent=2,default=str))


