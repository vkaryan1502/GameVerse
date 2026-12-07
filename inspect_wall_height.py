import json

def find(name):
    return execute_tool('editor_toolset.toolsets.scene.SceneTools.find_actors',json.dumps({'name':name,'tag':'','collision_channels':[]}))['returnValue']
def label(a):
    return execute_tool('editor_toolset.toolsets.actor.ActorTools.get_label',json.dumps({'actor':a}))['returnValue']
def transform(a):
    return execute_tool('editor_toolset.toolsets.actor.ActorTools.get_actor_transform',json.dumps({'actor':a}))['returnValue']
def run():
    groups={}; heights={}
    for prefix in ('Wall_','Ceiling_','Light_'):
        group=[]
        for a in find(prefix):
            name=label(a)
            if not name.startswith(prefix): continue
            t=transform(a)
            if prefix=='Wall_':
                if abs(t['rotation']['pitch'])>.01 or abs(t['rotation']['roll'])>.01: continue
                h=round(abs(t['scale']['z'])*100,2)
                heights[str(h)]=heights.get(str(h),0)+1
            group.append({'name':name,'actor':a,'transform':t})
        groups[prefix]=group
    return {'groups':groups,'wall_heights_cm':heights,'wall_count':len(groups['Wall_']),'ceiling_count':len(groups['Ceiling_']),'light_count':len(groups['Light_'])}
