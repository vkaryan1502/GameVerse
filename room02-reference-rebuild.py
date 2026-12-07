import unreal,json,pathlib,math,traceback
R=pathlib.Path('C:/Users/vk285/Documents/New folder');sub=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();out={'reused':[],'hidden_obsolete_parts':[],'created':[]}
assert 'Underground_city_lvl' in world.get_path_name()
G='/Game/Maps/Underground_City_Geometry/';cube=unreal.load_asset('/Engine/BasicShapes/Cube');cylinder=unreal.load_asset('/Engine/BasicShapes/Cylinder');mats={k:unreal.load_asset(G+v) for k,v in {'metal':'M_Lab_Equipment_Charcoal','steel':'M_Lab_Brushed_Alloy','yellow':'M_Lab_Safety_Yellow','red':'M_Lab_Emergency_Red','screen':'M_Lab_Telemetry_Display','light':'M_Lab_Light_Diffuser','paper':'M_Lab_Document_Paper'}.items()}
def box(label,p,size,mat='metal',yaw=0,shape=None,collision=True):
 a=sub.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(*p),unreal.Rotator(yaw=yaw));a.set_actor_label('R02_Z13_'+label);a.set_folder_path('Facility/Room02_SecretResearch');a.static_mesh_component.set_static_mesh(shape or cube);a.set_actor_scale3d(unreal.Vector(*(x/100 for x in size)));a.static_mesh_component.set_material(0,mats[mat]);a.static_mesh_component.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS if collision else unreal.CollisionEnabled.NO_COLLISION);out['created'].append(a.get_actor_label());return a
def fitted(label,path,p,height,yaw=0):
 m=unreal.load_asset(path)
 if not m:return
 b=m.get_bounds();s=height/(b.box_extent.z*2);t=math.radians(yaw);v=b.origin*s;offset=unreal.Vector(v.x*math.cos(t)-v.y*math.sin(t),v.x*math.sin(t)+v.y*math.cos(t),(b.origin.z-b.box_extent.z)*s);a=sub.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(*p)-offset,unreal.Rotator(yaw=yaw));a.set_actor_label('R02_Z13_'+label);a.set_folder_path('Facility/Room02_SecretResearch');a.static_mesh_component.set_static_mesh(m);a.set_actor_scale3d(unreal.Vector(s,s,s));a.static_mesh_component.set_collision_profile_name('BlockAll');out['created'].append(a.get_actor_label());return a
def light(label,p,color,intensity,radius):
 a=sub.spawn_actor_from_class(unreal.PointLight,unreal.Vector(*p));a.set_actor_label('R02_Z13_'+label);a.set_folder_path('Facility/Room02_SecretResearch/Lighting');c=a.point_light_component;c.set_light_color(unreal.LinearColor(*color));c.set_intensity(intensity);c.set_attenuation_radius(radius);c.set_cast_shadows(False);return a
def text(label,value,p,size=18,yaw=90):
 a=sub.spawn_actor_from_class(unreal.TextRenderActor,unreal.Vector(*p),unreal.Rotator(yaw=yaw));a.set_actor_label('R02_Z13_'+label);a.set_folder_path('Facility/Room02_SecretResearch/Records');c=a.text_render;c.set_text(value);c.set_world_size(size);c.set_horizontal_alignment(unreal.HorizTextAligment.EHTA_CENTER);c.set_text_render_color(unreal.Color(215,196,164,255));out['created'].append(a.get_actor_label());return a
try:
 actors=list(sub.get_all_level_actors())
 # PASS A: correct the two existing assemblies rather than adding duplicate tanks.
 for a in actors:
  label=a.get_actor_label()
  for i,old_y,new_y in [(0,-5960,-6225),(1,-4490,-4500)]:
   prefixes=['R02_Experimental_Dais_'+str(i),'R02_Unit_Base_'+str(i),'R02_Unit_Post_'+str(i),'R02_Unit_Cap_'+str(i),'R02_Observation_Glass_'+str(i),'R02_Side_Glass_'+str(i),'R02_Unit_Status_'+str(i),'R02_Unit_Label_'+str(i),'R02_Unit_Accent_'+str(i),'R02_Ref_Examination_Pad_'+str(i),'R02_Ref_Pad_Restraint_'+str(i)]
   if any(label.startswith(p) for p in prefixes):
    p=a.get_actor_location();a.modify();a.set_actor_location(unreal.Vector(1140+(p.x-1170)*1.25,new_y+(p.y-old_y)*.667,900+(p.z-900)*(.8 if i==0 else .7)),False,True);a.set_actor_scale3d(a.get_actor_scale3d()*unreal.Vector(1.25,.667,.8 if i==0 else .7));out['reused'].append(label)
  if label.startswith(('R02_Pressure_Vessel','R02_Vessel_Lid','R02_Containment_Core','R02_Fluid_Reservoir')):
   a.modify();a.set_actor_hidden_in_game(True);a.set_is_temporarily_hidden_in_editor(True);a.set_actor_enable_collision(False);out['hidden_obsolete_parts'].append(label)
 # PASS B: architecture and centered geometric aisle, leaving the west stair opening clear.
 for side in [-1,1]:
  x=500 if side<0 else 1780
  for y in ([-6250,-5880,-4520] if side<0 else [-6250,-5750,-5250,-4700,-4350]):
   box('Recessed_Wall_Panel',(x,y,1150),(15,200,350));box('Panel_Frame',(x-side*9,y,1325),(28,220,20),'steel')
 for i in range(14):
  y=-5890+i*86
  box('Geometric_Aisle_Diamond',(1140,y,901.5),(52,52,2),'metal',45,collision=False)
  for dx in [-65,65]:box('Geometric_Aisle_Inlay',(1140+dx,y,901.5),(24,24,2),'metal',45,collision=False)
 for y in [-6225,-4500]:
  for x in [895,1385]:box('Tank_Hazard_Side',(x,y,902),(18,250,3),'yellow',collision=False)
  for dy in [-120,120]:
   for i in range(18):box('Tank_Hazard_Stripe',(910+i*27,y+dy,903),(28,18,3),'yellow' if i%2==0 else 'metal',collision=False)
 # PASS C: west genetic-analysis stations; none occupies the existing west entrance opening.
 for i,y in enumerate([-6060,-5680,-4440]):
  fitted('Genetic_Analysis_Desk','/Game/Art/PolyHaven/metal_office_desk/SM_metal_office_desk',(630,y,900),90,-90)
  for dy in [-40,40]:fitted('Genetic_Analysis_Display','/Game/SketchFab/led_tv/StaticMeshes/led_tv',(625,y+dy,990),45,90)
  fitted('Analysis_Chair','/Game/Art/PolyHaven/SchoolChair_01/SM_SchoolChair_01',(780,y,900),95,90)
  box('Analysis_Wall_Display',(510,y,1180),(12,140,90),'metal');box('Diagnostic_Graphics',(519,y,1180),(2,125,75),'screen',collision=False)
 # East synthesis line and an experiment terminal beside the foreground chamber.
 for y in [-5900,-5350,-4800]:
  fitted('Synthesis_Bench','/Game/Art/PolyHaven/metal_office_desk/SM_metal_office_desk',(1650,y,900),90,90)
  for dx in [-45,45]:
   box('Sealed_Process_Vessel',(1650+dx,y,1090),(36,36,160),'steel',shape=cylinder);box('Process_Status_Core',(1650+dx,y,1090),(20,20,120),'red',shape=cylinder,collision=False)
   box('Process_Base',(1650+dx,y,1000),(48,48,24));box('Process_Cap',(1650+dx,y,1180),(45,45,20))
  fitted('Reagent_Container','/Game/Art/PolyHaven/multi_cleaner_bottle/SM_multi_cleaner_bottle',(1600,y+65,990),26)
 fitted('Experiment_Control_Desk','/Game/Art/PolyHaven/metal_office_desk/SM_metal_office_desk',(1510,-4440,900),90,0)
 fitted('Experiment_Control_Display','/Game/SketchFab/led_tv/StaticMeshes/led_tv',(1510,-4440,990),55,0)
 # Reused empty examination pads provide an honest specimen fallback.
 text('Research_Unit_Sign','Z-13\nRESEARCH UNIT',(1140,-6460,1260),27)
 for x in [780,1500]:
  box('Warning_Banner',(x,-6462,1200),(100,5,155),'red',collision=False);text('Biohazard_Warning','BIOHAZARD\nRESTRICTED',(x,-6456,1210),12)
 text('Front_Tank_Plate','Z-13 EXPERIMENTAL PROGRAM',(1140,-4370,948),12)
 for name,value,p,yaw in [('Development_Log','PROJECT Z-13\nDEVELOPMENT LOG',(775,-6070,1050),0),('Progression_Report','SPECIMEN RESPONSE\nPROGRESSION REPORT',(775,-4450,1050),0),('Breach_Warning','CONTAINMENT WARNING\nSUBJECT ACCESS RESTRICTED',(1510,-4330,1080),90),('Restricted_Directive','RESTRICTED DIRECTIVE\nCONTINUE OBSERVATION',(1510,-4410,1020),90)]:text(name,value,p,11,yaw)
 # PASS D: restrained amber focal lighting, cool analysis task light, red accents.
 for y in [-6225,-4500]:
  box('Tank_Amber_Fixture',(1140,y,1105),(380,12,8),'light',collision=False);light('Amber_Tank_Interior',(1140,y,1080),(1,.58,.18),38,400)
 for x,y in [(550,-6000),(1730,-4800)]:box('Emergency_Fixture',(x,y,1320),(12,85,10),'red',collision=False);light('Emergency_Red',(x,y,1250),(1,.015,.005),18,450)
 for y in [-5800,-4700]:light('Cool_Task_Light',(720,y,1190),(.4,.67,1),20,430)
 for a in sub.get_all_level_actors():
  p=a.get_actor_location()
  if 450<p.x<1830 and -6500<p.y<-4100 and p.z>1340:a.set_is_temporarily_hidden_in_editor(True)
 unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).set_level_viewport_camera_info(unreal.Vector(1140,-3400,2950),unreal.Rotator(pitch=-63,yaw=-90),'')
 out['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([world.get_outermost()],False)
 out['room_bounds']={'x':[480,1800],'y':[-6480,-4140],'floor':900,'ceiling':1400};out['connection_note']='Existing west stair entrance and all existing walls/openings preserved; no unverified direct Room08 doorway created.'
except Exception:out['error']=traceback.format_exc()
(R/'room02-rebuild-result.json').write_text(json.dumps(out,indent=2))
