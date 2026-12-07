import unreal, json, shutil, os

LEVEL='/Game/Maps/Underground_city_lvl'
ls=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
actors=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
assert world.get_name()=='Underground_city_lvl', world.get_name()
ls.save_current_level()
source=unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_content_dir()+'Maps/Underground_city_lvl.umap')
backup='C:/Users/vk285/Documents/New folder/Underground_city_lvl_before_reference.umap'
if not os.path.exists(backup): shutil.copy2(source,backup)
pool=[a for a in actors.get_all_level_actors() if isinstance(a,unreal.StaticMeshActor) and str(a.get_folder_path()).startswith('Underground_City/') and a.get_actor_label().startswith(('Floor_','Wall_'))]
pool.sort(key=lambda a:a.get_name())
meshpath='/Game/Maps/Underground_City_Geometry/SM_Playable_Modeling_Box'
box=unreal.load_asset(meshpath)
if not box:
    dm=unreal.DynamicMesh()
    unreal.GeometryScript_Primitives.append_box(dm,unreal.GeometryScriptPrimitiveOptions(),unreal.Transform(),100,100,100,origin=unreal.GeometryScriptPrimitiveOriginMode.CENTER)
    res=unreal.GeometryScript_NewAssetUtils.create_new_static_mesh_asset_from_mesh(dm,meshpath,unreal.GeometryScriptCreateNewStaticMeshAssetOptions())
    box=res[0] if isinstance(res,tuple) else res
    box.set_editor_property('static_materials',[])
    unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem).add_simple_collisions(box,unreal.ScriptingCollisionShapeType.BOX)
    unreal.EditorAssetLibrary.save_loaded_asset(box)
assert box

# The rectangles trace the supplied image, excluding furniture and decorations.
# Each image-plan unit is 12 cm. Minimum passage clearance is 300 cm.
S=12.0
rects=[]
def space(name,group,x1,y1,x2,y2):
    rects.append((name,group,(x1-350)*S,(y1-650)*S,(x2-350)*S,(y2-650)*S))
space('Upper_Main','Main_Chamber',115,60,330,355)
space('Upper_Right_Annex','Main_Chamber',385,110,495,305)
space('Upper_Annex_Link','Corridors',330,200,385,240)
space('Main_Stair_Plan_Link','Corridors',200,355,245,415)
space('Central_Hall','Central_Hall',115,415,330,595)
space('Hall_North_West_Recess','Central_Hall',140,380,170,415)
space('Hall_North_East_Recess','Central_Hall',280,380,310,415)
space('Hall_West_North_Wing','Central_Hall',85,440,115,490)
space('Hall_West_South_Wing','Central_Hall',85,535,115,580)
space('Hall_East_North_Wing','Central_Hall',330,440,360,490)
space('Hall_East_South_Wing','Central_Hall',330,535,360,580)
space('Left_Middle_Link','Corridors',170,595,200,710)
space('Left_Middle_Chamber','Left_Chambers',140,710,330,840)
space('East_Hall_Down_Link','Corridors',275,595,305,685)
space('East_Hall_Across_Link','Corridors',305,655,385,685)
space('Right_Main_Chamber','Right_Chambers',385,630,605,820)
space('Right_Upper_Link','Corridors',525,575,555,630)
space('Right_Upper_Chamber','Right_Chambers',440,465,605,575)
space('Right_Upper_Nook_Link','Corridors',495,435,525,465)
space('Right_Upper_Nook','Right_Chambers',465,385,555,435)
space('Sleeping_Entry','Corridors',180,840,210,875)
space('Sleeping_Main','Sleeping_Quarters',85,875,225,1065)
space('Left_Middle_South_Link','Corridors',245,840,275,900)
space('Middle_Lower_Across','Corridors',275,870,455,900)
space('Right_Main_South_Link','Corridors',440,820,495,925)
space('Lower_Right_Spine','Corridors',465,900,495,1145)
space('Lower_Right_North_Link','Corridors',495,925,525,955)
space('Lower_Right_North','Lower_Right_Chambers',525,900,630,980)
space('Lower_Right_South_Link','Corridors',495,1035,525,1065)
space('Lower_Right_South','Lower_Right_Chambers',525,1010,630,1115)
space('Sleeping_Crosspassage','Corridors',225,1010,440,1045)
space('Sleeping_Cell_NW','Sleeping_Quarters',280,955,310,1010)
space('Sleeping_Cell_NE','Sleeping_Quarters',335,955,365,1010)
space('Sleeping_Cell_SW','Sleeping_Quarters',280,1045,310,1095)
space('Sleeping_Cell_SE','Sleeping_Quarters',335,1045,365,1095)
space('Sleeping_East_Vestibule','Sleeping_Quarters',390,985,440,1045)
space('Lower_Central_West_Spine','Corridors',390,1045,420,1145)
space('Sleeping_South_Link','Corridors',170,1065,200,1120)
space('Lower_West_Chamber','Sleeping_Quarters',115,1120,270,1225)
space('Lower_West_East_Link','Corridors',270,1170,335,1200)
space('Lower_Central_Chamber','Lower_Central_Complex',335,1145,550,1250)

xs=sorted(set(v for r in rects for v in (r[2],r[4])))
ys=sorted(set(v for r in rects for v in (r[3],r[5])))
cells={}
for i in range(len(xs)-1):
    for j in range(len(ys)-1):
        x,y=(xs[i]+xs[i+1])/2,(ys[j]+ys[j+1])/2
        owner=next((r for r in rects if r[2]<x<r[4] and r[3]<y<r[5]),None)
        if owner: cells[i,j]=owner
seen=set(); pending=[next(iter(cells))]
while pending:
    p=pending.pop()
    if p in seen: continue
    seen.add(p); i,j=p
    pending += [q for q in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)) if q in cells and q not in seen]
assert len(seen)==len(cells), 'Disconnected plan'
specs=[]
for name,group,x1,y1,x2,y2 in rects:
    specs.append(('Floor_'+name,'Floors/'+group,(x1+x2)/2,(y1+y2)/2,-25,x2-x1,y2-y1,50))
edges={}
for (i,j),r in cells.items():
    for orient,axis,lo,hi,neighbor,sign in [('H',ys[j],xs[i],xs[i+1],(i,j-1),-1),('H',ys[j+1],xs[i],xs[i+1],(i,j+1),1),('V',xs[i],ys[j],ys[j+1],(i-1,j),-1),('V',xs[i+1],ys[j],ys[j+1],(i+1,j),1)]:
        if neighbor not in cells: edges.setdefault((orient,axis,sign,r[1]),[]).append((lo,hi))
walls=[]
for (orient,axis,sign,group),intervals in edges.items():
    intervals.sort(); merged=[]
    for lo,hi in intervals:
        if merged and merged[-1][1]==lo: merged[-1]=(merged[-1][0],hi)
        else: merged.append((lo,hi))
    for lo,hi in merged:
        if orient=='H': x,y,dx,dy=(lo+hi)/2,axis+sign*15,hi-lo,30
        else: x,y,dx,dy=axis+sign*15,(lo+hi)/2,30,hi-lo
        walls.append((group,x,y,dx,dy))
# Reuse every original box actor, subdividing long walls when necessary.
# This preserves the user's lighting and avoids deleting any actors.
while len(rects)+len(walls)<len(pool):
    k=max(range(len(walls)),key=lambda n:max(walls[n][3:]))
    g,x,y,dx,dy=walls.pop(k)
    if dx>dy: walls.extend([(g,x-dx/4,y,dx/2,dy),(g,x+dx/4,y,dx/2,dy)])
    else: walls.extend([(g,x,y-dy/4,dx,dy/2),(g,x,y+dy/4,dx,dy/2)])
for k,(g,x,y,dx,dy) in enumerate(walls):
    specs.append(('Wall_%s_%03d'%(g,k+1),g if g!='Corridors' else 'Corridors',x,y,200,dx,dy,400))
placed=[]
with unreal.ScopedEditorTransaction('Match underground city to reference at playable scale'):
    for k,(label,folder,x,y,z,dx,dy,dz) in enumerate(specs):
        a=pool[k] if k<len(pool) else actors.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector())
        a.modify()
        a.set_actor_label(label)
        a.set_folder_path('Underground_City/'+folder)
        a.set_actor_location_and_rotation(unreal.Vector(x,y,z),unreal.Rotator(),False,False)
        a.set_actor_scale3d(unreal.Vector(dx/100,dy/100,dz/100))
        a.static_mesh_component.set_static_mesh(box)
        a.static_mesh_component.set_editor_property('override_materials',[])
        a.static_mesh_component.set_collision_profile_name('BlockAll')
        a.static_mesh_component.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS)
        placed.append(a)
    starts=[a for a in actors.get_all_level_actors() if isinstance(a,unreal.PlayerStart)]
    start=starts[0] if starts else actors.spawn_actor_from_class(unreal.PlayerStart,unreal.Vector(-1500,-6000,110))
    start.set_actor_location(unreal.Vector(-1500,-6000,110),False,False)
    start.set_actor_label('PlayerStart_Upper_Main')
    start.set_folder_path('Underground_City/Gameplay')
    start.set_actor_rotation(unreal.Rotator(0,90,0),False)
actors.set_selected_level_actors([])
unreal.EditorLevelLibrary.set_level_viewport_camera_info(unreal.Vector(-100,60,11900),unreal.Rotator(-90,-90,0))
assert ls.save_current_level()
assert all(a.static_mesh_component.get_num_materials()==0 for a in placed)
unreal.log('UC_REFERENCE_COMPLETE '+json.dumps({'boxes':len(placed),'floor_slabs':len(rects),'walls':len(walls),'connected':True,'wall_height_cm':400,'minimum_corridor_cm':360,'extent_cm':[6540,14280],'simple_collision':True,'backup':backup}))
