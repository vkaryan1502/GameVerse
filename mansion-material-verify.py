import unreal as u,json,pathlib,collections,traceback
R=pathlib.Path('C:/Users/vk285/Documents/New folder');r={}
try:
 u.EditorLoadingAndSavingUtils.load_map('/Game/Maps/LVL_LuxuryMansionEstate');aa=list(u.get_editor_subsystem(u.EditorActorSubsystem).get_all_level_actors());actors={a.get_name():a for a in aa};plan=json.loads((R/'mansion-material-plan.json').read_text());baseline=json.loads((R/'mansion-material-inspect.json').read_text());bad=[];geo=[];counts=collections.Counter()
 for row in plan:
  a=actors[row['actor']];c=a.get_components_by_class(u.MeshComponent)[0];expected='/Game/MansionEstate/Materials/Instances/MI_'+row['role']+'.MI_'+row['role'];got=c.get_material(0)
  if not got or got.get_path_name()!=expected:bad.append({'actor':row['actor'],'got':str(got),'expected':expected})
  counts[row['role']]+=1
 for row in baseline['actors']:
  a=actors[row['name']];p,e=a.get_actor_bounds(False);now=[p.x,p.y,p.z,e.x,e.y,e.z];old=row['center']+row['extent']
  if any(abs(x-y)>.001 for x,y in zip(now,old)) or a.get_actor_label()!=row['label'] or str(a.get_folder_path())!=row['folder']:geo.append(row['name'])
 mats=u.EditorAssetLibrary.list_assets('/Game/MansionEstate/Materials',True,False);stats={}
 for path in mats:
  a=u.load_asset(path)
  if isinstance(a,u.Material):
   try:stats[a.get_name()]=str(u.MaterialEditingLibrary.get_statistics(a))
   except Exception as er:stats[a.get_name()]=str(er)
 r={'saved_map_verified':True,'actors':len(aa),'assigned_meshes':len(plan),'material_mismatches':bad,'geometry_or_organization_changes':geo,'counts':dict(counts),'materials':list(mats),'statistics':stats,'success':not bad and not geo}
except Exception:r['error']=traceback.format_exc()
(R/'mansion-material-final-verification.json').write_text(json.dumps(r,indent=2))

