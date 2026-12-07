import json

def move(a,t):
    return execute_tool('editor_toolset.toolsets.actor.ActorTools.set_actor_transform',json.dumps({'actor':a,'xform':t}))['returnValue']
def save():
    return execute_tool('editor_toolset.toolsets.asset.AssetTools.save_assets',json.dumps({'asset_paths':['/Game/Maps/Underground_city_lvl']}))['returnValue']
def run():
    data=PLAN_DATA
    unknown=[(w['name'],abs(w['transform']['scale']['z'])*100) for w in data['groups']['Wall_'] if not any(abs(abs(w['transform']['scale']['z'])*100-h)<.1 for h in (400,440,500,540))]
    assert not unknown,unknown[:12]
    changed=[]
    for w in data['groups']['Wall_']:
        t=w['transform']; old_height=abs(t['scale']['z'])*100
        base=t['location']['z']-old_height/2
        if old_height<450:
            # The repaired stair walls retain their extra 40 cm below the floor.
            new_height=old_height+100
            t['location']['z']=base+new_height/2
            t['scale']['z']=(1 if t['scale']['z']>0 else -1)*new_height/100
            assert move(w['actor'],t)
        else:
            new_height=old_height
        changed.append({'actor':w['actor'],'name':w['name'],'base_z':base,'height_cm':new_height})
    for key in ('Ceiling_','Light_'):
        for item in data['groups'][key]:
            t=item['transform']; t['location']['z']+=100
            assert move(item['actor'],t)
    assert save()
    return {'saved':True,'vertical_walls':len(changed),'walls':changed,'ceiling_slabs_raised':len(data['groups']['Ceiling_']),'lights_raised':len(data['groups']['Light_']),'clear_wall_height_cm':500,'ceiling_raise_cm':100}
