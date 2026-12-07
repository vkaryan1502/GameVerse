import pathlib,json,traceback,unreal as u

root=pathlib.Path('C:/Users/vk285/Documents/New folder')
helpers=(root/'build-biogen-reception.py').read_text(encoding='utf-8-sig').split('\ntry:\n    build()')[0]
exec(compile(helpers,'biogen-helpers','exec'))
report={'map':level,'imports':{},'warnings':[],'placed':{}}

def assembled(name,group):
    target=f'{asset_root}/{group}/{name}'
    path=root/'BiogenSource'/name/(name+'_assembled.glb')
    assert path.is_file(),path
    meshes=[a for p in library.list_assets(target,True) if isinstance(a:=u.load_asset(p),u.StaticMesh) and '_assembled/' in p] if library.does_directory_exist(target) else []
    if not meshes:
        task=u.AssetImportTask()
        task.filename=str(path)
        task.destination_path=target
        task.automated=True
        task.save=True
        u.AssetToolsHelpers.get_asset_tools().import_asset_tasks([task])
        meshes=[a for a in task.get_objects() if isinstance(a,u.StaticMesh)]
    assert len(meshes)==1,(name,meshes)
    report['imports'][name]=meshes[0].get_path_name()
    return meshes[0]

def finish():
    assert levels.load_level(level)
    initial={a.get_actor_label():a for a in actors.get_all_level_actors()}
    assets={n:assembled(n,g) for n,g in [
        ('reception_counter','Reception'),('desktop_monitor','CCTV'),('wall_display','CCTV'),
        ('office_chair','Furniture'),('drawer_cabinet','Furniture'),('wall_clock','Props'),
        ('phone','Props'),('keyboard','Props'),('mouse','Props'),('card_reader','Security'),
        ('turnstile','Security'),('access_gate','Security'),('server_rack','CCTV'),
        ('dome_camera','CCTV'),('industrial_portal','Architecture'),('ventilation','Architecture')]}
    def replace(name,asset,group,x,y,z,size=None,yaw=0):
        if name in initial:
            assert actors.destroy_actor(initial[name]),name
        return mesh(assets[asset],name,group,x,y,z,size,yaw)
    def add(name,asset,group,x,y,z,size=None,yaw=0):
        return replace(name,asset,group,x,y,z,size,yaw)
    mpath=f'{asset_root}/Materials/M_Biogen_Surveillance'
    material=u.load_asset(mpath) if library.does_asset_exist(mpath) else None
    if not material:
        task=u.AssetImportTask()
        task.filename=str(root/'BiogenSource/Biogen_CCTV.png')
        task.destination_path=f'{asset_root}/Materials'
        task.automated=True
        task.save=True
        tools=u.AssetToolsHelpers.get_asset_tools()
        tools.import_asset_tasks([task])
        texture=next(a for a in task.get_objects() if isinstance(a,u.Texture2D))
        material=tools.create_asset('M_Biogen_Surveillance',f'{asset_root}/Materials',u.Material,u.MaterialFactoryNew())
        material.set_editor_property('shading_model',u.MaterialShadingModel.MSM_UNLIT)
        edit=u.MaterialEditingLibrary
        sample=edit.create_material_expression(material,u.MaterialExpressionTextureSample,-300,0)
        sample.set_editor_property('texture',texture)
        edit.connect_material_property(sample,'RGB',u.MaterialProperty.MP_EMISSIVE_COLOR)
        edit.recompile_material(material)
        assert library.save_loaded_asset(material,False)
    def screen(actor):
        c=actor.static_mesh_component
        for index in range(c.get_num_materials()):
            name=c.get_material(index).get_name().lower()
            if 'screen' in name or 'display_glass' in name:
                c.set_material(index,material)
                return
        report['warnings'].append('No screen slot '+actor.get_actor_label())
    replace('Visitor reception','reception_counter','Reception',-229,-330,0,(294,129,108))
    replace('Visitor reception seat','office_chair','Reception',-230,-215,0,None,180)
    for i,x in enumerate([-274,-185],1):
        screen(replace(f'Visitor reception monitor {i}','desktop_monitor','Reception',x,-319,85,(55,19,42),180))
    paperwork=initial['Visitor reception visitor paperwork']
    loc=paperwork.get_actor_location()
    paperwork.set_actor_location(loc+u.Vector(-36,-36,2),False,False)
    add('Visitor registration phone','phone','Reception',-333,-304,85,None,180)
    add('Visitor registration keyboard','keyboard','Reception',-239,-291,85,(44,14,3),180)
    add('Visitor registration mouse','mouse','Reception',-205,-291,85,(7,11,3),180)
    for letter,x in [('A',520),('B',740)]:
        prefix=f'Surveillance operator {letter}'
        replace(prefix+' seat','office_chair','CCTV',x,255,0,None,180)
        for i,dx in enumerate([-37,37],1):
            screen(replace(f'{prefix} monitor {i}','desktop_monitor','CCTV',x+dx,363,83,(55,19,42),180))
        add(prefix+' keyboard','keyboard','CCTV',x,333,83,(42,14,3),180)
        add(prefix+' mouse','mouse','CCTV',x+32,333,83,(7,11,3),180)
    for x in [405,560,715]:
        screen(replace(f'Surveillance wall display {x}','wall_display','CCTV',x,789,196,(144,22,84),180))
    for x in [-760,-620]:
        replace(f'Visitor filing {x}','drawer_cabinet','Furniture',x,766,0,(106,52,174),180)
    replace('Reception wall clock','wall_clock','Decorations',-665,797,315,(40,6,40),180)
    add('CCTV server cabinet','server_rack','CCTV',844,541,0,(63,108,204),90)
    add('South ceiling dome camera','dome_camera','CCTV',92,-677,485)
    add('Checkpoint ceiling dome camera','dome_camera','CCTV',271,523,485)
    for label in ['CCTV camera -837 -713','CCTV camera 837 710','CCTV camera 824 -664']:
        actor=initial[label]
        origin,extent=actor.get_actor_bounds(False)
        x=(-900+extent.x) if origin.x<0 else (900-extent.x)
        actor.set_actor_location(actor.get_actor_location()+u.Vector(x-origin.x,0,0),False,False)
    add('Checkpoint turnstile A','turnstile','Security',238,414,0,(91,76,115))
    add('Checkpoint turnstile B','turnstile','Security',355,414,0,(91,76,115))
    add('Checkpoint controlled access gate','access_gate','Security',296,550,0,(122,122,105))
    add('South entrance proximity reader','card_reader','Security',265,-790,112,(7,5,15),180)
    add('North entrance proximity reader','card_reader','Security',-268,795,112,(7,5,15),180)
    sign('Checkpoint lane marker','PERSONNEL CHECKPOINT',517,790,378,-90,19,(176,225,236,255))
    portal=add('South industrial biparting doors - held open','industrial_portal','Architecture',0,-813,0,(480,42,300))
    portal.static_mesh_component.set_collision_enabled(u.CollisionEnabled.NO_COLLISION)
    for side in [-1,1]:
        add(f'Overhead ventilation bend {side}','ventilation','Architecture',side*798,573,482,(86,95,17),0 if side==1 else 180)
    # Check the central circulation strip against actual world bounds. The
    # complex, open portal is separately checked in the rendered entrance view.
    clear=[]
    for actor in actors.get_all_level_actors():
        if not isinstance(actor,u.StaticMeshActor) or actor==portal:
            continue
        o,e=actor.get_actor_bounds(False)
        if o.z+e.z>3 and o.z-e.z<190 and o.x-e.x<55 and o.x+e.x>-55 and o.y+e.y>-1160 and o.y-e.y<1160:
            clear.append(actor.get_actor_label())
    report['central_clearance_obstructions']=clear
    report['actor_count']=len(actors.get_all_level_actors())
    report['saved']=levels.save_current_level()
    assert report['saved']

try:
    finish()
except Exception:
    report['error']=traceback.format_exc()
finally:
    (root/'Biogen-finish-result.json').write_text(json.dumps(report,indent=2))
