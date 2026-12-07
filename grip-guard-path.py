import unreal as u,pathlib,traceback,json
from editor_toolset.toolsets.blueprint import BlueprintTools as B
from editor_toolset.toolsets.object import ObjectTools as O
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
L=u.get_editor_subsystem(u.LevelEditorSubsystem)
out={}
def info(n):return B._get_node_info(n)
def pin(n,name,output=False):
 return next(p for p in (info(n).output_pins if output else info(n).input_pins) if p.name==name)
def apply(dt):
 if L.is_in_play_in_editor():return
 u.unregister_slate_post_tick_callback(handle)
 try:
  path='/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol'
  bp=u.load_asset(path)
  cdo=u.get_default_object(u.load_class(None,path+'_C'))
  cdo.modify()
  O.set_properties(cdo,json.dumps({
   'AttachmentLocation':'(X=0,Y=0,Z=0)',
   'AttachmentRotation':'(Pitch=0,Yaw=0,Roll=0)',
   'MuzzleOffset':'(X=15,Y=0,Z=3)'
  }))
  g=u.load_object(None,path+':EquipGuard')
  for setter,param,maker,values in [
   ('SetActorRelativeLocation','NewRelativeLocation','Math|Vector|MakeVector',{'X':'-120.0','Y':'0.0','Z':'155.0'}),
   ('SetActorRelativeRotation','NewRelativeRotation','Math|Rotator|MakeRotator',{'Pitch':'-25.0','Yaw':'0.0','Roll':'0.0'})]:
   for n in [n for n in B.find_nodes(g) if info(n).type_id.endswith('|'+setter)]:
    old=pin(n,param).connected_pins
    assert len(old)==1
    if info(old[0].node).type_id==maker:continue
    loc=n.get_node_pos()
    new=B.create_node(g,maker,u.IntPoint(loc.x-220,loc.y+160))
    assert new
    for k,v in values.items():B.set_pin_value(pin(new,k).pin_id,v)
    vout=next(p for p in info(new).output_pins if p.type_id!='Exec')
    B.break_pins(old[0],pin(n,param).pin_id)
    B.connect_pins(vout.pin_id,pin(n,param).pin_id)
    assert pin(n,param).connected_pins[0].node==new
    out[setter]={p.name:B.get_pin_value(p.pin_id) for p in info(new).input_pins}
  B.compile_blueprint(bp,True)
  assert u.EditorAssetLibrary.save_loaded_asset(bp,False)
  out['saved']=True
 except:out['error']=traceback.format_exc()
 (r/'grip-guard-path-result.json').write_text(json.dumps(out,indent=2))
handle=u.register_slate_post_tick_callback(apply)
if L.is_in_play_in_editor():L.editor_request_end_play()


