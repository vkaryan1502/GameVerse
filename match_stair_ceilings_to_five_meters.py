import json

def move(a,t):
    return execute_tool('editor_toolset.toolsets.actor.ActorTools.set_actor_transform',json.dumps({'actor':a,'xform':t}))['returnValue']
def save():
    return execute_tool('editor_toolset.toolsets.asset.AssetTools.save_assets',json.dumps({'asset_paths':['/Game/Maps/Underground_city_lvl']}))['returnValue']
def run():
    before=BEFORE_DATA
    roof=ROOF_DATA
    repairs=REPAIR_DATA
    prefixes=('Stair_Sleeping_Entry_','Stair_Left_Middle_South_Link_')
    sources=[dict(r) for r in roof['sources'] if not (r['name'].startswith(prefixes) and not r['name'].endswith('_13'))]
    for repair in repairs:
        for s in repair['stairs']:
            sources.append({'name':s['name'],'x1':s['x']-407,'x2':s['x']+407,'y1':s['y']-30,'y2':s['y']+30,'top':s['top']})
    for s in sources:
        if s['name']=='Floor_Left_Middle_Chamber': s['x1']-=2; s['x2']+=2
    adjusted=[]
    for item in before['groups']['Ceiling_']:
        t=item['transform']; p=t['location']; scale=t['scale']
        x1,x2=p['x']-abs(scale['x'])*50,p['x']+abs(scale['x'])*50
        y1,y2=p['y']-abs(scale['y'])*50,p['y']+abs(scale['y'])*50
        floors=[s['top'] for s in sources if min(x2,s['x2'])-max(x1,s['x1'])>.01 and min(y2,s['y2'])-max(y1,s['y1'])>.01]
        if not floors: continue
        current_underside=p['z']+100-abs(scale['z'])*50
        delta=max(0,max(floors)+500-current_underside)
        if delta>.01:
            p['z']+=100+delta
            assert move(item['actor'],t)
            adjusted.append({'name':item['name'],'raise_cm':delta})
    assert save()
    return {'saved':True,'ceiling_sections_aligned':len(adjusted),'adjustments':adjusted,'current_floor_sources':sources}
