import json

def trace(start,end):
    return execute_tool('editor_toolset.toolsets.scene.SceneTools.trace_world',json.dumps({'start':start,'end':end}))['returnValue']
def save():
    return execute_tool('editor_toolset.toolsets.asset.AssetTools.save_assets',json.dumps({'asset_paths':['/Game/Maps/Underground_city_lvl']}))['returnValue']
def run():
    data=PLAN_DATA
    vertical_checks=0; passage_checks=0
    for s in data['specs']:
        name,f,x,y,z,dx,dy,dz=s
        if not name.startswith(('Floor_','Stair_')): continue
        h=z+dz/2
        samples=[(x,y)]
        if name.startswith('Stair_'):
            # The cross-flight dimension is exactly 810 cm.
            if abs(dx-810)<.01: samples += [(x-324,y),(x+324,y)]
            else:
                assert abs(dy-810)<.01,(name,dx,dy)
                samples += [(x,y-324),(x,y+324)]
        for xx,yy in samples:
            d=trace({'x':xx,'y':yy,'z':h+200},{'x':xx,'y':yy,'z':h-500})
            assert d is not None and abs(d-200)<1,(name,xx,yy,d,h)
            vertical_checks+=1
    for flight in data['flights']:
        assert flight['run_cm']==720 and flight['width_cm']==810
        steps=[s for s in data['specs'] if s[0].startswith('Stair_'+flight['name']+'_')]
        for a,b in zip(steps,steps[1:]):
            d=trace({'x':a[2],'y':a[3],'z':a[4]+a[7]/2+100},{'x':b[2],'y':b[3],'z':b[4]+b[7]/2+100})
            assert d is None,('Blocked stair centerline',a[0],b[0],d)
            passage_checks+=1
    assert save()
    return {'saved':True,'equal_size_flights':len(data['flights']),'run_cm':720,'width_cm':810,'floor_and_tread_collision_checks':vertical_checks,'stair_centerline_checks':passage_checks,'connected':data['all_elevation_regions_connected']}
