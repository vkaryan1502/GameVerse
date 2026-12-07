import unreal,json,math,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder');sub=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();cube=unreal.load_asset('/Engine/BasicShapes/Cube');G='/Game/Maps/Underground_City_Geometry/'
mats={k:unreal.load_asset(G+v) for k,v in {'metal':'M_Lab_Equipment_Charcoal','steel':'M_Lab_Brushed_Alloy','wall':'M_R01_Aged_Concrete','floor':'M_Facility_Floor_WorldScale','light':'M_Lab_Light_Diffuser'}.items()};created=[]
def box(label,p,d,mat='metal',yaw=0,collision=True):
 a=sub.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(*p),unreal.Rotator(yaw=yaw));a.set_actor_label('Z13B_'+label);a.set_folder_path('Reference_Correction/Architecture');c=a.static_mesh_component;c.set_static_mesh(cube);c.set_world_scale3d(unreal.Vector(*(v/100 for v in d)));c.set_material(0,mats[mat]);c.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS if collision else unreal.CollisionEnabled.NO_COLLISION);created.append(a.get_name());return a
# Segmented industrial wall infill, preserving all established openings.
for side in [-1,1]:
 for y in [-800,-550,-50,450,800]:
  box('Inset_Service_Panel',(side*982,y,455),(9,180,330));box('Panel_Base',(side*970,y,272),(28,195,55),'steel')
 for x in [side*270,side*560,side*840]:box('Rear_Infill',(x,-982,480),(190,12,340))
 for x in [side*307.5,side*812.5]:box('Front_Infill',(x,982,450),(130,15,310))
for x in [-180,180]:
 box('Rear_Door_Pier',(x,-970,465),(65,90,450),'wall');box('Rear_Door_Frame',(x*0.81,-925,430),(24,32,355),'steel');box('Rear_Door_Trim',(x,-920,465),(18,8,230),'light',collision=False)
box('Rear_Door_Lintel',(0,-955,637),(400,100,55),'wall')
# Central hatch grille: 65 closely spaced slats clipped to a circle, with a cross reinforcement.
for i in range(-32,33):
 x=i*7;r=238
 if abs(x)>=r:continue
 length=2*math.sqrt(r*r-x*x);box('Central_Hatch_Grille',(x,-60,246),(3,length,3),'steel',collision=False)
for radius,count in [(248,80),(288,80),(360,48)]:
 for i in range(count):
  t=2*math.pi*i/count;box('Mechanical_Ring',(radius*math.cos(t),-60+radius*math.sin(t),246),(2*math.pi*radius/count+1,7,5),'metal' if radius==248 else 'steel',math.degrees(t)+90,False)
for angle in [0,90]:box('Hatch_Crossbeam',(0,-60,251),(500,12,7),'metal',angle,False)
# Radial access covers and reinforced ring joints at cardinal directions.
for i in range(4):
 t=2*math.pi*i/4;box('Radial_Access_Plate',(410*math.cos(t),-60+410*math.sin(t),248),(90,36,6),'steel',math.degrees(t),False)
# Light housings along stairs are structural fixtures, with no additional dynamic lights.
for side in [-1,1]:
 for y,z in [(1120,210),(1350,100),(1550,15)]:
  box('Stair_Abutment',(side*235,y,z+55),(55,65,110),'wall');box('Stair_Lamp',(side*235,y-34,z+65),(28,5,45),'light',collision=False)
# Two clear containment bays: hide roofs only in the comparison viewport.
for a in sub.get_all_level_actors():
 if a.get_actor_label().startswith(('Containment_L_Roof','Containment_R_Roof')):a.set_is_temporarily_hidden_in_editor(True)
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).set_level_viewport_camera_info(unreal.Vector(0,1500,2100),unreal.Rotator(pitch=-55,yaw=-90),'')
saved=unreal.EditorLoadingAndSavingUtils.save_map(world,'/Game/Maps/LVL_Z13_ContainmentHall');(R/'z13-correction-pass-b-result.json').write_text(json.dumps({'saved':saved,'added_architecture':len(created)},indent=2))
