import json,traceback
R='C:/Users/vk285/Documents/New folder/';r=json.load(open(R+'phase5-room07-construction.json'));r.pop('error',None);room='07'
try:
 exec(compile(open(R+'phase5-lib.py').read(),R+'phase5-lib.py','exec'));z=180;concrete=unreal.load_asset(folder+'M_Facility_Wall_WorldScale')
 waterpath=folder+'MI_R07_Infected_Water';water=unreal.load_asset(waterpath)
 if not water:
  water=unreal.AssetToolsHelpers.get_asset_tools().create_asset('MI_R07_Infected_Water',folder.rstrip('/'),unreal.MaterialInstanceConstant,unreal.MaterialInstanceConstantFactoryNew());unreal.MaterialEditingLibrary.set_material_instance_parent(water,unreal.load_asset('/Game/StarterContent/Materials/M_Water_Lake'));assert unreal.MaterialEditingLibrary.set_material_instance_vector_parameter_value(water,'Color',unreal.LinearColor(.008,.10,.085,1));unreal.EditorAssetLibrary.save_loaded_asset(water)
 unreal.MaterialEditingLibrary.update_material_instance(water);unreal.EditorAssetLibrary.save_loaded_asset(water);r['water_color']=str(unreal.MaterialEditingLibrary.get_material_instance_vector_parameter_value(water,'Color'))
 mesh('Water_Surface',unreal.load_asset('/Engine/BasicShapes/Plane'),(1760,1000,247),(12,9.5,1),water,'Water_Surface',collision=False)
 v=s.spawn_actor_from_class(unreal.NavModifierVolume,unreal.Vector(1760,1000,350));v.set_actor_label('R07_Water_Nav_Exclusion');v.set_folder_path('Underground_City/Room_07/Navigation');v.set_actor_scale3d(unreal.Vector(6,4.75,2));v.set_editor_property('area_class',unreal.NavArea_Null);r['created'].append(v.get_path_name());r['nav_exclusion_bounds']=[x.to_tuple() for x in v.get_actor_bounds(False)]
 # Pump and treatment machinery on the east perimeter, clear of the walkway and exits.
 for j,y in enumerate([820,1270]):
  cylinder('Storage_Tank_'+str(j),(2810,y,z),160,230,steel,'Treatment_Equipment')
  cylinder('Tank_Collar_'+str(j),(2810,y,z+215),170,15,dark,'Treatment_Equipment')
  box('Tank_Status_'+str(j),(2810,y-83,z+155),(65,3,25),cyan,'Treatment_Equipment',collision=False)
 box('Pump_Plinth',(2780,460,z+10),(240,180,20),concrete,'Treatment_Equipment')
 cylinder('Pump_Motor',(2780,500,z+20),75,130,dark,'Treatment_Equipment',True,unreal.Rotator(pitch=90,yaw=0))
 cylinder('Pump_Body',(2780,445,z+20),100,90,steel,'Treatment_Equipment')
 for y in [650,1450]:
  cylinder('Inlet_Pipe_'+str(y),(2410,y,215),22,380,rust,'Fluid_Pipes',False,unreal.Rotator(pitch=90,yaw=0))
  mesh('Valve_Wheel_'+str(y),torus,(2630,y,350),(.7,.7,.18),red,'Valves',collision=False,rot=unreal.Rotator(pitch=90))
  box('Valve_Spindle_'+str(y),(2630,y,282.5),(10,10,135),steel,'Valves',collision=False)
 console('Pump_Control',2800,1790,z)
 for j,x in enumerate([2740,2890]):
  cylinder('Chemical_Drum_'+str(j),(x,-40,z),70,100,dark,'Chemicals')
  cylinder('Chemical_Cap_'+str(j),(x,-40,z+98),73,5,steel,'Chemicals')
 for j,y in enumerate([460,1480]):point('Teal_Water_Fill_'+str(j),(1760,y,520),650,(.025,.48,.32),680)
 for j,y in enumerate([180,1900]):
  point('Warning_'+str(j),(1760,y,480),350,(1,.04,.015),280)
  text('Water_Warning_'+str(j),'07 / INFECTED WATER\nTREATMENT BASIN - KEEP OUT',(1760,y,455),90 if j==0 else -90,20,(240,170,35))
 for j,(x,y) in enumerate([(760,500),(2800,1650)]):luminaire('Utility_Light_'+str(j),x,y,620)
 cylinder('Ceiling_Return_Line',(660,-80,610),20,1900,rust,'Fluid_Pipes',False,unreal.Rotator(pitch=90,yaw=90))
 for k in range(4):box('Waterline_Debris_'+str(k),(1180+k*110,575,249),(60,24,6),dark,'Waterline_Debris',yaw=k*21,collision=False)
 finish_room((760,150,355),55)
except Exception:r['error']=traceback.format_exc()
open(R+'phase5-room07-construction.json','w').write(json.dumps(r,indent=2))


