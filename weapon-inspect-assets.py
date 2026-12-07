import unreal,json,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder');out={'characters':{},'assets':[],'animation_details':{},'input':{}}
reg=unreal.AssetRegistryHelpers.get_asset_registry()
for a in reg.get_assets_by_path('/Game',recursive=True):
 n=str(a.asset_name).lower();cl=str(a.asset_class_path.asset_name)
 if any(t in n for t in ['pistol','weapon','gunshot','muzzle','death','attack','stick']) and cl in ['Blueprint','StaticMesh','SkeletalMesh','AnimSequence','AnimMontage','SoundWave','SoundCue','NiagaraSystem']:out['assets'].append({'path':str(a.package_name),'class':cl})
for key,path in [('player','/Game/Blueprints/Characters/BP_Player'),('guard','/Game/Blueprints/AI/AI_Character/BP_Guard')]:
 cls=unreal.EditorAssetLibrary.load_blueprint_class(path);obj=unreal.get_default_object(cls);mesh=obj.get_editor_property('Mesh');asset=mesh.get_skinned_asset();d={'mesh':asset.get_path_name(),'anim_class':str(mesh.get_editor_property('anim_class')),'sockets':list(mesh.get_all_socket_names()),'defaults':{}}
 if isinstance(asset,unreal.SkeletalMesh):d['skeleton']=asset.get_editor_property('skeleton').get_path_name()
 for prop in ['Health','MaxHealth','WeaponSocket','CurrentWeapon','AttackDamage','MeleeRange']:
  try:d['defaults'][prop]=str(obj.get_editor_property(prop))
  except:pass
 out['characters'][key]=d
for a in out['assets']:
 if a['class'] not in ['AnimSequence','AnimMontage']:continue
 asset=unreal.load_asset(a['path']);d={'skeleton':asset.get_editor_property('skeleton').get_path_name(),'length':asset.get_play_length()}
 if isinstance(asset,unreal.AnimMontage):
  try:d['slots']=[str(t.slot_name) for t in asset.get_editor_property('slot_anim_tracks')]
  except:pass
 out['animation_details'][a['path']]=d
for path in ['/Game/Input/IMC_Default','/Game/Input/IMC_MouseLook']:
 m=unreal.load_asset(path);d=[]
 if m:
  for mapping in m.get_editor_property('mappings'):
   d.append({'action':mapping.action.get_path_name() if mapping.action else None,'key':str(mapping.key)})
 out['input'][path]=d
(R/'weapon-asset-inspection.json').write_text(json.dumps(out,indent=2,default=str))

