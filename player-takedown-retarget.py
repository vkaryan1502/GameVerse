import unreal as u,pathlib,json,traceback
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
out={}
try:
 source=u.load_asset('/Game/Characters/UEFN_Mannequin/Meshes/SKM_UEFN_Mannequin')
 target=u.load_asset('/Game/Characters/Mannequins/Meshes/SKM_Quinn_Simple')
 assert source and target
 rigs=[]
 for mesh in [source,target]:
  rig=u.new_object(u.IKRigDefinition)
  ctl=u.IKRigController.get_controller(rig)
  assert ctl.set_skeletal_mesh(mesh)
  assert ctl.apply_auto_generated_retarget_definition()
  rigs.append(rig)
 rt=u.new_object(u.IKRetargeter)
 c=u.IKRetargeterController.get_controller(rt)
 for side,rig,mesh in [(u.RetargetSourceOrTarget.SOURCE,rigs[0],source),(u.RetargetSourceOrTarget.TARGET,rigs[1],target)]:
  c.set_ik_rig(side,rig)
  c.set_preview_mesh(side,mesh)
 c.add_default_ops()
 ar=u.AssetRegistryHelpers.get_asset_registry()
 src='/Game/Animations/Animations/Interactions/Takedowns/'
 clips=[]
 for suffix in ['A','V']:
  n='AM_M_relaxed_takedown_stand_B_'+suffix
  a=u.load_asset(src+n)
  assert a and a.get_editor_property('skeleton'),n
  tr=a.get_editor_property('slot_anim_tracks')[0].get_editor_property('anim_track')
  seg=tr.get_editor_property('anim_segments')[0]
  assert seg.get_editor_property('anim_reference'),n+' missing animation'
  clips.append(ar.get_asset_by_object_path(src+n+'.'+n))
 batch=u.IKRetargetBatchOperationInputs(assets_to_retarget=clips,source_mesh=source,target_mesh=target,ik_retarget_asset=rt,prefix='SE_',target_path='/Game/Animations/Animations/Interactions/Takedowns',include_referenced_assets=True)
 result=u.IKRetargetBatchOperation.run_batch_retarget(batch)
 out['assets']=[str(a.package_name) for a in result]
 for a in result:
  asset=a.get_asset()
  assert asset.get_editor_property('skeleton')==target.get_editor_property('skeleton'),str(a.package_name)
  assert u.EditorAssetLibrary.save_loaded_asset(asset,False)
except:out['error']=traceback.format_exc()
(r/'player-takedown-retarget-result.json').write_text(json.dumps(out,indent=2))
