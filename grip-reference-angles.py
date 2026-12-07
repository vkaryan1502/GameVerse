import unreal as u,pathlib,json,math
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
w=u.EditorLevelLibrary.get_pie_worlds(False)[0]
p=u.GameplayStatics.get_player_character(w,0)
gc=u.load_class(None,'/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard_C')
g=next(a for a in u.GameplayStatics.get_all_actors_of_class(w,gc) if a.get_actor_label()=='BP_Guard9')
out={}
for a,prop in [(p,'EquippedPistol'),(g,'RangedPistol')]:
 gun=a.get_editor_property(prop)
 for pitch,roll in [(-25,0),(-34,0),(-34,20),(-34,-20),(-34,-35)]:
  gun.set_actor_relative_rotation(u.Rotator(pitch=pitch,roll=roll),False,True)
  f=gun.get_actor_forward_vector()
  y=gun.get_actor_right_vector()
  z=gun.get_actor_up_vector()
  out[f'{prop}:{pitch}:{roll}']=[round(math.degrees(math.asin(-f.z)),2),round(math.degrees(math.atan2(y.z,z.z)),2)]
 gun.set_actor_relative_rotation(u.Rotator(pitch=-34,roll=-20),False,True)
(r/'grip-reference-angles.json').write_text(json.dumps(out,indent=2))
