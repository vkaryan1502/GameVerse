import json, time

PLAYER={'refPath':'/Game/Maps/UEDPIE_0_Underground_city_lvl.Underground_city_lvl:PersistentLevel.BP_Player_C_0'}
MOVEMENT={'refPath':PLAYER['refPath']+'.CharMoveComp'}
def input_vector(y):
    return execute_tool('editor_toolset.toolsets.object.ObjectTools.set_properties',json.dumps({'instance':PLAYER,'values':json.dumps({'ControlInputVector':{'x':0,'y':y,'z':0}})}))['returnValue']
def transform():
    return execute_tool('editor_toolset.toolsets.actor.ActorTools.get_actor_transform',json.dumps({'actor':PLAYER}))['returnValue']
def movement():
    s=execute_tool('editor_toolset.toolsets.object.ObjectTools.get_properties',json.dumps({'instance':MOVEMENT,'properties':['CurrentFloor','MovementMode','MaxStepHeight']}))['returnValue']
    return json.loads(s)
def run():
    start=transform()
    samples=[]
    end_time=time.monotonic()+5.5
    try:
        while time.monotonic()<end_time:
            assert input_vector(-1),'Movement input property could not be set'
            time.sleep(.035)
            t=transform(); m=movement()
            floor=m['CurrentFloor']
            samples.append({'y':t['location']['y'],'z':t['location']['z'],'floor_z':floor['hitResult']['impactPoint']['z'],'walkable':floor['bWalkableFloor'],'mode':m['MovementMode']})
            if t['location']['y']<-3700: break
    finally:
        input_vector(0)
    end=transform()
    heights=sorted(set(round(s['floor_z'],1) for s in samples if s['walkable']))
    rises=[samples[i]['floor_z']-samples[i-1]['floor_z'] for i in range(1,len(samples)) if samples[i]['walkable'] and samples[i-1]['walkable']]
    return {'start':start['location'],'end':end['location'],'floor_heights_seen':heights,'largest_sampled_rise':max(rises) if rises else 0,'samples':len(samples),'climbed_main_stairs':end['location']['y']<-3540 and end['location']['z']>800}
