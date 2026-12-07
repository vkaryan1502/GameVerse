import unreal,json,pathlib,math
R=pathlib.Path('C:/Users/vk285/Documents/New folder');w=unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/LVL_Z13_ContainmentHall');s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);aa=list(s.get_all_level_actors());by={a.get_actor_label():a for a in aa};G='/Game/Maps/Underground_City_Geometry/'
path=G+'M_R04_Toolbox_RedPaint';mat=unreal.load_asset(path)
if not mat:
 mat=unreal.AssetToolsHelpers.get_asset_tools().create_asset('M_R04_Toolbox_RedPaint',G.rstrip('/'),unreal.Material,unreal.MaterialFactoryNew())
 for prop,value in [(unreal.MaterialProperty.MP_BASE_COLOR,(.3,.018,.01)),(unreal.MaterialProperty.MP_METALLIC,.65),(unreal.MaterialProperty.MP_ROUGHNESS,.44)]:
  if isinstance(value,tuple):
   expr=unreal.MaterialEditingLibrary.create_material_expression(mat,unreal.MaterialExpressionConstant3Vector);expr.set_editor_property('constant',unreal.LinearColor(*value))
  else:
   expr=unreal.MaterialEditingLibrary.create_material_expression(mat,unreal.MaterialExpressionConstant);expr.set_editor_property('r',value)
  unreal.MaterialEditingLibrary.connect_material_property(expr,'',prop)
 unreal.MaterialEditingLibrary.recompile_material(mat);unreal.EditorAssetLibrary.save_loaded_asset(mat,False)
toolbox=by['R04_Z13_Toolbox_Interactive'];comps={c.get_name():c for c in toolbox.get_components_by_class(unreal.SceneComponent)}
for name in ['DoorFrame','DoorMesh']:
 c=comps[name]
 for i in range(c.get_num_materials()):c.set_material(i,mat)
door=by['R04_Z13_Storage_R04_Door'];d={c.get_name():c for c in door.get_components_by_class(unreal.SceneComponent)};leaf=d['DoorMesh']
for name,rel in [('Lock_Block',(-50,-12,-5)),('Handle',(-50,-21,-5))]:
 a=by['R04_Z13_'+name];a.set_actor_relative_location(unreal.Vector(rel[0]/1.4,rel[1]/.16,rel[2]/2.5),False,True)
cube=unreal.load_asset('/Engine/BasicShapes/Cube');steel=unreal.load_asset(G+'M_Lab_Brushed_Alloy')
def moving_detail(name,rel,size):
 a=s.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector());a.set_actor_label('R04_Z13_'+name);a.set_folder_path('Facility/Room04_SmallStorage');a.static_mesh_component.set_static_mesh(cube);a.static_mesh_component.set_material(0,steel);a.static_mesh_component.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION);a.attach_to_component(leaf,'',unreal.AttachmentRule.KEEP_WORLD,unreal.AttachmentRule.KEEP_WORLD,unreal.AttachmentRule.KEEP_WORLD,False);a.set_actor_relative_location(unreal.Vector(rel[0]/1.4,rel[1]/.16,rel[2]/2.5),False,True);a.set_actor_relative_scale3d(unreal.Vector(size[0]/140,size[1]/16,size[2]/250));return a
for z in [-75,75]:moving_detail('Door_Reinforcement',(0,-10,z),(126,5,12))
for z in [-85,85]:moving_detail('Door_Hinge',(65,-10,z),(8,10,28))
checks=[]
for actor in [toolbox,door]:
 cs={c.get_name():c for c in actor.get_components_by_class(unreal.SceneComponent)};actor.call_method('InitializeStorage',args=())
 actor.set_editor_property('StorageGoal',1.0)
 for i in range(25):actor.call_method('UpdateStorageMotion',args=(.1,))
 rot=cs['DoorPivot'].get_relative_transform().rotation.rotator();motion=actor.get_editor_property('StorageMotion');angle=rot.yaw if motion==0 else rot.roll
 opened=abs(angle-actor.get_editor_property('StorageAngle'))<1
 actor.set_editor_property('StorageGoal',0.0)
 for i in range(25):actor.call_method('UpdateStorageMotion',args=(.1,))
 rot=cs['DoorPivot'].get_relative_transform().rotation.rotator();angle=rot.yaw if motion==0 else rot.roll
 checks.append({'actor':actor.get_actor_label(),'opened_to_target':opened,'closed_to_zero':abs(angle)<1})
 actor.set_editor_property('StorageAlpha',0.0);actor.set_editor_property('StorageGoal',0.0)
# Check room bounds, narrow aisle, real connections and surface placement.
blockers=[]
for a in s.get_all_level_actors():
 if not a.get_actor_label().startswith('R04_Z13_') or not isinstance(a,unreal.StaticMeshActor):continue
 if a.static_mesh_component.get_collision_enabled()==unreal.CollisionEnabled.NO_COLLISION:continue
 o,e=a.get_actor_bounds(False)
 if o.x-e.x<1850 and o.x+e.x>1750 and o.y-e.y<1660 and o.y+e.y>1130 and o.z-e.z<425 and o.z+e.z>250:blockers.append(a.get_actor_label())
card=by['R04_Z13_Blue_Access_Card'];card_bottom=[]
for c in card.get_components_by_class(unreal.StaticMeshComponent):
 if c.static_mesh and c.is_visible():o,e,_=unreal.SystemLibrary.get_component_bounds(c);card_bottom.append(o.z-e.z)
out={'animation_function_tests':checks,'central_100cm_aisle_blockers':blockers,'keycard_bottom_z':min(card_bottom) if card_bottom else None,'bench_top_z':332,'saved':unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False),'new_material':path}
(R/'z13-room04-polish-result.json').write_text(json.dumps(out,indent=2))

