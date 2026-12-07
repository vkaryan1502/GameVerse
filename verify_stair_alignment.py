import json

def trace(start,end):
    return execute_tool('editor_toolset.toolsets.scene.SceneTools.trace_world',json.dumps({'start':start,'end':end}))['returnValue']
def save():
    return execute_tool('editor_toolset.toolsets.asset.AssetTools.save_assets',json.dumps({'asset_paths':['/Game/Maps/Underground_city_lvl']}))['returnValue']
def run():
    result=RESULT_DATA
    checks=0
    for s in result['stairs']:
        x,y,h=s['x'],s['y'],s['top']
        for xx in (-2384,-1980,-1576):
            d=trace({'x':xx,'y':y,'z':h+120},{'x':xx,'y':y,'z':h-200})
            assert d is not None and abs(d-120)<1,('Tread surface',s['name'],xx,d)
            checks+=1
        for xx in (-2445,-1515):
            d=trace({'x':x,'y':y,'z':h+15},{'x':xx,'y':y,'z':h+15})
            assert d is not None and abs(d-405)<1,('Wall seam',s['name'],xx,d)
            checks+=1
        d=trace({'x':x,'y':y,'z':h+180},{'x':x,'y':y,'z':h+650})
        assert d is not None and abs(d-220)<1,('Headroom',s['name'],d)
        checks+=1
    for y,h in ((2250,360),(3030,0)):
        d=trace({'x':-1980,'y':y,'z':h+120},{'x':-1980,'y':y,'z':h-200})
        assert d is not None and abs(d-120)<1,('Landing',y,d)
        checks+=1
    assert save()
    return {'saved':True,'alignment_and_collision_checks':checks,'aligned_treads':len(result['stairs']),'riser_cm':30,'tread_cm':60,'headroom_cm':400,'both_landings_connected':True}
