import json, pathlib, traceback, unreal as u

root=pathlib.Path('C:/Users/vk285/Documents/New folder')
level='/Game/Maps/LVL_ResearchFacility'
asset_root='/Game/ResearchFacility'
actors=u.get_editor_subsystem(u.EditorActorSubsystem)
levels=u.get_editor_subsystem(u.LevelEditorSubsystem)
library=u.EditorAssetLibrary
report={'map':level,'imports':{},'placed':{},'warnings':[]}

def get(path):
    asset=u.load_asset(path)
    if not asset:
        raise RuntimeError(path)
    return asset

def starter(name):
    return get('/Game/StarterContent/'+name)

def poly(name):
    return get(f'/Game/Art/PolyHaven/{name}/SM_{name}')

def record(actor,label,group):
    actor.set_actor_label(label)
    actor.set_folder_path('02 Reception and Security/'+group)
    report['placed'][group]=report['placed'].get(group,0)+1

def mesh(asset,label,group,x,y,z,size=None,yaw=0,material=None):
    actor=actors.spawn_actor_from_class(u.StaticMeshActor,u.Vector(x,y,z),u.Rotator(yaw=yaw))
    component=actor.static_mesh_component
    component.set_static_mesh(asset)
    if size:
        extent=asset.get_bounds().box_extent
        actor.set_actor_scale3d(u.Vector(*[target/(2*actual) if target else 1 for target,actual in zip(size,(extent.x,extent.y,extent.z))]))
    center,extent=actor.get_actor_bounds(False)
    actor.set_actor_location(actor.get_actor_location()+u.Vector(x-center.x,y-center.y,z+extent.z-center.z),False,False)
    if material:
        component.set_material(0,material)
    record(actor,label,group)
    return actor

def model(name,group):
    folder=root/'BiogenSource'/name
    files=sorted(list(folder.glob('*.gltf'))+list(folder.glob('*.glb')))
    if not files:
        report['warnings'].append('Source unavailable: '+name)
        return
    dest=f'{asset_root}/{group}/{name}'
    paths=library.list_assets(dest,recursive=False) if library.does_directory_exist(dest) else []
    meshes=[a for p in paths if isinstance(a:=u.load_asset(p),u.StaticMesh)]
    if not meshes:
        task=u.AssetImportTask()
        task.filename=str(files[0])
        task.destination_path=dest
        task.automated=True
        task.save=True
        u.AssetToolsHelpers.get_asset_tools().import_asset_tasks([task])
        meshes=[a for a in task.get_objects() if isinstance(a,u.StaticMesh)]
    if not meshes:
        report['warnings'].append('No static mesh imported: '+name)
        return
    report['imports'][name]=[a.get_path_name() for a in meshes]
    return max(meshes,key=lambda a:a.get_bounds().box_extent.length())

def sign(label,value,x,y,z,yaw,size,color):
    actor=actors.spawn_actor_from_class(u.TextRenderActor,u.Vector(x,y,z),u.Rotator(yaw=yaw))
    component=actor.text_render
    component.set_text(value)
    component.set_world_size(size)
    component.set_horizontal_alignment(u.HorizTextAligment.EHTA_CENTER)
    component.set_text_render_color(u.Color(*color))
    record(actor,label,'Signage')

def light(label,x,y,z,color,intensity,radius):
    actor=actors.spawn_actor_from_class(u.PointLight,u.Vector(x,y,z))
    component=actor.point_light_component
    component.set_intensity(intensity)
    component.set_light_color(u.LinearColor(*color))
    component.set_attenuation_radius(radius)
    component.set_editor_property('source_radius',34)
    record(actor,label,'Lighting')

def build():
    assert not library.does_asset_exist(level), 'Target map already exists'
    assets={}
    for name,group in [
        ('desktop_monitor','CCTV'),('security_camera_01','CCTV'),('steel_frame_shelves_01','Security'),
        ('korean_fire_extinguisher_01','Safety'),('calathea_orbifolia_01','Reception'),
        ('industrial_coffee_table','Reception'),('modern_arm_chair_01','Furniture'),
        ('drawer_cabinet','Furniture'),('office_notepads','Props'),('wall_clock','Props'),
        ('rollershutter_door','Architecture')]:
        assets[name]=model(name,group)
    assert levels.new_level(level)
    architecture='Architecture'
    floor=starter('Architecture/Floor_400x400')
    wall=starter('Architecture/Wall_400x400')
    pillar=starter('Architecture/Pillar_50x500')
    tile=starter('Materials/M_Concrete_Tiles')
    panels=starter('Materials/M_Concrete_Panels')
    ceiling=starter('Materials/M_Concrete_Poured')
    steel=starter('Materials/M_Metal_Brushed_Nickel')
    for col,x in enumerate([-675,-225,225,675],1):
        for row,y in enumerate([-600,-200,200,600],1):
            mesh(floor,f'Floor tile {col}-{row}',architecture,x,y,-22,(450,400,22),material=tile)
            mesh(floor,f'Ceiling panel {col}-{row}',architecture,x,y,500,(450,400,22),material=ceiling)
    for side in [-1,1]:
        for row,y in enumerate([-600,-200,200,600],1):
            mesh(wall,f'Concrete side {side} bay {row}',architecture,side*915,y,0,(400,30,500),90,panels)
        for x in [-570,570]:
            mesh(wall,f'Concrete end {side} bay {x}',architecture,x,side*815,0,(660,30,500),material=panels)
        mesh(wall,f'Portal lintel {side}',architecture,0,side*815,300,(480,30,200),material=panels)
        for x in [-248,248]:
            mesh(pillar,f'Portal jamb {side} {x}',architecture,x,side*809,0,(32,46,500),material=steel)
        for y in [-650,-210,230,670]:
            mesh(pillar,f'Perimeter column {side} {y}',architecture,side*886,y,0,(28,54,500),material=steel)
    for side in [-1,1]:
        y=side*980
        mesh(floor,f'Connector floor {side}',architecture,0,y,-22,(480,360,22),material=tile)
        mesh(floor,f'Connector ceiling {side}',architecture,0,y,500,(480,360,22),material=ceiling)
        for x in [-255,255]:
            mesh(wall,f'Connector return {side} {x}',architecture,x,y,0,(360,30,500),90,panels)
    for y in [-600,-200,200,600]:
        mesh(wall,f'Overhead crossbeam {y}',architecture,0,y,472,(1800,42,28),0,steel)
    # Use the imported full office desk so its drawers and worktop remain aligned.
    desk=poly('metal_office_desk')
    chair=assets['modern_arm_chair_01'] or poly('SchoolChair_01')
    monitor=assets['desktop_monitor']
    def prop(name,label,group,x,y,z,size=None,yaw=0):
        asset=assets[name]
        if asset:
            return mesh(asset,label,group,x,y,z,size,yaw)
    def station(label,group,x,y,yaw=0):
        a=mesh(desk,label,group,x,y,0,(210,84,83),yaw)
        if monitor:
            for i,dx in enumerate([-38,38],1):
                prop('desktop_monitor',f'{label} monitor {i}',group,x+dx,y+9,83,(55,20,42),yaw)
        prop('office_notepads',label+' visitor paperwork',group,x+78,y-12,83,(25,19,3),yaw)
        mesh(chair,label+' seat',group,x,y+88,0,(57,59,82),yaw+180)
    station('Visitor reception', 'Reception', -272,-278)
    station('Surveillance operator A','CCTV',520,350)
    station('Surveillance operator B','CCTV',740,350)
    for y in [-625,-499,-373]:
        mesh(chair,f'Waiting chair {y}','Furniture',-790,y,0,(72,72,82),90)
    prop('industrial_coffee_table','Waiting area table','Furniture',-660,-510,0,(64,92,42),90)
    for x,y in [(-770,662),(795,-649)]:
        prop('calathea_orbifolia_01',f'Planter {x}','Decorations',x,y,0,(65,65,100))
    for x in [-760,-620]:
        prop('drawer_cabinet',f'Visitor filing {x}','Furniture',x,570,0,(100,55,106),180)
    prop('steel_frame_shelves_01','Security equipment rack','Security',795,682,0,(110,46,210))
    prop('korean_fire_extinguisher_01','South fire extinguisher','Safety',-292,-748,0,(29,29,63))
    prop('wall_clock','Reception wall clock','Decorations',-650,790,278,(46,8,46),180)
    for x,y,yaw in [(-837,-713,28),(837,710,208),(824,-664,145)]:
        prop('security_camera_01',f'CCTV camera {x} {y}','CCTV',x,y,405,(30,34,25),yaw)
    for x in [405,560,715]:
        prop('desktop_monitor',f'Surveillance wall display {x}','CCTV',x,768,195,(124,18,78),180)
    sign('Reception identity','BIOGEN RESEARCH LAB',-484,795,353,-90,43,(214,237,244,255))
    sign('Reception department','RECEPTION & SECURITY',-484,794,297,-90,25,(123,194,219,255))
    sign('North connector ID','CONTROLLED ACCESS  /  B2',0,790,371,-90,21,(227,240,242,255))
    sign('South connector ID','EXIT  /  MAIN ENTRANCE',0,-790,367,90,21,(174,242,205,255))
    sign('Surveillance department','SECURITY OPERATIONS',576,793,330,-90,23,(175,215,233,255))
    fixture=starter('Props/SM_Lamp_Ceiling')
    for x in [-490,0,490]:
        for y in [-490,0,490]:
            mesh(fixture,f'Ceiling luminaire {x} {y}','Lighting',x,y,455,(87,87,45))
            light(f'Neutral overhead {x} {y}',x,y,431,(0.91,0.96,1,1),1250,670)
    for y in [-925,925]:
        mesh(fixture,f'Connector luminaire {y}','Lighting',0,y,455,(85,85,45))
        light(f'Connector security light {y}',0,y,405,(1,0.32,0.22,1),450,520)
    light('Surveillance screen bounce',620,682,255,(0.23,0.65,1,1),450,410)
    light('Reception screen bounce',-270,-322,135,(0.24,0.67,1,1),120,290)
    u.get_editor_subsystem(u.UnrealEditorSubsystem).set_level_viewport_camera_info(u.Vector(0,-1010,170),u.Rotator(yaw=90))
    assert levels.save_current_level()
    report['saved']=True

try:
    build()
except Exception:
    report['error']=traceback.format_exc()
finally:
    (root/'Biogen-build-result.json').write_text(json.dumps(report,indent=2))

