import json
B='editor_toolset.toolsets.asset.AssetTools.';S='editor_toolset.toolsets.scene.SceneTools.';O='editor_toolset.toolsets.object.ObjectTools.'
def c(t,a):return execute_tool(t,json.dumps(a))['returnValue']
def run():
 r={'current_level':c(S+'get_current_level',{})}
 for name,cls in [('meshes','StaticMesh'),('skeletal_meshes','SkeletalMesh'),('materials','Material'),('instances','MaterialInstanceConstant'),('decals','MaterialInstanceConstant'),('niagara','NiagaraSystem')]:
  module='Niagara' if cls=='NiagaraSystem' else 'Engine'
  assets=c(B+'find_assets',{'folder_path':'/Game','name':'','asset_type':{'refPath':'/Script/'+module+'.'+cls},'recursive':True})
  r[name]={'count':len(assets),'assets':assets}
 return r
