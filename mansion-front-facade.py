import json,math,pathlib,unreal as u
root=pathlib.Path('C:/Users/vk285/Documents/New folder')
level='/Game/Maps/LVL_LuxuryMansionEstate'
levels=u.get_editor_subsystem(u.LevelEditorSubsystem)
assert levels.load_level(level)
ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
world=ed.get_editor_world()
sub=u.get_editor_subsystem(u.EditorActorSubsystem)
aa=sub.get_all_level_actors()
assert not any(str(a.get_folder_path()).startswith('00 Estate/Front facade') for a in aa)
seed=next(a for a in aa if isinstance(a,u.DynamicMeshActor) and a.get_actor_label()=='Mansion entry tread 1')
added=[]
def box(name,x,y,z,w,d,h,pitch=0,group='Entry portico',existing=None):
 a=existing or sub.duplicate_actor(seed,world,u.Vector())
 a.set_actor_rotation(u.Rotator(pitch=pitch),False)
 a.set_actor_scale3d(u.Vector(w/100,d/100,h/100))
 center,_=a.get_actor_bounds(False)
 a.set_actor_location(a.get_actor_location()+u.Vector(x,y,z)-center,False,False)
 a.set_actor_label(name)
 a.set_folder_path('00 Estate/Front facade/'+group)
 c=a.get_dynamic_mesh_component()
 c.set_collision_profile_name('BlockAll')
 c.set_collision_enabled(u.CollisionEnabled.QUERY_AND_PHYSICS)
 c.set_complex_as_simple_collision_enabled(True,False)
 c.update_collision(False)
 added.append(a)
# The wider landing meets the existing foyer at 60 cm. Lower treads flare toward the drive.
for i,(w,y) in enumerate([(970,-1980),(900,-1870),(830,-1760),(760,-1625)],1):
 h=15*i
 depth=110 if i<4 else 160
 a=next(a for a in aa if a.get_actor_label()==f'Mansion entry tread {i}')
 box(f'Flared approach tread {i}',0,y,h/2,w,depth,h,group='Entry stairs',existing=a)
box('Portico landing at threshold',0,-1550,30,755,120,60)
for x in [-305,305]:
 box('Portico column plinth',x,-1730,85,102,94,50)
 box('Portico column shaft',x,-1730,276,63,65,340)
 box('Portico column capital',x,-1730,447,106,100,32)
 box('Facade pilaster base',x,-1520,85,92,46,50)
 box('Facade pilaster shaft',x,-1520,254,57,38,312)
 box('Facade pilaster capital',x,-1520,425,92,48,32)
box('Portico canopy',0,-1625,469,780,350,28)
box('Projecting entry cornice',0,-1790,491,825,53,22)
for s in [-1,1]:
 box('Pediment sloping cornice',s*201,-1790,551,439,49,30,-s*15)
# The arch is an open outline at the entry face, built with small box voussoirs.
for x in [-231,231]:
 box('Entry arch jamb',x,-1519,176,29,32,232)
for i in range(17):
 t=math.pi*i/16
 box('Segmented entry arch '+str(i+1),231*math.cos(t),-1524,292+104*math.sin(t),43,39,23,math.degrees(t)+90)
# Tie the central projection into the recessed wings, following the existing south wall and apertures.
for lo,hi in [(-3265,-385),(385,3265)]:
 x=(lo+hi)/2
 for z,w,d,h in [(483,hi-lo,32,24),(838,hi-lo,28,24)]:
  box('Recessed wing horizontal cornice',x,-1511,z,w,d,h,group='Wing bays')
for x in [-3230,-1625,-1225,1560,3230]:
 box('Wing bay vertical pilaster',x,-1514,260,42,32,380,group='Wing bays')
for a in aa:
 label=a.get_actor_label()
 if not label.startswith(('Study office window sill H -15','West gallery window sill H -15','Additional lounge window sill H -15','Guest lounge window sill H -15','South stair gallery window sill H -15','West courtyard gallery window sill H -15','East courtyard gallery window sill H -15')):continue
 p,e=a.get_actor_bounds(False)
 for x in [p.x-e.x-7,p.x+e.x+7]:
  box('Front window side surround',x,-1519,p.z+123,15,24,169,group='Window surrounds')
 box('Front window projecting sill',p.x,-1523,p.z+e.z,2*e.x+40,35,15,group='Window surrounds')
 box('Front window head trim',p.x,-1519,p.z+210,2*e.x+40,24,16,group='Window surrounds')
# Three open vehicle bays on the east side.
for x in [1890,2245,2605,2960]:
 box('Garage bay pier',x,-1547,223,31,65,326,group='Garage bays')
box('Garage projecting header',2425,-1545,404,1138,106,35,group='Garage bays')
box('Garage top coping',2425,-1545,433,1172,120,19,group='Garage bays')
# Entrance approach connects the new flared treads back to the circular drive.
walk=next(a for a in aa if a.get_actor_label()=='Entry walkway')
box('Drive court approach walk',0,-2160,0,850,260,12,group='Entry stairs',existing=walk)
for a in added:
 assert a.get_dynamic_mesh_component().get_collision_enabled()==u.CollisionEnabled.QUERY_AND_PHYSICS
def clear(a,b):
 return u.SystemLibrary.line_trace_single(world,u.Vector(*a),u.Vector(*b),u.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[],u.DrawDebugTrace.NONE) is None
checks={'foyer':clear((0,-1810,205),(0,-1390,205))}
for i,x in enumerate([2070,2420,2780],1):checks[f'garage bay {i}']=clear((x,-1750,185),(x,-1370,185))
ed.set_level_viewport_camera_info(u.Vector(-380,-5600,1670),u.Rotator(pitch=-13,yaw=85))
assert levels.save_current_level()
(root/'Mansion_Facade_Result.json').write_text(json.dumps({'map':level,'facade_boxes':len(added),'clear_paths':checks},indent=2))
