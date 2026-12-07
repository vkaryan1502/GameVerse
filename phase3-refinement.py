import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();ml=unreal.MaterialEditingLibrary
 path='/Game/Maps/Underground_City_Geometry/M_R01_Aged_Concrete';m=unreal.load_asset(path)
 if not m:
  m=unreal.AssetToolsHelpers.get_asset_tools().create_asset('M_R01_Aged_Concrete','/Game/Maps/Underground_City_Geometry',unreal.Material,unreal.MaterialFactoryNew())
  pos=ml.create_material_expression(m,unreal.MaterialExpressionWorldPosition,-500,0);normal=ml.create_material_expression(m,unreal.MaterialExpressionVertexNormalWS,-500,150);custom=ml.create_material_expression(m,unreal.MaterialExpressionCustom,-200,0);i=unreal.CustomInput();i.set_editor_property('input_name','P');j=unreal.CustomInput();j.set_editor_property('input_name','N');custom.set_editor_property('inputs',[i,j]);custom.set_editor_property('output_type',unreal.CustomMaterialOutputType.CMOT_FLOAT3)
  custom.set_editor_property('code','float3 n=abs(N);float2 uv=n.x>n.y?P.yz:P.xz;float2 q=abs(frac(uv/200)-0.5);float seam=step(0.489,max(q.x,q.y));float h=max(0,P.z-720);float streak=0.5+0.5*sin(uv.x*0.029+sin(uv.x*0.007)*3);float damp=exp(-h/105)*(0.35+0.65*streak);float grain=.91+.09*sin(P.x*.017+P.y*.021+sin(P.z*.019)*2);return lerp(float3(.18,.20,.20),float3(.055,.075,.068),damp)*grain*lerp(1,.5,seam);')
  ml.connect_material_expressions(pos,'',custom,'P');ml.connect_material_expressions(normal,'',custom,'N');ml.connect_material_property(custom,'',unreal.MaterialProperty.MP_BASE_COLOR)
  c=ml.create_material_expression(m,unreal.MaterialExpressionConstant,-200,230);c.set_editor_property('r',.78);ml.connect_material_property(c,'',unreal.MaterialProperty.MP_ROUGHNESS);r['material_errors']=list(ml.recompile_material(m));unreal.EditorAssetLibrary.save_loaded_asset(m)
 r['walls_changed']=[]
 for a in s.get_all_level_actors():
  p=a.get_actor_location();f=str(a.get_folder_path());name=a.get_actor_label()
  if isinstance(a,unreal.StaticMeshActor) and '/Walls/' in f and -2850<=p.x<=-210 and -7120<=p.y<=-3520 and p.z>850:
   a.static_mesh_component.set_material(0,m);r['walls_changed'].append(name)
  if isinstance(a,unreal.PointLight):
   if 'Upper_Main' in f:a.point_light_component.set_intensity(750)
   if name.startswith('R01_') and name.endswith('_Task_Light'):a.point_light_component.set_intensity(650)
   if name.startswith('R01_') and 'Emergency_Light' in name:a.point_light_component.set_intensity(550)
 # Side wall safety signs are legible from the playable centre aisle.
 for side,x,yaw in [('West',-2808,0),('East',-252,180)]:
  a=s.spawn_actor_from_class(unreal.TextRenderActor,unreal.Vector(x,-5900,985),unreal.Rotator(yaw=yaw));a.set_actor_label('R01_'+side+'_Biohazard_Sign');a.set_folder_path('Underground_City/Room_01/Signage');a.text_render.set_text('BIOHAZARD\nBSL-4 / NO UNAUTHORIZED ENTRY');a.text_render.set_world_size(18);a.text_render.set_text_render_color(unreal.Color(240,175,35));a.text_render.set_horizontal_alignment(unreal.HorizTextAligment.EHTA_CENTER);a.set_actor_enable_collision(False)
 unreal.EditorLevelLibrary.set_level_viewport_camera_info(unreal.Vector(-1850,-6150,900),unreal.Rotator(pitch=-2,yaw=125,roll=0))
 r['bounds']=[]
 for a in s.get_all_level_actors():
  if a.get_actor_label().startswith('R01_') and isinstance(a,unreal.StaticMeshActor):
   p,e=a.get_actor_bounds(False)
   if p.z-e.z<719 or p.z+e.z>1221:r['bounds'].append({'name':a.get_actor_label(),'min_z':p.z-e.z,'max_z':p.z+e.z})
except Exception:r['error']=traceback.format_exc()
open(R+'phase3-refinement.json','w').write(json.dumps(r,indent=2))
