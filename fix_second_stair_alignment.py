import json

def move(a,t):
    return execute_tool('editor_toolset.toolsets.actor.ActorTools.set_actor_transform',json.dumps({'actor':a,'xform':t}))['returnValue']
def spawn(name,t):
    return execute_tool('editor_toolset.toolsets.scene.SceneTools.add_to_scene_from_asset',json.dumps({'asset_path':'/Game/Maps/Underground_City_Geometry/SM_Playable_Modeling_Box','name':name,'xform':t,'snap_to_ground':False}))['returnValue']
def folder(a):
    return execute_tool('editor_toolset.toolsets.scene.SceneTools.set_actor_folder',json.dumps({'actor':a,'folder_path':'Underground_City/Stairs/Left_Middle_South_Link'}))
def save():
    return execute_tool('editor_toolset.toolsets.asset.AssetTools.save_assets',json.dumps({'asset_paths':['/Game/Maps/Underground_city_lvl']}))['returnValue']
def run():
    inspection=INSPECTION_DATA
    by_name={s['name']:s['actor'] for s in inspection['stairs']}
    stairs=[]
    for k in range(12):
        name='Stair_Left_Middle_South_Link_%02d'%(k+1)
        top=360-k*30
        t={'location':{'x':-1080,'y':2310+k*60,'z':(top-60)/2},'rotation':{'pitch':0,'yaw':0,'roll':0},'scale':{'x':8.14,'y':.6,'z':(top+60)/100}}
        a=by_name.get(name)
        if a: assert move(a,t)
        else: a=spawn(name,t)
        assert a,name
        folder(a)
        stairs.append({'name':name,'actor':a,'x':-1080,'y':2310+k*60,'top':top})
    fixed_walls=[]
    for w in inspection['walls']:
        t=w['transform']; p=t['location']; s=t['scale']
        if (abs(p['x']+1500)<.1 or abs(p['x']+660)<.1) and 2280<=p['y']<=3000 and abs(s['x']-.3)<.01:
            # Keep the wall top fixed; extend its foot beneath the risers.
            t['location']['z']-=20
            t['scale']['z']+=.4
            assert move(w['actor'],t)
            fixed_walls.append(w['name'])
    assert len(fixed_walls)==24,len(fixed_walls)
    assert save()
    return {'saved':True,'stairs':stairs,'uniform_tread_cm':60,'uniform_riser_cm':30,'clear_width_cm':810,'wall_join_overlap_cm':2,'wall_bases_sealed':len(fixed_walls)}

