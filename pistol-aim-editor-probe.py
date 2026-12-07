import unreal as u, pathlib, json, traceback
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
U='/Game/Blueprints/Characters/BP_Player.BP_Player'
out={}
def pin(node,name,output=False):
 i=B._get_node_info(node)
 return next(p for p in (i.output_pins if output else i.input_pins) if p.name==name)
try:
 bp=u.load_asset(U)
 cdo=u.get_default_object(u.load_class(None,U+'_C'))
 fov=cdo.get_editor_property('FollowCamera').get_editor_property('field_of_view')
 g=u.load_object(None,U+':EventGraph')
 out['fov']=fov
 out['types']=B.find_node_types(g,'SetFieldOfView',[])
 out['aim_anim_types']=B.find_node_types(g,'PlaySlotAnimationAsDynamicMontage',[])
 out['actor_hidden']=[n for n in dir(u.Actor) if 'hidden' in n.lower()]
 out['mouse_bindings']=[B._get_node_info(n).type_id for n in B.find_nodes(g) if 'mouse' in B._get_node_info(n).type_id.lower()]
except:out['error']=traceback.format_exc()
(r/'pistol-aim-editor-probe.json').write_text(json.dumps(out,indent=2,default=str))
