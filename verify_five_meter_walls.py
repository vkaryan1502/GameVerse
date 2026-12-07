import json

def transform(a):
    return execute_tool('editor_toolset.toolsets.actor.ActorTools.get_actor_transform',json.dumps({'actor':a}))['returnValue']
def trace(start,end):
    return execute_tool('editor_toolset.toolsets.scene.SceneTools.trace_world',json.dumps({'start':start,'end':end}))['returnValue']
def save():
    return execute_tool('editor_toolset.toolsets.asset.AssetTools.save_assets',json.dumps({'asset_paths':['/Game/Maps/Underground_city_lvl']}))['returnValue']
def run():
    data=RESULT_DATA
    roof=ROOF_DATA
    samples=data['walls'][::30]+[w for w in data['walls'] if w['height_cm']>500][:4]
    for w in samples:
        t=transform(w['actor']); h=abs(t['scale']['z'])*100
        assert abs(h-w['height_cm'])<.01,(w['name'],h)
        assert abs(t['location']['z']-h/2-w['base_z'])<.01,('Wall base moved',w['name'])
    clearance_checks=0; headrooms=[]
    for r in roof['sources']:
        x,y=(r['x1']+r['x2'])/2,(r['y1']+r['y2'])/2
        floor=max(s['top'] for s in roof['sources'] if s['x1']-.01<=x<=s['x2']+.01 and s['y1']-.01<=y<=s['y2']+.01)
        floor_hit=trace({'x':x,'y':y,'z':floor+180},{'x':x,'y':y,'z':floor-1000})
        assert floor_hit is not None,('No floor',r['name'])
        floor=floor+180-floor_hit
        d=trace({'x':x,'y':y,'z':floor+180},{'x':x,'y':y,'z':floor+1000})
        assert d is not None and d>=319,('Ceiling clearance',r['name'],d)
        headrooms.append(d+180)
        clearance_checks+=1
    assert save()
    return {'saved':True,'vertical_walls_updated':data['vertical_walls'],'visible_wall_height_cm':500,'sampled_wall_base_checks':len(samples),'five_meter_clearance_checks':clearance_checks,'minimum_headroom_cm':min(headrooms),'ceilings_raised':data['ceiling_slabs_raised'],'lights_raised':data['lights_raised']}
