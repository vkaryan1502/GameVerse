import unreal,json,math,traceback
R='C:/Users/vk285/Documents/New folder/';r={'created':[],'removed':[]};room='01'
try:
 exec(compile(open(R+'phase8-lib.py').read(),R+'phase8-lib.py','exec'));boxmesh=unreal.load_asset(folder+'SM_Equipment_Bevel_Box');by={a.get_actor_label():a for a in s.get_all_level_actors()};m=unreal.load_asset(folder+'M_Lab_Telemetry_Display');ceiling=unreal.load_asset(folder+'M_R01_Aged_Concrete')
 for a in s.get_all_level_actors():
  n=a.get_actor_label()
  if isinstance(a,unreal.StaticMeshActor) and n.startswith('Ceiling_'):a.static_mesh_component.set_material(0,ceiling)
  if n=='R01_Central_Platform_ID':s.destroy_actor(a);r['removed'].append(n);continue
  if n.startswith('R06_Camera_') and n.endswith('_Viewport'):a.static_mesh_component.set_material(0,m)
  if n.startswith('R06_Camera_') and n.endswith('_Panel'):a.static_mesh_component.set_material(0,dark)
  if n.startswith('R06_Camera_') and n.endswith('_Status'):
   p=a.get_actor_location();baseline=next(b for b in json.load(open(R+'reference-rework-inspection.json'))['before'] if b['label']==n);p.z=baseline['location'][2]+44;a.set_actor_location(p,False,False);a.text_render.set_world_size(8);a.text_render.set_text(n.split('_')[2]+' / ARCHIVED TELEMETRY')
  if isinstance(a,unreal.PointLight) and n.startswith('R07_'):a.point_light_component.set_intensity(min(a.point_light_component.intensity,220))
  if isinstance(a,unreal.PointLight) and '_Ref_' in n:
   a.point_light_component.set_editor_property('max_draw_distance',2000.0);a.point_light_component.set_editor_property('max_distance_fade_range',400.0);a.point_light_component.set_source_radius(18)
 a=by['R01_Research_Dais'];a.set_actor_scale3d(unreal.Vector(16,16,.06));
 for a in s.get_all_level_actors():
  if a.get_actor_label().startswith('R01_Dais_Edge_Segment_'):
   p=a.get_actor_location();p.x=-1530+(p.x+1530)*800/562;p.y=-5200+(p.y+5200)*800/562;p.z=728;a.set_actor_location(p,False,False);sc=a.get_actor_scale3d();sc.y*=800/562;a.set_actor_scale3d(sc)
 for a in s.get_all_level_actors():
  n=a.get_actor_label()
  if n.startswith('R01_Dais_Grate_'):
   p=a.get_actor_location();p.x=-1530+(p.x+1530)*.7;p.y=-5200+(p.y+5200)*.7;p.z=729;a.set_actor_location(p,False,False);sc=a.get_actor_scale3d();sc.x*=.7;sc.y*=.7;a.set_actor_scale3d(sc)
  if n.startswith('R01_Ref_Floor_Lamp'):
   p=a.get_actor_location();p.x=-1530+(p.x+1530)*1.35;p.y=-5200+(p.y+5200)*1.35;a.set_actor_location(p,False,False)
 cylinder('Ref_Inner_Recess',(-1530,-5200,726.3),760,1.4,dark,'Reference_Rework/Central_Grate',False)
 # Six reinforced glass observation windows with localized cool laboratory light.
 room='03'
 for side,x in [('West',-2420),('East',-640)]:
  for j,y in enumerate([-2460,-1740,-1020]):
   box('Ref_'+side+'_Observation_Window_'+str(j),(x,y-183,490),(480,2,220),glass,'Reference_Rework/Observation_Glass',collision=False)
   point('Ref_'+side+'_Observation_Light_'+str(j),(x,y-160,600),110,(.48,.67,.92),350,False)
 # Small storage's horizontal chemical vessel fits the gap between the existing shelves.
 room='04';pipe_between('Ref_Chemical_Vessel',(1780,-3500,650),(1960,-3500,650),150,steel,'Reference_Rework/Chemical_Storage')
 for x in [1800,1940]:
  mesh('Ref_Vessel_Band_'+str(x),torus,(x,-3500,650),(1.6,1.6,.2),dark,'Reference_Rework/Chemical_Storage',collision=False,rot=unreal.MathLibrary.make_rot_from_z(unreal.Vector(1,0,0)));box('Ref_Vessel_Cradle_'+str(x),(x,-3500,566),(20,150,52),dark,'Reference_Rework/Chemical_Storage',collision=False)
 # Examination beds inside the two experimental containment units.
 room='02'
 for j,y in enumerate([-5960,-4490]):
  box('Ref_Examination_Pad_'+str(j),(1170,y,966),(255,110,14),paper,'Reference_Rework/Experiment_Beds',collision=False)
  for x in [1080,1260]:box('Ref_Pad_Restraint_'+str(j)+'_'+str(x),(x,y,974),(12,120,3),dark,'Reference_Rework/Experiment_Beds',collision=False)
 # Recognizable microscope on the free end of the existing instrument bench.
 room='08';x=-1220;y=1780;z=454
 box('Ref_Microscope_Foot',(x,y,z+4),(50,60,8),paper,'Reference_Rework/Microscope',collision=False)
 box('Ref_Microscope_Column',(x,y+18,z+32),(12,15,52),paper,'Reference_Rework/Microscope',collision=False)
 a=box('Ref_Microscope_Neck',(x,y+10,z+58),(18,36,14),paper,'Reference_Rework/Microscope',collision=False);a.set_actor_rotation(unreal.Rotator(roll=-20),False)
 box('Ref_Microscope_Stage',(x,y-3,z+27),(37,36,4),dark,'Reference_Rework/Microscope',collision=False)
 cylinder('Ref_Objective',(x,y-6,z+33),8,15,steel,'Reference_Rework/Microscope',False)
 pipe_between('Ref_Optical_Tube',(x,y-8,z+57),(x,y-22,z+80),13,dark,'Reference_Rework/Microscope');pipe_between('Ref_Eyepiece',(x,y-22,z+80),(x,y-26,z+87),16,steel,'Reference_Rework/Microscope')
 pipe_between('Ref_Focus_Dial',(x+8,y+18,z+38),(x+20,y+18,z+38),14,dark,'Reference_Rework/Microscope')
 # Multi-lens surgical lamp underside rather than one featureless glowing disc.
 room='12';by['R12_Surgical_Light_Diffuser'].static_mesh_component.set_material(0,dark)
 for i in range(6):
  a=i*math.pi/3;cylinder('Ref_Surgical_Lens_'+str(i),(-2320+math.cos(a)*38,6500+math.sin(a)*38,491),27,2,white,'Reference_Rework/Surgical_Lighting',False)
 r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
except Exception:r['error']=traceback.format_exc()
open(R+'reference-room-specific.json','w').write(json.dumps(r,indent=2))

