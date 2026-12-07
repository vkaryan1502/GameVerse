import json,pathlib,unreal as u
root=pathlib.Path('C:/Users/vk285/Documents/New folder')
levels=u.get_editor_subsystem(u.LevelEditorSubsystem)
assert levels.load_level('/Game/ResearchFacility/Maps/LVL_ResearchFacility')
sub=u.get_editor_subsystem(u.EditorActorSubsystem)
aa=sub.get_all_level_actors()
by={a.get_actor_label():a for a in aa}
report={'walls_rotated':0,'glass_slots':0,'roofs_grouped':0}
for a in aa:
 label=a.get_actor_label()
 if label.lower().endswith((' roof',' upper bulkhead')) or label.lower().startswith(('ceiling panel','connector ceiling','overhead crossbeam','ceiling luminaire','connector luminaire','overhead ventilation')) or 'overhead fixture' in label:
  a.set_folder_path('B2 Overhead Geometry')
  report['roofs_grouped']+=1
 if not isinstance(a,u.StaticMeshActor):continue
 c=a.static_mesh_component
 mesh=c.get_editor_property('static_mesh')
 if not mesh or mesh.get_name()!='Wall_400x400' or not str(a.get_folder_path()).startswith(('B2 Layout/','Biogen Environment/')):continue
 o,e=a.get_actor_bounds(False)
 if e.y<e.x*2 or e.x>25:continue
 source=mesh.get_bounds().box_extent
 a.set_actor_rotation(u.Rotator(yaw=90),False)
 a.set_actor_scale3d(u.Vector(e.y/source.x,e.x/source.y,e.z/source.z))
 new,_=a.get_actor_bounds(False)
 a.set_actor_location(a.get_actor_location()+o-new,False,False)
 report['walls_rotated']+=1
for label,a in by.items():
 if label.startswith('Staff locker bank'):
  o,_=a.get_actor_bounds(False)
  a.set_actor_rotation(u.Rotator(yaw=180),False)
  new,_=a.get_actor_bounds(False)
  a.set_actor_location(a.get_actor_location()+o-new,False,False)
glass=u.load_asset('/Game/StarterContent/Materials/M_Glass')
for label,a in by.items():
 if label=='Central specimen containment installation' or 'observation enclosure' in label or label.startswith('Decontamination shower'):
  c=a.static_mesh_component
  for i in range(c.get_num_materials()):
   m=c.get_material(i)
   if m and ('glass' in m.get_name().lower() or 'glaz' in m.get_name().lower()):
    c.set_material(i,glass)
    report['glass_slots']+=1
a=sub.spawn_actor_from_class(u.PointLight,u.Vector(-1510,8110,545))
a.set_actor_label('Core containment blue instrumentation')
a.set_folder_path('Biogen Environment/12')
c=a.point_light_component
c.set_editor_property('mobility',u.ComponentMobility.MOVABLE)
c.set_editor_property('cast_shadows',False)
c.set_attenuation_radius(375)
c.set_intensity(1450)
c.set_light_color(u.LinearColor(.08,.52,1,1))
asset=u.load_asset('/Game/StarterContent/Props/SM_GlassWindow')
a=sub.spawn_actor_from_class(u.StaticMeshActor,u.Vector(447,541,0),u.Rotator(yaw=90))
a.set_actor_label('Reception security glazed partition')
a.set_folder_path('Biogen Environment/02')
a.static_mesh_component.set_static_mesh(asset)
e=asset.get_bounds().box_extent
a.set_actor_scale3d(u.Vector(128/e.x,6/e.y,122/e.z))
p,e=a.get_actor_bounds(False)
a.set_actor_location(a.get_actor_location()+u.Vector(447-p.x,541-p.y,e.z-p.z),False,False)
assert levels.save_current_level()
(root/'Biogen_Master_Polish.json').write_text(json.dumps(report,indent=2))
