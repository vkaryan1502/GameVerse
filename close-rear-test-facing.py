import unreal as u,pathlib
w=u.EditorLevelLibrary.get_pie_worlds(False)[0]
p=u.GameplayStatics.get_player_character(w,0)
g=u.GameplayStatics.get_all_actors_of_class(w,u.load_class(None,'/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard_C'))[0]
c=g.get_controller()
if c:
 c.clear_focus(u.AIFocusPriority.GAMEPLAY) if hasattr(u,'AIFocusPriority') else None
 c.set_control_rotation(u.Rotator(yaw=0))
g.set_editor_property('use_controller_rotation_yaw',False)
m=g.get_component_by_class(u.CharacterMovementComponent)
m.set_editor_property('orient_rotation_to_movement',False)
m.set_editor_property('use_controller_desired_rotation',False)
g.set_actor_rotation(u.Rotator(yaw=0),True)
pathlib.Path('C:/Users/vk285/Documents/New folder/close-rear-test-facing.txt').write_text(str(g.get_horizontal_dot_product_to(p)))
