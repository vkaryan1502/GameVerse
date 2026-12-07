import unreal as u,json,pathlib,traceback
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
p='/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol'
o={}
try:
 ar=u.AssetRegistryHelpers.get_asset_registry()
 o['sounds']=[str(a.package_name) for a in ar.get_assets_by_class(u.TopLevelAssetPath('/Script/Engine','SoundWave'),True) if str(a.package_name).startswith('/Game/')]
 for name in ['TryFire','Reload','CompleteReload','CanWeaponAct']:
  g=u.load_object(None,p+':'+name)
  o[name]=[{'t':i.type_id,'path':n.get_name(),'pins':{v.name:[x.node.get_name() for x in v.connected_pins] for v in i.input_pins if v.connected_pins}} for n in B.find_nodes(g) for i in [B._get_node_info(n)]]
 o['types']={k:list(B.find_node_types(g,k,[])) for k in ['PlaySoundatLocation','SpawnEmitteratLocation','TransformLocation','SetTimerbyFunctionName']}
except:o['error']=traceback.format_exc()
(r/'pistol-feedback-inspect.json').write_text(json.dumps(o,indent=2))
