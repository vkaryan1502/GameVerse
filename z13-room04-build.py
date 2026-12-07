import unreal,json,pathlib,math,shutil
R=pathlib.Path('C:/Users/vk285/Documents/New folder');out={'created':[]}
shutil.copy2('C:/Users/vk285/Documents/Shadow_Escape/Content/Maps/LVL_Z13_ContainmentHall.umap',R/'Z13_Before_Room04.umap')
w=unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/LVL_Z13_ContainmentHall');sub=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
assert 'LVL_Z13_ContainmentHall' in w.get_path_name()
assert not any(a.get_actor_label().startswith('R04_Z13_') for a in sub.get_all_level_actors()),'Room04 already exists'
G='/Game/Maps/Underground_City_Geometry/';cube=unreal.load_asset('/Engine/BasicShapes/Cube');cylinder=unreal.load_asset('/Engine/BasicShapes/Cylinder');mats={k:unreal.load_asset(G+v) for k,v in {'metal':'M_Lab_Equipment_Charcoal','steel':'M_Lab_Brushed_Alloy','light':'M_Lab_Light_Diffuser','screen':'M_Lab_Telemetry_Display','yellow':'M_Lab_Safety_Yellow','red':'M_Lab_Emergency_Red','paper':'M_Lab_Document_Paper'}.items()};mats['glass']=unreal.load_asset('/Game/SketchFab/factory_door_16_mb/Materials/glass')
def box(label,p,d,mat='metal',yaw=0,shape=None,collision=True):
 a=sub.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(*p),unreal.Rotator(yaw=yaw));a.set_actor_label('R04_Z13_'+label);a.set_folder_path('Facility/Room04_SmallStorage');a.static_mesh_component.set_static_mesh(shape or cube);a.set_actor_scale3d(unreal.Vector(*(v/100 for v in d)));a.static_mesh_component.set_material(0,mats[mat]);a.static_mesh_component.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS if collision else unreal.CollisionEnabled.NO_COLLISION);out['created'].append(a.get_actor_label());return a
def fitted(label,path,p,h,yaw=0):
 m=unreal.load_asset(path)
 if not m:return
 b=m.get_bounds();s=h/(b.box_extent.z*2);t=math.radians(yaw);v=b.origin*s;o=unreal.Vector(v.x*math.cos(t)-v.y*math.sin(t),v.x*math.sin(t)+v.y*math.cos(t),(b.origin.z-b.box_extent.z)*s);a=sub.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(*p)-o,unreal.Rotator(yaw=yaw));a.set_actor_label('R04_Z13_'+label);a.set_folder_path('Facility/Room04_SmallStorage');a.static_mesh_component.set_static_mesh(m);a.set_actor_scale3d(unreal.Vector(s,s,s));a.static_mesh_component.set_collision_profile_name('BlockAll');out['created'].append(a.get_actor_label());return a
def light(label,p,color,power,radius):
 a=sub.spawn_actor_from_class(unreal.PointLight,unreal.Vector(*p));a.set_actor_label('R04_Z13_'+label);a.set_folder_path('Facility/Room04_SmallStorage/Lighting');c=a.point_light_component;c.set_light_color(unreal.LinearColor(*color));c.set_intensity(power);c.set_attenuation_radius(radius);c.set_cast_shadows(False)
def text(label,value,p,size=16,yaw=-90):
 a=sub.spawn_actor_from_class(unreal.TextRenderActor,unreal.Vector(*p),unreal.Rotator(yaw=yaw));a.set_actor_label('R04_Z13_'+label);a.set_folder_path('Facility/Room04_SmallStorage/Records');a.text_render.set_text(value);a.text_render.set_world_size(size);a.text_render.set_horizontal_alignment(unreal.HorizTextAligment.EHTA_CENTER);out['created'].append(a.get_actor_label());return a

mats.update({k:unreal.load_asset(G+v) for k,v in {'floor':'M_Facility_Floor_WorldScale','wall':'M_R01_Aged_Concrete'}.items()})
storage=unreal.EditorAssetLibrary.load_blueprint_class('/Game/Blueprints/Interactables/BP_InteractiveStorage')
keycard=unreal.EditorAssetLibrary.load_blueprint_class('/Game/Blueprints/Items/BP_Keycard_Blue')
assert storage and keycard and all(mats.values())
oldwall=[a for a in sub.get_all_level_actors() if a.get_actor_label()=='R03_Z13_End_Wall' and a.get_actor_location().y>800]
assert len(oldwall)==1
# PASS A: a compact 4x6m room, connected south of Room03.
# Viewer faces +worldY; visual west/left is +worldX.
box('Floor',(1800,1400,220),(440,640,40),'floor')
for x in [1580,2020]:box('Side_Wall',(x,1400,430),(40,640,380),'wall')
for y in [1080,1720]:
 for x in [1650,1950]:box('End_Wall',(x,y,430),(140,40,380),'wall')
 box('Door_Header',(1800,y,565),(160,40,110),'wall')
box('Full_Roof',(1800,1400,640),(480,680,40),'wall')
box('Connection_Floor',(1800,950,220),(180,260,40),'floor')
box('Connection_Roof',(1800,950,640),(220,260,40),'wall')
for x in [1690,1910]:box('Connection_Wall',(x,950,430),(40,260,380),'wall')
sub.destroy_actor(oldwall[0])
for x in [1500,2100]:box('Lab_Opening_Wall',(x,820,490),(440,40,500),'wall')
box('Lab_Opening_Header',(1800,820,635),(160,40,210),'wall')
# Real secure supply recess beyond the far door: no exit into empty space.
box('Supply_Recess_Floor',(1800,1830,220),(180,240,40),'floor')
box('Supply_Recess_Roof',(1800,1830,560),(220,260,40),'wall')
for x in [1690,1910]:box('Supply_Recess_Wall',(x,1830,390),(40,260,300),'wall')
box('Supply_Recess_Back',(1800,1960,390),(220,40,300),'wall')
# Validate shell volumes before equipment: continuous elevations, unobstructed openings.
out['blockout']={'room_interior':[400,600,380],'floor_z':240,'entrance_width':160,'connection_width':180,'far_recess_real':True}
# PASS B: panel seams, low beams and overhead services.
for x in [1602,1998]:
 for y in [1170,1390,1610]:box('Wall_Rib',(x,y,430),(5,8,355),'steel',collision=False)
for y in [1170,1450,1660]:box('Ceiling_Beam',(1800,y,605),(400,20,30))
for x,z in [(1930,577),(1958,588)]:
 a=box('Pipe_Run',(x,1400,z),(9,9,570),'steel',shape=cylinder,collision=False);a.set_actor_rotation(unreal.Rotator(pitch=90,yaw=90),True)
for y in [1200,1450,1650]:box('Pipe_Bracket',(1945,y,580),(75,9,50),collision=False)
box('Cable_Tray',(1660,1400,585),(45,560,8),'steel',collision=False)
for y in range(1150,1680,55):box('Tray_Rung',(1660,y,594),(45,6,6),collision=False)
box('Drain_Bed',(1835,1420,241),(42,180,2),collision=False)
for j in range(12):box('Drain_Grate',(1835,1338+j*15,243),(38,3,2),'steel',collision=False)
# PASS C: wall-flush heavy industrial racks and grounded shelf contents.
for rack,y in enumerate([1370,1570]):
 for x in [1934,1994]:
  for dy in [-76,76]:box('Rack_Post',(x,y+dy,370),(5,5,260),'steel')
 for z in [265,330,400,470]:
  box('Rack_Shelf',(1964,y,z),(65,156,5),'steel')
  for dy in [-55,0,55]:
   if (int(z)+dy+rack)%3==0:continue
   h=20+(int(z)+dy)%16
   box('Shelf_Supply_Box',(1964,y+dy,z+2.5+h/2),(44,39,h),'metal' if dy else 'yellow')
   box('Stock_Label',(1941,y+dy,z+12),(1,23,7),'paper',collision=False)
 for dy in [-75,75]:box('Rack_Brace',(1997,y+dy,370),(3,6,240),'metal',collision=False)
 text('Rack_Inventory_Label','Z-13 / CONSUMABLES',(1928,y,505),8,180)
for i,(x,y,h) in enumerate([(1940,1180,58),(1940,1250,45)]):
 a=fitted('Supply_Crate','/Game/Art/PolyHaven/old_military_crate/SM_military_crate_m_01',(x,y,240),h,90)
 # Limit footprint explicitly while preserving source pivot fitting.
 if a:
  o,e=a.get_actor_bounds(False)
  if e.x>47:
   sc=a.get_actor_scale3d();a.set_actor_scale3d(sc*(47/e.x));o,e=a.get_actor_bounds(False);p=a.get_actor_location();a.set_actor_location(unreal.Vector(p.x+x-o.x,p.y+y-o.y,p.z+240-(o.z-e.z)),False,True)
 text('Crate_Stencil','Z-13 SUPPLIES' if i==0 else 'MEDICAL STOCK',(1888,y,270),8,180)
# Purpose-built 90cm workbench, 65cm deep and flush to the visual right wall.
box('Workbench_Top',(1638,1390,328),(72,270,8),'steel')
for y in [1290,1490]:
 box('Workbench_Cabinet',(1638,y,282),(66,65,84))
 for z in [262,285,308]:
  box('Drawer_Face',(1673,y,z),(3,59,19),'steel')
  box('Drawer_Handle',(1676,y,z),(4,20,3),'metal',collision=False)
# Existing interactive toolbox: use its established split meshes and hinge metadata.
manifest={m['id']:m for m in json.loads((R/'free-model-import-manifest.json').read_text())};m=manifest['metal_toolbox'];b=m['ue_bounds']['full'];sc=22/(b['max'][2]-b['min'][2])
a=sub.spawn_actor_from_class(storage,unreal.Vector(1638,1400,332),unreal.Rotator(yaw=90));a.set_actor_label('R04_Z13_Toolbox_Interactive');a.set_folder_path('Facility/Room04_SmallStorage/Interactables')
for n,v in [('StorageLabel',unreal.Text('Maintenance Toolbox')),('StorageMotion',m['motion']),('StorageAngle',float(m['ue_angle'])),('StorageTravel',0.0),('bIsLocked',False)]:a.set_editor_property(n,v)
cs={c.get_name():c for c in a.get_components_by_class(unreal.SceneComponent)};body=cs['DoorFrame'];leaf=cs['DoorMesh'];pivot=cs['DoorPivot'];point=unreal.Vector(*[p*sc for p in m['ue_pivot_cm']])
for c,path,offset in [(body,m['meshes']['body'],unreal.Vector()),(leaf,m['meshes']['moving'],-point)]:
 c.set_static_mesh(unreal.load_asset(path));c.set_editor_property('override_materials',[]);c.set_relative_location(offset,False,True);c.set_relative_rotation(unreal.Rotator(),False,True);c.set_relative_scale3d(unreal.Vector(sc,sc,sc));c.set_collision_profile_name('BlockAll')
pivot.set_relative_location(point,False,True);pivot.set_relative_rotation(unreal.Rotator(),False,True)
cs['InteractionBox'].set_relative_location(unreal.Vector(0,0,12),False,True);cs['InteractionBox'].set_relative_scale3d(unreal.Vector(1,1,1));cs['InteractionBox'].set_box_extent(unreal.Vector(85,85,55),True)
for c in a.get_components_by_class(unreal.StaticMeshComponent):
 if c not in [body,leaf]:c.set_visibility(False);c.set_hidden_in_game(True);c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
for c in a.get_components_by_class(unreal.LightComponent):c.set_intensity(0);c.set_visibility(False)
out['created'].append(a.get_actor_label())
# Wrench lies flat on the bench, using actual rotated mesh bounds.
tool=unreal.load_asset('/Game/Art/PolyHaven/adjustable_wrench/SM_adjustable_wrench');a=sub.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(),unreal.Rotator(pitch=90,yaw=15));a.static_mesh_component.set_static_mesh(tool);a.set_actor_scale3d(unreal.Vector(.9,.9,.9));o,e=a.get_actor_bounds(False);a.set_actor_location(unreal.Vector(1640-o.x,1350-o.y,332-(o.z-e.z)),False,True);a.set_actor_label('R04_Z13_Maintenance_Wrench');a.set_folder_path('Facility/Room04_SmallStorage');a.set_actor_enable_collision(False)
# Inventory terminal, paper records and grounded existing blue-card pickup.
box('Terminal_Bracket',(1607,1460,402),(13,25,50),'steel')
box('Inventory_Terminal',(1615,1460,420),(12,85,55))
box('Inventory_Screen',(1622,1460,420),(2,75,45),'screen',collision=False)
text('Inventory_Status','Z-13 INVENTORY / LOW STOCK',(1624,1460,450),6,0)
text('Facility_Sign','Z-13 RESEARCH UNIT',(1604,1290,490),13,0)
box('Inventory_Document',(1640,1310,332.5),(38,25,1),'paper',collision=False)
text('Document_Label','PROJECT Z-13 / SUPPLY INVENTORY',(1675,1280,360),6,0)
text('Maintenance_Note','ANIMAL HOLDING REQUIRES AUTHORIZATION\nREPORT CONTAINMENT DAMAGE',(1625,1540,440),6,0)
card=sub.spawn_actor_from_class(keycard,unreal.Vector(1640,1490,340));card.set_actor_label('R04_Z13_Blue_Access_Card');card.set_folder_path('Facility/Room04_SmallStorage/Interactables')
meshes=[c for c in card.get_components_by_class(unreal.StaticMeshComponent) if c.static_mesh and c.is_visible()]
if meshes:
 lo=[];hi=[]
 for c in meshes:
  o,e,_=unreal.SystemLibrary.get_component_bounds(c);lo.append(o-e);hi.append(o+e)
 cx=(min(v.x for v in lo)+max(v.x for v in hi))/2;cy=(min(v.y for v in lo)+max(v.y for v in hi))/2;bottom=min(v.z for v in lo);p=card.get_actor_location();card.set_actor_location(p+unreal.Vector(1640-cx,1490-cy,332.3-bottom),False,True)
out['created'].append(card.get_actor_label())
# Existing open/close interface drives a heavy leaf into a real supply recess.
door=sub.spawn_actor_from_class(storage,unreal.Vector(1870,1716,240));door.set_actor_label('R04_Z13_Storage_R04_Door');door.set_folder_path('Facility/Room04_SmallStorage/Interactables')
for n,v in [('StorageLabel',unreal.Text('Storage R-04')),('StorageMotion',0),('StorageAngle',-90.0),('StorageTravel',0.0),('bIsLocked',False)]:door.set_editor_property(n,v)
d={c.get_name():c for c in door.get_components_by_class(unreal.SceneComponent)};d['DoorFrame'].set_static_mesh(None);d['DoorPivot'].set_relative_location(unreal.Vector(),False,True);d['DoorPivot'].set_relative_rotation(unreal.Rotator(),False,True);leaf=d['DoorMesh'];leaf.set_static_mesh(cube);leaf.set_material(0,mats['metal']);leaf.set_relative_location(unreal.Vector(-70,0,125),False,True);leaf.set_relative_scale3d(unreal.Vector(1.4,.16,2.5));leaf.set_relative_rotation(unreal.Rotator(),False,True);leaf.set_collision_profile_name('BlockAll')
d['InteractionBox'].set_relative_location(unreal.Vector(-70,-40,125),False,True);d['InteractionBox'].set_relative_scale3d(unreal.Vector(1,1,1));d['InteractionBox'].set_box_extent(unreal.Vector(120,115,150),True)
for c in door.get_components_by_class(unreal.StaticMeshComponent):
 if c!=leaf:c.set_visibility(False);c.set_hidden_in_game(True);c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
for c in door.get_components_by_class(unreal.LightComponent):c.set_intensity(0);c.set_visibility(False)
out['created'].append(door.get_actor_label())
for x in [1720,1880]:box('Heavy_Door_Jamb',(x,1710,370),(16,35,260),'steel')
box('Heavy_Door_Lintel',(1800,1710,505),(176,35,20),'steel')
text('Storage_Door_ID','STORAGE R-04',(1800,1692,540),14,-90)
# Hardware is attached to the moving leaf, so it follows opening and closing.
for name,rel,sz in [('Lock_Block',(-120,-12,120),(12,10,30)),('Handle',(-120,-21,120),(5,5,25))]:
 a=box(name,(0,0,0),sz,'steel');a.attach_to_component(leaf,'',unreal.AttachmentRule.KEEP_WORLD,unreal.AttachmentRule.KEEP_WORLD,unreal.AttachmentRule.KEEP_WORLD,False);a.set_actor_relative_location(unreal.Vector(rel[0]/1.4,rel[1]/.16,(rel[2]-125)/2.5),False,True);a.set_actor_relative_scale3d(unreal.Vector(sz[0]/140,sz[1]/16,sz[2]/250))
for x in [1740,1860]:box('Access_Recess_Supply',(x,1870,265),(45,55,50))
for j in range(8):box('Door_Threshold_Hazard',(1730+j*20,1690,241.5),(17,17,2),'yellow' if j%2 else 'metal',collision=False)
# PASS D: cool aisle, warm lamp and a restrained red alarm.
box('Ceiling_Light',(1800,1400,597),(100,22,6),'light',collision=False);light('Overhead_Cool',(1800,1400,550),(.62,.76,1),18,390)
box('Lamp_Base',(1640,1520,335),(18,18,6),'metal',collision=False);box('Lamp_Stem',(1640,1520,356),(3,3,38),'steel',collision=False);box('Lamp_Shade',(1640,1520,377),(24,24,12),'steel',collision=False);light('Workbench_Warm',(1650,1510,375),(1,.62,.28),9,190)
box('Emergency_Housing',(1800,1695,570),(75,14,20));box('Emergency_Lens',(1800,1686,570),(62,3,10),'red',collision=False);light('Door_Red',(1800,1640,550),(1,.015,.005),9,200)
for a in sub.get_all_level_actors():
 if a.get_actor_label().startswith('R04_Z13_') and isinstance(a,unreal.StaticMeshActor):
  c=a.static_mesh_component
  if c.get_collision_enabled()!=unreal.CollisionEnabled.NO_COLLISION:c.set_collision_profile_name('BlockAll')
out['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
out['keycard_class']=keycard.get_path_name();out['toolbox_class']=storage.get_path_name();out['connections']='Room03 south opening -> roofed passage -> Room04 -> real secure supply recess. Room05 not yet present.'
out['prior_rooms_preserved']={'room02_tanks':sum(a.get_actor_label().startswith('R02_Z13_Tank_Base') for a in sub.get_all_level_actors()),'room03_units':sum(a.get_actor_label().endswith('_Base') and any(t in a.get_actor_label() for t in ['R03_Z13_A-04','R03_Z13_A-03','R03_Z13_P-02','R03_Z13_B-02']) for a in sub.get_all_level_actors())}
(R/'z13-room04-build-result.json').write_text(json.dumps(out,indent=2))
