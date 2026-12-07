import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
 r['doors']=[]
 for a in s.get_all_level_actors():
  if a.get_actor_label().startswith('Facility_Door_'):
   d={'label':a.get_actor_label(),'components':[]}
   for c in a.get_components_by_class(unreal.SceneComponent):
    d['components'].append({'name':c.get_name(),'rotation':str(c.get_editor_property('relative_rotation')),'world':str(c.get_world_transform())})
    if c.get_name()=='DoorPivot':c.set_relative_rotation(unreal.Rotator(),False,False)
   r['doors'].append(d)
except Exception:r['error']=traceback.format_exc()
open(R+'phase2-door-rotations.json','w').write(json.dumps(r,indent=2))
