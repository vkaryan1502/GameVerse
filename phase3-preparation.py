import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();assert w.get_name()=='Underground_city_lvl'
 r['before']=[{'path':a.get_path_name(),'label':a.get_actor_label(),'folder':str(a.get_folder_path()),'location':a.get_actor_location().to_tuple(),'rotation':[a.get_actor_rotation().pitch,a.get_actor_rotation().yaw,a.get_actor_rotation().roll],'scale':a.get_actor_scale3d().to_tuple()} for a in s.get_all_level_actors()]
 r['room_lights']=[]
 for a in s.get_all_level_actors():
  if isinstance(a,unreal.PointLight) and 'Upper_Main' in str(a.get_folder_path()):r['room_lights'].append({'label':a.get_actor_label(),'path':a.get_path_name(),'pos':a.get_actor_location().to_tuple(),'intensity':a.point_light_component.get_editor_property('intensity')})
 r['mesh_bounds']={}
 for name in ['Shapes/Shape_Cylinder','Shapes/Shape_Torus','Shapes/Shape_Pipe','Shapes/Shape_Pipe_90','Props/SM_Lamp_Ceiling','Props/SM_Lamp_Wall','Props/SM_Chair','Props/SM_Shelf']:
  m=unreal.load_asset('/Game/StarterContent/'+name);b=m.get_bounding_box();r['mesh_bounds'][name]={'min':b.min.to_tuple(),'max':b.max.to_tuple()}
 r['light_api']=unreal.RectLightComponent.set_source_width.__doc__ if hasattr(unreal.RectLightComponent,'set_source_width') else None
 r['text_api']=unreal.TextRenderComponent.set_text.__doc__
 unreal.EditorLevelLibrary.set_level_viewport_camera_info(unreal.Vector(-1530,-6800,910),unreal.Rotator(pitch=0,yaw=90,roll=0))
except Exception:r['error']=traceback.format_exc()
open(R+'phase3-preparation.json','w').write(json.dumps(r,indent=2))
