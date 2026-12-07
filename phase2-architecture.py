import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/'
r={'created':[],'materials':{}}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();assert w.get_name()=='Underground_city_lvl'
 tools=unreal.AssetToolsHelpers.get_asset_tools();ml=unreal.MaterialEditingLibrary
 folder='/Game/Maps/Underground_City_Geometry'
 def material(name,color,tile,metallic,rough):
  path=folder+'/'+name;m=unreal.load_asset(path)
  if m:ml.delete_all_material_expressions(m)
  if True:
   if not m:m=tools.create_asset(name,folder,unreal.Material,unreal.MaterialFactoryNew())
   pos=ml.create_material_expression(m,unreal.MaterialExpressionWorldPosition,-600,0)
   norm=ml.create_material_expression(m,unreal.MaterialExpressionVertexNormalWS,-600,180)
   custom=ml.create_material_expression(m,unreal.MaterialExpressionCustom,-250,0)
   custom.set_editor_property('output_type',unreal.CustomMaterialOutputType.CMOT_FLOAT3)
   i1=unreal.CustomInput();i1.set_editor_property('input_name','P');i2=unreal.CustomInput();i2.set_editor_property('input_name','N');custom.set_editor_property('inputs',[i1,i2])
   code='float3 n=abs(N); float2 uv=n.z>0.7?P.xy:(n.x>n.y?P.yz:P.xz); float2 q=abs(frac(uv/'+str(tile)+')-0.5); float seam=step(0.488,max(q.x,q.y)); float grain=0.96+0.04*sin(P.x*0.31+sin(P.y*0.29)*3+P.z*0.27); return float3('+','.join(str(x) for x in color)+')*grain*lerp(1.0,0.48,seam);'
   custom.set_editor_property('code',code)
   assert ml.connect_material_expressions(pos,'',custom,'P');assert ml.connect_material_expressions(norm,'',custom,'N')
   assert ml.connect_material_property(custom,'',unreal.MaterialProperty.MP_BASE_COLOR)
   for prop,val,y in [(unreal.MaterialProperty.MP_ROUGHNESS,rough,250),(unreal.MaterialProperty.MP_METALLIC,metallic,350)]:
    c=ml.create_material_expression(m,unreal.MaterialExpressionConstant,-250,y);c.set_editor_property('r',val);ml.connect_material_property(c,'',prop)
   errors=ml.recompile_material(m);assert not errors,str(errors)
   unreal.EditorAssetLibrary.save_loaded_asset(m)
  r['materials'][name]=path;return m
 floor=material('M_Facility_Floor_WorldScale',(0.21,0.235,0.24),100.0,0.0,0.72)
 wall=material('M_Facility_Wall_WorldScale',(0.29,0.31,0.30),200.0,0.0,0.85)
 metal=unreal.load_asset('/Game/StarterContent/Materials/M_Metal_Steel')
 ceiling=unreal.load_asset('/Game/StarterContent/Materials/M_Concrete_Poured')
 before=list(s.get_all_level_actors());count=0
 for a in before:
  if isinstance(a,unreal.StaticMeshActor):
   f=str(a.get_folder_path())
   if f.startswith('Underground_City/'):
    m=wall if '/Walls/' in f else floor if '/Floors/' in f or '/Stairs/' in f else ceiling if '/Ceilings' in f else None
    if m:a.static_mesh_component.set_material(0,m);count+=1
 r['surface_overrides']=count
 mesh=unreal.load_asset(folder+'/SM_Playable_Modeling_Box')
 def box(name,xyz,size,mat,sub,collision=True):
  a=s.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(*xyz));a.set_actor_label(name);a.set_folder_path('Underground_City/Architecture/'+sub)
  a.static_mesh_component.set_static_mesh(mesh);a.set_actor_scale3d(unreal.Vector(*(v/100 for v in size)));a.static_mesh_component.set_material(0,mat)
  if not collision:a.set_actor_enable_collision(False)
  r['created'].append(a.get_path_name());return a
 # Top-edge structural beams and thin base plinths stay inside the existing shell.
 for a in before:
  if isinstance(a,unreal.StaticMeshActor) and '/Walls/' in str(a.get_folder_path()):
   loc,ex=a.get_actor_bounds(False);size=[ex.x*2,ex.y*2,ex.z*2]
   if min(size[:2])>80:continue
   for suffix,z,h in [('Crown',loc.z+ex.z-15,30),('Plinth',loc.z-ex.z+12,24)]:
    box('Facility_'+suffix+'_'+a.get_actor_label(),(loc.x,loc.y,z),(size[0]+4,size[1]+4,h),metal,'Structural_Trim',False)
 # Two connecting suites, with 240 cm clear openings and 280 cm clear headroom.
 for name,x,y0,y1,z,door in [('Control_Lab',-1380,720,2280,360,1500),('Workshop_Exit',1110,6300,7560,0,6930)]:
  for suffix,start,end in [('A',y0,door-120),('B',door+120,y1)]:
   box('Facility_Partition_'+name+'_'+suffix,(x,(start+end)/2,z+250),(24,end-start,500),wall,'Partitions')
  box('Facility_Partition_'+name+'_Header',(x,door,z+390),(24,240,220),wall,'Partitions')
  for side in [-1,1]:box('Facility_Frame_'+name+'_'+str(side),(x,door+side*127,z+140),(36,14,280),metal,'Door_Frames')
  box('Facility_Frame_'+name+'_Lintel',(x,door,z+287),(36,268,14),metal,'Door_Frames')
 r['actors_after']=len(s.get_all_level_actors())
except Exception:r['error']=traceback.format_exc()
open(R+'phase2-architecture-result.json','w').write(json.dumps(r,indent=2))

