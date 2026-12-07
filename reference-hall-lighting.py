import unreal,json,traceback,math
R='C:/Users/vk285/Documents/New folder/';r={'created':[],'removed':[],'pipe_fixes':[]};room='01'
try:
 exec(compile(open(R+'phase8-lib.py').read(),R+'phase8-lib.py','exec'));aa=s.get_all_level_actors();floor=unreal.load_asset(folder+'M_Facility_Floor_WorldScale');wall=unreal.load_asset(folder+'M_Facility_Wall_WorldScale')
 for a in aa:
  n=a.get_actor_label()
  if n.startswith('Ceiling_') and isinstance(a,unreal.StaticMeshActor):a.static_mesh_component.set_material(0,wall)
  if n.startswith(('R01_Instrument_','R01_Research_Array_Label')):r['removed'].append(n);s.destroy_actor(a);continue
  if n.startswith(('R01_Pipe_','R02_Overhead_Fluid_Pipe_','R03_Service_Pipe_','R05_Overhead_Water_Pipe_','R06_Signal_Cable_','R08_Reagent_Service_Line','R07_Ceiling_Return_Line')):
   a.set_actor_rotation(unreal.MathLibrary.make_rot_from_z(unreal.Vector(0,1,0)),False);r['pipe_fixes'].append(n)
  if n=='R01_Research_Dais':a.static_mesh_component.set_material(0,floor);sc=a.get_actor_scale3d();sc.z=.06;a.set_actor_scale3d(sc)
  if isinstance(a,unreal.PointLight) and str(a.get_folder_path()).startswith('Underground_City/'):
   c=a.point_light_component
   if n.startswith('Light_'):c.set_intensity(max(200,c.intensity*.65));c.set_source_radius(45)
   if n=='R01_Central_Array_Fill':c.set_intensity(180);c.set_light_color(unreal.LinearColor(.5,.65,.8,1));c.set_attenuation_radius(750)
   if n.startswith('R01_') and 'Task_Light' in n:c.set_intensity(380);c.set_light_color(unreal.LinearColor(.43,.65,.9,1))
   if n.startswith('R01_') and 'Emergency' in n:c.set_intensity(120)
 # Floor landmark: low grating with cross members instead of the tall prototype instrument.
 for i in range(-9,10):
  x=i*27;length=2*math.sqrt(max(0,260*260-x*x));box('Ref_Central_Grille_'+str(i),(-1530+x,-5200,729),(3,length,2),dark,'Reference_Rework/Central_Grate',collision=False)
 for ang in [45,135,225,315]:
  theta=math.radians(ang);x=-1530+math.cos(theta)*630;y=-5200+math.sin(theta)*630
  box('Ref_Floor_Lamp_Housing_'+str(ang),(x,y,731),(135,54,22),dark,'Reference_Rework/Floor_Practicals',yaw=ang,collision=False)
  box('Ref_Floor_Lamp_Diffuser_'+str(ang),(x,y,743),(113,37,3),white,'Reference_Rework/Floor_Practicals',yaw=ang,collision=False)
  point('Ref_Floor_Lamp_'+str(ang),(x,y,765),180,(1,.66,.36),330,False)
 # Reduce emissive clipping while retaining visible practical sources.
 for name,color,power in [('M_Lab_Status_Cyan',(.06,.32,.48),.8),('M_Lab_Light_Diffuser',(.9,.68,.42),1.5),('M_Lab_Emergency_Red',(.6,.025,.012),1.2)]:
  m=unreal.load_asset(folder+name);ml=unreal.MaterialEditingLibrary;ml.delete_all_material_expressions(m);c=ml.create_material_expression(m,unreal.MaterialExpressionConstant3Vector,-300,0);c.set_editor_property('constant',unreal.LinearColor(*color,1));ml.connect_material_property(c,'',unreal.MaterialProperty.MP_BASE_COLOR);e=ml.create_material_expression(m,unreal.MaterialExpressionConstant3Vector,-300,180);e.set_editor_property('constant',unreal.LinearColor(*(v*power for v in color),1));ml.connect_material_property(e,'',unreal.MaterialProperty.MP_EMISSIVE_COLOR);assert not list(ml.recompile_material(m));unreal.EditorAssetLibrary.save_loaded_asset(m)
 r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
except Exception:r['error']=traceback.format_exc()
open(R+'reference-hall-lighting.json','w').write(json.dumps(r,indent=2))
