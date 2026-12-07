import json

def find_all():
    return execute_tool('editor_toolset.toolsets.scene.SceneTools.get_actors_in_folder',json.dumps({'folder_path':'Underground_City','recursive':True}))['returnValue']
def label(a):
    return execute_tool('editor_toolset.toolsets.actor.ActorTools.get_label',json.dumps({'actor':a}))['returnValue']
def move(a,x):
    return execute_tool('editor_toolset.toolsets.actor.ActorTools.set_actor_transform',json.dumps({'actor':a,'xform':x}))['returnValue']
def rename(a,name):
    return execute_tool('editor_toolset.toolsets.actor.ActorTools.set_label',json.dumps({'actor':a,'label':name}))['returnValue']
def folder(a,path):
    return execute_tool('editor_toolset.toolsets.scene.SceneTools.set_actor_folder',json.dumps({'actor':a,'folder_path':path}))
def spawn(name,x):
    return execute_tool('editor_toolset.toolsets.scene.SceneTools.add_to_scene_from_asset',json.dumps({'asset_path':'/Game/Maps/Underground_City_Geometry/SM_Playable_Modeling_Box','name':name,'xform':x,'snap_to_ground':False}))['returnValue']
def save():
    return execute_tool('editor_toolset.toolsets.asset.AssetTools.save_assets',json.dumps({'asset_paths':['/Game/Maps/Underground_city_lvl']}))['returnValue']
def camera():
    return execute_tool('EditorToolset.EditorAppToolset.SetCameraTransform',json.dumps({'transform':{'location':{'x':-90,'y':-4500,'z':11200},'rotation':{'pitch':-68,'yaw':90,'roll':0},'scale':{'x':1,'y':1,'z':1}}}))
def run():
    data=PLAN_DATA
    pairs=[(label(a),a) for a in find_all()]
    boxes=[a for name,a in sorted(pairs,key=lambda p:p[0]) if name.startswith(('Floor_','Wall_','Stair_'))]
    assert len(boxes)<=len(data['specs']),len(boxes)
    placed=[]
    for k,(name,f,x,y,z,dx,dy,dz) in enumerate(data['specs']):
        t={'location':{'x':x,'y':y,'z':z},'rotation':{'pitch':0,'yaw':0,'roll':0},'scale':{'x':dx/100,'y':dy/100,'z':dz/100}}
        if k<len(boxes):
            a=boxes[k]
            assert move(a,t)
            rename(a,name)
        else:
            a=spawn(name,t)
            assert a,name
        folder(a,'Underground_City/'+f)
        placed.append({'name':name,'actor':a})
    start=[a for n,a in pairs if n=='PlayerStart_Upper_Main'][0]
    assert move(start,{'location':{'x':-1500,'y':-6000,'z':590},'rotation':{'pitch':0,'yaw':90,'roll':0},'scale':{'x':1,'y':1,'z':1}})
    camera()
    assert save()
    return {'saved':True,'boxes':len(placed),'stair_flights':len(data['flights']),'actors':placed,'ground_floor_z':0,'upper_main_z':480,'upper_annex_z':600}
