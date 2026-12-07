import unreal, json

LEVEL = '/Game/Maps/Underground_city_lvl'
MESH = '/Game/Maps/Underground_City_Geometry/SM_Modeling_Box'
assert not unreal.EditorAssetLibrary.does_asset_exist(LEVEL), 'Level already exists; refusing overwrite'
mesh = unreal.DynamicMesh()
unreal.GeometryScript_Primitives.append_box(mesh, unreal.GeometryScriptPrimitiveOptions(), unreal.Transform(), 100, 100, 100, origin=unreal.GeometryScriptPrimitiveOriginMode.CENTER)
result = unreal.GeometryScript_NewAssetUtils.create_new_static_mesh_asset_from_mesh(mesh, MESH, unreal.GeometryScriptCreateNewStaticMeshAssetOptions())
box = result[0] if isinstance(result, tuple) else result
assert isinstance(box, unreal.StaticMesh), str(result)
box.set_editor_property('static_materials', [])
unreal.EditorAssetLibrary.save_loaded_asset(box)
ls = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
assert ls.new_level(LEVEL)
actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
# Plan coordinates: horizontal X, north at negative Y; dimensions in cm.
rects = []
def space(name, group, x1,y1,x2,y2):
    rects.append((name,group,x1,y1,x2,y2))
space('Upper_Main','Main_Chamber',-900,-3600,900,-1800)
space('Upper_Annex','Main_Chamber',1250,-3450,2050,-2750)
space('Annex_Link','Corridors',900,-3150,1250,-2850)
# A staircase-shaped plan keeps the whole floor at the same elevation.
space('Upper_Link_A','Corridors',-200,-1800,200,-1550)
space('Upper_Link_B','Corridors',-200,-1550,500,-1200)
space('Central_Main','Central_Hall',-1000,-1200,1100,200)
space('Central_West_Wing','Central_Hall',-1450,-950,-1000,-350)
space('Central_East_Wing','Central_Hall',1100,-700,1550,-100)
space('West_Link','Corridors',-2000,-250,-1000,100)
space('West_Middle','Left_Chambers',-3500,-600,-2000,600)
space('East_Link','Corridors',1100,-100,2100,250)
space('East_Middle','Right_Chambers',2100,-400,3550,850)
space('East_Upper_Link','Corridors',2650,-850,3000,-400)
space('East_Upper','Right_Chambers',2400,-1700,3300,-850)
space('East_Extension','Right_Chambers',3550,50,3950,600)
space('Main_Spine','Corridors',-175,200,175,3100)
space('Sleeping_Link','Corridors',-2400,1050,-175,1400)
space('Sleeping_Long','Sleeping_Quarters',-3400,1050,-2400,2800)
space('Sleeping_North_Link','Corridors',-3000,600,-2650,1050)
space('Cell_01','Sleeping_Quarters',-2150,1400,-1500,2050)
space('Cell_02','Sleeping_Quarters',-1200,1400,-550,2050)
space('Cell_Link','Corridors',-2400,2300,-175,2650)
space('Cell_03','Sleeping_Quarters',-2150,2650,-1500,3300)
space('Cell_04','Sleeping_Quarters',-1200,2650,-550,3300)
space('Bottom_West_Link','Corridors',-3000,2800,-2650,3300)
space('Bottom_West','Sleeping_Quarters',-3500,3300,-2650,4050)
space('Bottom_West_Annex_Link','Corridors',-2650,3550,-2250,3900)
space('Bottom_West_Annex','Sleeping_Quarters',-2250,3450,-1550,4150)
space('Lower_Main','Lower_Central_Complex',-800,3400,1000,4900)
space('Lower_Entry','Corridors',-175,3100,175,3400)
space('Lower_West_Link','Corridors',-1550,3750,-800,4100)
space('Lower_East_Nook','Lower_Central_Complex',1000,4100,1650,4750)
space('Lower_South_Link','Corridors',-100,4900,250,5300)
space('Lower_South_Room','Lower_Central_Complex',-500,5300,350,5950)
space('Lower_South_East_Link','Corridors',350,5500,750,5850)
space('Lower_South_East_Room','Lower_Central_Complex',750,5250,1450,5950)
space('Right_Lower_North_Link','Corridors',175,1700,2200,2050)
space('Right_Lower_North','Lower_Right_Chambers',2200,1450,3350,2400)
space('Right_Lower_South_Link','Corridors',175,2850,2400,3200)
space('Right_Lower_South','Lower_Right_Chambers',2400,2850,3600,3850)
space('East_Vertical_Link','Corridors',2750,850,3100,1450)

xs = sorted(set(v for r in rects for v in (r[2],r[4])))
ys = sorted(set(v for r in rects for v in (r[3],r[5])))
cells = {}
for i in range(len(xs)-1):
    for j in range(len(ys)-1):
        x,y=(xs[i]+xs[i+1])/2,(ys[j]+ys[j+1])/2
        owners=[r for r in rects if r[2]<x<r[4] and r[3]<y<r[5]]
        if owners: cells[i,j]=owners[0]
# Verify the complete floor footprint is a single connected component.
seen=set(); pending=[next(iter(cells))]
while pending:
    p=pending.pop()
    if p in seen: continue
    seen.add(p)
    i,j=p
    pending += [q for q in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)) if q in cells and q not in seen]
assert len(seen)==len(cells), 'Disconnected floor network'
created=[]
def block(label,folder,x,y,z,dx,dy,dz):
    a=actors.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(x,y,z))
    a.set_actor_label(label)
    a.set_folder_path('Underground_City/'+folder)
    a.static_mesh_component.set_static_mesh(box)
    a.set_actor_scale3d(unreal.Vector(dx/100,dy/100,dz/100))
    created.append(a)
    return a
# Floors are broad rectangular slabs, one per named room or corridor.
for name,group,x1,y1,x2,y2 in rects:
    folder = 'Floors' if group=='Corridors' else group
    block('Floor_'+name,folder,(x1+x2)/2,(y1+y2)/2,-20,x2-x1,y2-y1,40)
# Merge collinear exposed footprint edges, leaving every connection open.
edges={}
for (i,j),r in cells.items():
    for orient,axis,lo,hi,neighbor,sign in [('H',ys[j],xs[i],xs[i+1],(i,j-1),-1),('H',ys[j+1],xs[i],xs[i+1],(i,j+1),1),('V',xs[i],ys[j],ys[j+1],(i-1,j),-1),('V',xs[i+1],ys[j],ys[j+1],(i+1,j),1)]:
        if neighbor not in cells: edges.setdefault((orient,axis,sign,r[1]),[]).append((lo,hi))
wall_count=0
for (orient,axis,sign,group),intervals in edges.items():
    intervals.sort(); merged=[]
    for lo,hi in intervals:
        if merged and merged[-1][1]==lo: merged[-1]=(merged[-1][0],hi)
        else: merged.append((lo,hi))
    for lo,hi in merged:
        wall_count+=1
        # Outside the walkable footprint, maintaining full corridor clearance.
        x,y,dx,dy=((lo+hi)/2,axis+sign*15,hi-lo,30) if orient=='H' else (axis+sign*15,(lo+hi)/2,30,hi-lo)
        block('Wall_%s_%03d'%(group,wall_count),'Corridors' if group=='Corridors' else 'Walls',x,y,200,dx,dy,400)
unreal.EditorLevelLibrary.set_level_viewport_camera_info(unreal.Vector(225,1175,11500),unreal.Rotator(-90,-90,0))
unreal.SystemLibrary.execute_console_command(actors.get_all_level_actors()[0], 'viewmode unlit')
assert ls.save_current_level()
assert all(a.static_mesh_component.get_num_materials()==0 for a in created)
unreal.log('UC_COMPLETE '+json.dumps({'level':LEVEL,'rooms_and_corridors':len(rects),'walls':wall_count,'actors':len(created),'connected':True,'materials':0}))
