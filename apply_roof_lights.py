import json

def find_all():
    return execute_tool('editor_toolset.toolsets.scene.SceneTools.get_actors_in_folder',json.dumps({'folder_path':'Underground_City','recursive':True}))['returnValue']
def label(a):
    return execute_tool('editor_toolset.toolsets.actor.ActorTools.get_label',json.dumps({'actor':a}))['returnValue']
def move(a,t):
    return execute_tool('editor_toolset.toolsets.actor.ActorTools.set_actor_transform',json.dumps({'actor':a,'xform':t}))['returnValue']
def folder(a,path):
    return execute_tool('editor_toolset.toolsets.scene.SceneTools.set_actor_folder',json.dumps({'actor':a,'folder_path':path}))
def box(name,t):
    return execute_tool('editor_toolset.toolsets.scene.SceneTools.add_to_scene_from_asset',json.dumps({'asset_path':'/Game/Maps/Underground_City_Geometry/SM_Playable_Modeling_Box','name':name,'xform':t,'snap_to_ground':False}))['returnValue']
def light(name,t):
    return execute_tool('editor_toolset.toolsets.scene.SceneTools.add_to_scene_from_class',json.dumps({'actor_type':{'refPath':'/Script/Engine.PointLight'},'name':name,'xform':t,'snap_to_ground':False}))['returnValue']
def components(a):
    return execute_tool('editor_toolset.toolsets.actor.ActorTools.get_components',json.dumps({'actor':a,'component_type':{'refPath':'/Script/Engine.PointLightComponent'}}))['returnValue']
def properties(c,values):
    return execute_tool('editor_toolset.toolsets.object.ObjectTools.set_properties',json.dumps({'instance':c,'values':json.dumps(values)}))['returnValue']
def save():
    return execute_tool('editor_toolset.toolsets.asset.AssetTools.save_assets',json.dumps({'asset_paths':['/Game/Maps/Underground_city_lvl']}))['returnValue']
def camera():
    return execute_tool('EditorToolset.EditorAppToolset.SetCameraTransform',json.dumps({'transform':{'location':{'x':-1530,'y':-6500,'z':880},'rotation':{'pitch':-5,'yaw':90,'roll':0},'scale':{'x':1,'y':1,'z':1}}}))
def run():
    data=PLAN_DATA
    existing={label(a):a for a in find_all()}
    roofs=[]; lamps=[]
    for name,x,y,z,dx,dy,dz in data['ceilings']:
        t={'location':{'x':x,'y':y,'z':z},'rotation':{'pitch':0,'yaw':0,'roll':0},'scale':{'x':dx/100,'y':dy/100,'z':dz/100}}
        a=existing.get(name)
        if a: assert move(a,t)
        else: a=box(name,t)
        assert a,name
        folder(a,'Underground_City/Ceilings')
        roofs.append({'name':name,'actor':a})
    for name,path,x,y,z,intensity,radius in data['lights']:
        t={'location':{'x':x,'y':y,'z':z},'rotation':{'pitch':0,'yaw':0,'roll':0},'scale':{'x':1,'y':1,'z':1}}
        a=existing.get(name)
        if a: assert move(a,t)
        else: a=light(name,t)
        assert a,name
        folder(a,'Underground_City/Interior_Lighting/'+path)
        cs=components(a)
        assert len(cs)==1,(name,cs)
        assert properties(cs[0],{'intensityUnits':'Lumens','intensity':intensity,'attenuationRadius':radius,'bUseTemperature':True,'temperature':4000,'mobility':'Movable','sourceRadius':15,'softSourceRadius':20,'castShadows':True,'bVisible':True,'maxDrawDistance':6000,'maxDistanceFadeRange':1000})
        lamps.append({'name':name,'actor':a,'component':cs[0],'space':path})
    camera()
    assert save()
    return {'saved':True,'ceilings':roofs,'lights':lamps,'ceiling_count':len(roofs),'light_count':len(lamps),'lit_space_groups':data['lit_space_groups'],'headroom_cm':400}
