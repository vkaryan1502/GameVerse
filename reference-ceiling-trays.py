import unreal,json,traceback,math
R='C:/Users/vk285/Documents/New folder/';r={'created':[]};room='01'
try:
 exec(compile(open(R+'phase8-lib.py').read(),R+'phase8-lib.py','exec'));boxmesh=unreal.load_asset(folder+'SM_Equipment_Bevel_Box');asset=unreal.load_asset(folder+'SM_SM_Overhead_Cable_Tray')
 if not asset:
  parts=[((0,0,0),(.01,.01,.01),dark),((-38,0,0),(7,200,14),steel),((38,0,0),(7,200,14),steel)]
  for y in [-80,-40,0,40,80]:parts.append(((0,y,-4),(80,7,6),steel))
  for x in [-22,0,22]:parts.append(((x,0,7),(5,200,5),dark))
  sources=[]
  for pos,size,mat in parts:
   a=s.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(*pos));a.static_mesh_component.set_static_mesh(boxmesh);a.static_mesh_component.set_material(0,mat);a.set_actor_scale3d(unreal.Vector(*(v/100 for v in size)));sources.append(a)
  o=unreal.MergeStaticMeshActorsOptions();o.base_package_name=folder+'SM_Overhead_Cable_Tray';o.destroy_source_actors=True;a=unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem).merge_static_mesh_actors(sources,o);assert a;asset=a.static_mesh_component.static_mesh;s.destroy_actor(a);unreal.EditorAssetLibrary.save_loaded_asset(asset)
 regions=json.load(open(R+'reference-room-details.json'))['regions']
 for room,rects in regions.items():
  for zone,(x0,x1,y0,y1,z) in enumerate(rects):
   ay=y1-y0>=x1-x0;length=(y1-y0 if ay else x1-x0)-160;count=int(length/200);cross=(x0+(x1-x0)*.63) if ay else (y0+(y1-y0)*.63);start=(y0 if ay else x0)+180
   for i in range(count):
    t=start+i*200;p=(cross,t,z+445) if ay else (t,cross,z+445);mesh('Ref_Tray_'+str(zone)+'_'+str(i),asset,p,(1,1,1),None,'Reference_Rework/Ceiling_Trays',0 if ay else 90,False)
    if i%3==0:
     for off in [-34,34]:
      p0=(cross+off,t,z+445) if ay else (t,cross+off,z+445);p1=(p0[0],p0[1],z+493);pipe_between('Ref_Tray_Hanger_'+str(zone)+'_'+str(i)+'_'+str(off),p0,p1,3,dark,'Reference_Rework/Ceiling_Trays')
 r['asset']=asset.get_path_name();r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
except Exception:r['error']=traceback.format_exc()
open(R+'reference-ceiling-trays.json','w').write(json.dumps(r,indent=2))
