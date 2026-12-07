import unreal,json,traceback,math
R='C:/Users/vk285/Documents/New folder/';r={'created':[],'materials':[],'lights_changed':[]}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();assert w.get_name()=='Underground_city_lvl'
 assert not any(a.get_actor_label().startswith('R01_') for a in s.get_all_level_actors()),'Room 01 already exists'
 tools=unreal.AssetToolsHelpers.get_asset_tools();ml=unreal.MaterialEditingLibrary;folder='/Game/Maps/Underground_City_Geometry'
 def mat(name,color,rough=.6,metal=.0,emit=0):
  path=folder+'/'+name;m=unreal.load_asset(path)
  if not m:
   m=tools.create_asset(name,folder,unreal.Material,unreal.MaterialFactoryNew());c=ml.create_material_expression(m,unreal.MaterialExpressionConstant3Vector,-400,0);c.set_editor_property('constant',unreal.LinearColor(*color,1));ml.connect_material_property(c,'',unreal.MaterialProperty.MP_BASE_COLOR)
   for prop,v,y in [(unreal.MaterialProperty.MP_ROUGHNESS,rough,150),(unreal.MaterialProperty.MP_METALLIC,metal,250)]:
    a=ml.create_material_expression(m,unreal.MaterialExpressionConstant,-400,y);a.set_editor_property('r',v);ml.connect_material_property(a,'',prop)
   if emit:
    e=ml.create_material_expression(m,unreal.MaterialExpressionConstant3Vector,-400,350);e.set_editor_property('constant',unreal.LinearColor(*(v*emit for v in color),1));ml.connect_material_property(e,'',unreal.MaterialProperty.MP_EMISSIVE_COLOR)
   errors=ml.recompile_material(m);assert not errors,str(errors);unreal.EditorAssetLibrary.save_loaded_asset(m)
  r['materials'].append(path);return m
 dark=mat('M_Lab_Equipment_Charcoal',(.035,.055,.065),.48,.65)
 steel=mat('M_Lab_Brushed_Alloy',(.25,.29,.30),.38,.8)
 cyan=mat('M_Lab_Status_Cyan',(.025,.55,.85),.32,.1,3)
 white=mat('M_Lab_Light_Diffuser',(.6,.75,.85),.45,0,4)
 red=mat('M_Lab_Emergency_Red',(.8,.012,.007),.4,0,3)
 yellow=mat('M_Lab_Safety_Yellow',(.8,.42,.025),.65,.15)
 paper=mat('M_Lab_Document_Paper',(.62,.63,.56),.9)
 glass=unreal.load_asset('/Game/StarterContent/Materials/M_Glass');rust=unreal.load_asset('/Game/StarterContent/Materials/M_Metal_Rust');grime=unreal.load_asset('/Game/StarterContent/Materials/M_Concrete_Grime')
 boxmesh=unreal.load_asset(folder+'/SM_Playable_Modeling_Box');cylmesh=unreal.load_asset('/Game/StarterContent/Shapes/Shape_Cylinder');torus=unreal.load_asset('/Game/StarterContent/Shapes/Shape_Torus')
 def mesh(name,m,pos,scale,material=None,sub='Equipment',yaw=0,collision=True,rot=None):
  a=s.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(*pos),rot or unreal.Rotator(yaw=yaw));a.set_actor_label('R01_'+name);a.set_folder_path('Underground_City/Room_01/'+sub);a.static_mesh_component.set_static_mesh(m);a.set_actor_scale3d(unreal.Vector(*scale))
  if material:a.static_mesh_component.set_material(0,material)
  if not collision:a.set_actor_enable_collision(False)
  r['created'].append(a.get_path_name());return a
 def box(name,pos,size,material,sub='Equipment',yaw=0,collision=True):return mesh(name,boxmesh,pos,tuple(v/100 for v in size),material,sub,yaw,collision)
 def cylinder(name,pos,diam,height,material,sub='Equipment',collision=True,rot=None):return mesh(name,cylmesh,pos,(diam/100,diam/100,height/100),material,sub,0,collision,rot)
 def text(name,content,pos,yaw,size=18,color=(180,215,225)):
  a=s.spawn_actor_from_class(unreal.TextRenderActor,unreal.Vector(*pos),unreal.Rotator(yaw=yaw));a.set_actor_label('R01_'+name);a.set_folder_path('Underground_City/Room_01/Signage');c=a.text_render;c.set_text(content);c.set_world_size(size);c.set_text_render_color(unreal.Color(*color));c.set_horizontal_alignment(unreal.HorizTextAligment.EHTA_CENTER);a.set_actor_enable_collision(False);r['created'].append(a.get_path_name());return a
 def point(name,pos,intensity,color,radius=500,shadow=False):
  a=s.spawn_actor_from_class(unreal.PointLight,unreal.Vector(*pos));a.set_actor_label('R01_'+name);a.set_folder_path('Underground_City/Room_01/Lighting');c=a.point_light_component;c.set_intensity(intensity);c.set_light_color(unreal.LinearColor(*color,1));c.set_attenuation_radius(radius);c.set_source_radius(25);c.set_cast_shadows(shadow);r['created'].append(a.get_path_name());return a
 # Room-local fill replaces the overbright prototype wash. Other room lights are untouched.
 for a in s.get_all_level_actors():
  if isinstance(a,unreal.PointLight) and 'Upper_Main' in str(a.get_folder_path()):
   c=a.point_light_component;c.set_intensity(1300);c.set_light_color(unreal.LinearColor(.48,.68,.88,1));c.set_attenuation_radius(850);c.set_source_radius(50);r['lights_changed'].append(a.get_actor_label())
 # Circular low research dais, with a traversable 12 cm rise and a central instrument.
 cx,cy,z=-1530,-5200,720
 cylinder('Research_Dais',(cx,cy,z),1100,12,dark,'Central_Platform')
 mesh('Research_Dais_Rim',torus,(cx,cy,z+12),(12,12,.1),steel,'Central_Platform',collision=False)
 for i in range(-12,13):
  x=i*36;length=2*math.sqrt(max(0,520*520-x*x))
  box('Dais_Grate_'+str(i),(cx+x,cy,z+13),(6,length,2),steel,'Central_Platform',collision=False)
 cylinder('Instrument_Base',(cx,cy,z+14),190,25,steel,'Central_Platform')
 cylinder('Instrument_Core',(cx,cy,z+39),130,85,dark,'Central_Platform')
 cylinder('Instrument_Cap',(cx,cy,z+124),150,8,steel,'Central_Platform')
 mesh('Instrument_Status_Ring',torus,(cx,cy,z+125),(1.6,1.6,.1),cyan,'Central_Platform',collision=False)
 for i in range(4):
  ang=i*math.pi/2;x=cx+math.cos(ang)*620;y=cy+math.sin(ang)*620
  box('Dais_Warning_Block_'+str(i),(x,y,z+2),(100,30,3),yellow,'Central_Platform',yaw=i*90,collision=False)
 # Four paired scientific console and sample-display bays along the side walls.
 for side,x,face in [('West',-2620,1),('East',-440,-1)]:
  for j,y in enumerate([-6400,-4120]):
   prefix=side+'_'+str(j+1)
   box(prefix+'_Worktop',(x,y,812),(100,260,8),steel)
   for off in [-92,92]:
    box(prefix+'_Pedestal_'+str(off),(x,y+off,765),(86,58,90),dark)
    for hz in [747,777,797]:box(prefix+'_Drawer_'+str(off)+'_'+str(hz),(x+face*44,y+off,hz),(2,48,2),steel,collision=False)
   # Computer monitor, keyboard and a physical laboratory analyser.
   box(prefix+'_Monitor_Stand',(x,y-45,836),(16,18,40),dark)
   box(prefix+'_Monitor',(x,y-45,865),(14,85,55),dark)
   box(prefix+'_Display',(x+face*7.5,y-45,866),(1,74,44),cyan,collision=False)
   for k in range(4):box(prefix+'_Display_Line_'+str(k),(x+face*8.2,y-45,853+k*8),(1,56-8*k,1),dark,collision=False)
   box(prefix+'_Keyboard',(x+face*30,y-45,819),(30,64,3),dark)
   box(prefix+'_Analyser',(x,y+66,840),(60,68,48),dark)
   box(prefix+'_Analyser_Window',(x+face*31,y+66,848),(2,45,20),cyan,collision=False)
   mesh(prefix+'_Chair',unreal.load_asset('/Game/StarterContent/Props/SM_Chair'),(x+face*150,y-45,720),(.95,.95,.95),None,'Furniture',yaw=180 if side=='West' else 0,collision=False)
   # Containment display above the worktop, with steel framing and glass front.
   box(prefix+'_Display_Back',(x-face*66,y,930),(16,270,250),dark,'Containment_Displays')
   for yy in [-132,132]:box(prefix+'_Display_Post_'+str(yy),(x-face*30,y+yy,950),(72,8,210),steel,'Containment_Displays')
   for zz in [845,1055]:box(prefix+'_Display_Rail_'+str(zz),(x-face*30,y,zz),(72,270,8),steel,'Containment_Displays')
   box(prefix+'_Safety_Glass',(x+face*7,y,950),(2,252,200),glass,'Containment_Displays',collision=False)
   for k in [-1,1]:
    cylinder(prefix+'_Sample_Base_'+str(k),(x-face*28,y+k*78,849),46,8,steel,'Containment_Displays')
    cylinder(prefix+'_Sample_Vessel_'+str(k),(x-face*28,y+k*78,857),32,110,glass,'Containment_Displays',False)
    cylinder(prefix+'_Sample_Core_'+str(k),(x-face*28,y+k*78,860),12,90,cyan,'Containment_Displays',False)
    cylinder(prefix+'_Sample_Cap_'+str(k),(x-face*28,y+k*78,967),35,6,steel,'Containment_Displays')
   text(prefix+'_Station_Label','RESEARCH / '+prefix.upper(),(x+face*17,y,1080),0 if side=='West' else 180,14)
   point(prefix+'_Task_Light',(x+face*70,y,1050),1800,(.12,.48,.8),460)
   # Documents are visible dressing, not inventory pickups.
   for k in range(3):box(prefix+'_Document_'+str(k),(x+face*26,y+30+k*18,817),(24,16,.3),paper,'Documents',yaw=k*13,collision=False)
 # Utility cabinets, panels and ventilation racks on the north wall.
 for i,x in enumerate([-2520,-2100,-980,-560]):
  box('Storage_'+str(i),(x,-6920,825),(150,90,210),dark,'Storage')
  box('Storage_Door_'+str(i),(x,-6873,825),(140,4,195),steel,'Storage')
  box('Storage_Handle_'+str(i),(x+45,-6869,830),(4,5,24),dark,'Storage')
  for k in range(4):box('Storage_Vent_'+str(i)+'_'+str(k),(x,-6868,887+k*10),(88,2,3),dark,'Storage',collision=False)
  text('Storage_ID_'+str(i),'ARCHIVE '+str(i+1),(x,-6864,858),90,12)
 for i,x in enumerate([-2300,-800]):
  box('Electrical_Panel_'+str(i),(x,-7052,1030),(180,28,160),steel,'Services')
  box('Electrical_Inset_'+str(i),(x,-7036,1030),(150,4,130),dark,'Services')
  text('Electrical_Text_'+str(i),'HIGH VOLTAGE',(x,-7031,1030),90,14,(240,170,30))
 # Clear-height ceiling services, at least 360 cm above the floor.
 for x in [-2400,-650]:
  box('Vent_Duct_'+str(x),(x,-5310,1165),(105,3300,85),dark,'Overhead_Services')
  for j,y in enumerate(range(-6800,-3700,400)):
   box('Duct_Band_'+str(x)+'_'+str(j),(x,y,1165),(112,10,92),steel,'Overhead_Services',collision=False)
  for dx in [-95,95]:
   cylinder('Pipe_'+str(x)+'_'+str(dx),(x+dx,-6950,1125),18,3200,rust,'Overhead_Services',False,unreal.Rotator(pitch=90,yaw=90,roll=0))
 for i,y in enumerate([-6600,-5900,-4500,-3800]):
  box('Ceiling_Beam_'+str(i),(-1530,y,1190),(2520,30,45),steel,'Structure')
  for x in [-2300,-760]:
   box('Luminaire_Housing_'+str(i)+'_'+str(x),(x,y,1110),(100,40,18),dark,'Lighting_Fixtures')
   box('Luminaire_Diffuser_'+str(i)+'_'+str(x),(x,y,1099),(85,28,3),white,'Lighting_Fixtures',collision=False)
 # Main corridor and annex portals remain full width; doors are visibly retracted.
 for name,center,yaw in [('Main_Corridor',(-1530,-3545),0),('Research_Annex',(-250,-5160),90)]:
  x,y=center
  for sign in [-1,1]:
   px=x+sign*435 if yaw==0 else x;py=y if yaw==0 else y+sign*435
   box(name+'_Portal_Post_'+str(sign),(px,py,900),(55,65,360) if yaw==0 else (65,55,360),steel,'Security_Portals')
   px=x+sign*570 if yaw==0 else x;py=y if yaw==0 else y+sign*570
   box(name+'_Retracted_Door_'+str(sign),(px,py,895),(200,24,350) if yaw==0 else (24,200,350),dark,'Security_Portals')
  box(name+'_Portal_Lintel',(x,y,1100),(925,65,60) if yaw==0 else (65,925,60),dark,'Security_Portals')
  if yaw==0:pos=(x,y-38,1090);face=-90;lamp=(x+380,y-50,1130)
  else:pos=(x-38,y,1090);face=180;lamp=(x-50,y-380,1130)
  text(name+'_Label',name.replace('_',' ').upper()+' / AUTHORIZED ONLY',pos,face,16)
  cylinder(name+'_Emergency_Lens',lamp,24,16,red,'Lighting_Fixtures',False)
  point(name+'_Emergency_Light',lamp,1200,(1,.025,.015),300)
 # Reinforced structural pillars against perimeter, outside the central circulation zone.
 for x in [-2760,-300]:
  for y in [-6100,-4450]:
   box('Pillar_'+str(x)+'_'+str(y),(x,y,960),(70,90,480),grime,'Structure')
   box('Pillar_Foot_'+str(x)+'_'+str(y),(x,y,745),(100,120,50),dark,'Structure')
 # Floor drains and small abandoned-equipment clusters stay by the walls.
 for side,x in [('West',-2500),('East',-560)]:
  box(side+'_Drain_Recess',(x,-5600,721),(64,420,2),dark,'Drains',collision=False)
  for k in range(20):box(side+'_Drain_Bar_'+str(k),(x,-5790+k*20,723),(64,5,2),steel,'Drains',collision=False)
  for k in range(3):
   box(side+'_Equipment_Case_'+str(k),(x,-6750+k*90,745),(65,65,50),dark,'Abandoned_Equipment',yaw=k*8)
   box(side+'_Case_Trim_'+str(k),(x,-6750+k*90,772),(66,66,4),steel,'Abandoned_Equipment',yaw=k*8)
 text('North_Header','BIOLOGICAL RESEARCH / CENTRAL HALL',(-1530,-7040,1080),90,32)
 text('North_Subheader','SECTOR 01   /   CONTAINMENT PROTOCOL ACTIVE',(-1530,-7039,1020),90,16,(240,165,45))
 text('Central_Platform_ID','RESEARCH ARRAY 01',(-1530,-5825,758),-90,18)
 point('Central_Array_Fill',(-1530,-5200,1080),1700,(.15,.42,.7),780)
 s.clear_actor_selection_set();unreal.SystemLibrary.execute_console_command(w,'RebuildNavigation');unreal.SystemLibrary.execute_console_command(w,'DisableAllScreenMessages')
 unreal.EditorLevelLibrary.set_level_viewport_camera_info(unreal.Vector(-1530,-6700,910),unreal.Rotator(pitch=-2,yaw=90,roll=0))
 r['total_actors']=len(s.get_all_level_actors())
except Exception:r['error']=traceback.format_exc()
open(R+'phase3-construction.json','w').write(json.dumps(r,indent=2))
