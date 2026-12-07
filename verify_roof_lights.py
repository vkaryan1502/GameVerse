import json

def trace(start,end):
    return execute_tool('editor_toolset.toolsets.scene.SceneTools.trace_world',json.dumps({'start':start,'end':end}))['returnValue']
def properties(c,names):
    return json.loads(execute_tool('editor_toolset.toolsets.object.ObjectTools.get_properties',json.dumps({'instance':c,'properties':names}))['returnValue'])
def save():
    return execute_tool('editor_toolset.toolsets.asset.AssetTools.save_assets',json.dumps({'asset_paths':['/Game/Maps/Underground_city_lvl']}))['returnValue']
def run():
    data=PLAN_DATA
    result=RESULT_DATA
    covered=0
    for r in data['sources']:
        x,y=(r['x1']+r['x2'])/2,(r['y1']+r['y2'])/2
        floor=max(s['top'] for s in data['sources'] if s['x1']-.01<=x<=s['x2']+.01 and s['y1']-.01<=y<=s['y2']+.01)
        d=trace({'x':x,'y':y,'z':floor+180},{'x':x,'y':y,'z':floor+800})
        assert d is not None and abs(d-220)<1,('Ceiling missing or too low',r['name'],d)
        covered+=1
    active=0
    for l in result['lights']:
        p=properties(l['component'],['intensity','intensityUnits','bVisible','mobility','castShadows'])
        assert p['intensity']>0 and p['bVisible'] and p['mobility']=='Movable' and p['castShadows'],(l['name'],p)
        active+=1
    assert len(set(l['space'] for l in result['lights']))==data['lit_space_groups']
    assert save()
    return {'saved':True,'covered_floor_sections':covered,'ceiling_headroom_cm':400,'working_lights':active,'lit_rooms_and_corridors':data['lit_space_groups']}
