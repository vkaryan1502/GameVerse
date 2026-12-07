import unreal,json
s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);m=unreal.load_asset('/Game/Maps/Underground_City_Geometry/M_Facility_Localized_Grime_Decal');ml=unreal.MaterialEditingLibrary;ml.delete_all_material_expressions(m)
for cls,prop,val in [(unreal.MaterialExpressionConstant3Vector,unreal.MaterialProperty.MP_BASE_COLOR,unreal.LinearColor(.045,.05,.035,1)),(unreal.MaterialExpressionConstant,unreal.MaterialProperty.MP_OPACITY,.18),(unreal.MaterialExpressionConstant,unreal.MaterialProperty.MP_ROUGHNESS,.9)]:
 node=ml.create_material_expression(m,cls,-200,0);node.set_editor_property('constant' if cls==unreal.MaterialExpressionConstant3Vector else 'r',val);assert ml.connect_material_property(node,'',prop)
assert not list(ml.recompile_material(m));unreal.EditorAssetLibrary.save_loaded_asset(m);mesh=unreal.load_asset('/Game/StarterContent/Shapes/Shape_Cylinder')
for a in s.get_all_level_actors():
 if a.get_actor_label().startswith('P9_Wear_'):
  c=a.static_mesh_component;c.set_static_mesh(mesh);sc=a.get_actor_scale3d();sc.z=.0001;a.set_actor_scale3d(sc)
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
