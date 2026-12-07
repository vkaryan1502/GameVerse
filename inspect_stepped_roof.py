import json

def find():
    return execute_tool('editor_toolset.toolsets.scene.SceneTools.find_actors',json.dumps({'name':'Ceiling_','tag':'','collision_channels':[],'bounds':{'min':{'x':-2450,'y':2260,'z':400},'max':{'x':-620,'y':3150,'z':1100},'isValid':True}}))['returnValue']
def label(a):
    return execute_tool('editor_toolset.toolsets.actor.ActorTools.get_label',json.dumps({'actor':a}))['returnValue']
def transform(a):
    return execute_tool('editor_toolset.toolsets.actor.ActorTools.get_actor_transform',json.dumps({'actor':a}))['returnValue']
def run():
    records=[]
    for a in find():
        t=transform(a); p=t['location']; s=t['scale']
        dx,dy,dz=abs(s['x'])*100,abs(s['y'])*100,abs(s['z'])*100
        assert abs(t['rotation']['pitch'])<.01 and abs(t['rotation']['yaw'])<.01 and abs(t['rotation']['roll'])<.01
        records.append({'actor':a,'name':label(a),'x1':p['x']-dx/2,'y1':p['y']-dy/2,'x2':p['x']+dx/2,'y2':p['y']+dy/2,'bottom':p['z']-dz/2,'top':p['z']+dz/2})
    return {'roof_sections':records}

