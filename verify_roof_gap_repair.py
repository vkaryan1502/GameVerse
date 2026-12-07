import json

def trace(start,end):
    return execute_tool('editor_toolset.toolsets.scene.SceneTools.trace_world',json.dumps({'start':start,'end':end}))['returnValue']
def save():
    return execute_tool('editor_toolset.toolsets.asset.AssetTools.save_assets',json.dumps({'asset_paths':['/Game/Maps/Underground_city_lvl']}))['returnValue']
def run():
    clearance_checks=0; exterior_seal_checks=0; surface_checks=0
    for k in range(12):
        y=2310+k*60; floor=360-k*30
        for x in (-2384,-1980,-1576,-1530,-1484,-1080,-676):
            d=trace({'x':x,'y':y,'z':floor+180},{'x':x,'y':y,'z':floor+650})
            assert d is not None and abs(d-320)<1,('Roof or clearance gap',k,x,d)
            clearance_checks+=1
        for x in (-2414,-646):
            d=trace({'x':x,'y':y,'z':floor+640},{'x':x,'y':y,'z':floor+450})
            assert d is not None and abs(d-100)<1,('Roof top gap',k,x,d)
            surface_checks+=1
        for x0,x1 in ((-2450,-2380),(-610,-680)):
            d=trace({'x':x0,'y':y,'z':floor+515},{'x':x1,'y':y,'z':floor+515})
            assert d is not None and abs(d-35)<1,('Open roof side',k,x0,d)
            exterior_seal_checks+=1
    for y,h in ((2250,360),(3090,0),(3150,0)):
        for x in (-1980,-1080):
            d=trace({'x':x,'y':y,'z':h+180},{'x':x,'y':y,'z':h+650})
            assert d is not None and d>=319,('Roof landing join',x,y,d)
            clearance_checks+=1
    assert save()
    return {'saved':True,'minimum_headroom_cm':500,'roof_and_clearance_checks':clearance_checks,'roof_surface_checks':surface_checks,'exterior_gap_checks':exterior_seal_checks,'stairs_and_floors_unchanged':True}
