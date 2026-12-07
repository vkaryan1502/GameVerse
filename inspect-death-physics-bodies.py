import unreal,json
m=unreal.load_asset('/Game/Characters/Mannequins/Rigs/PA_Mannequin')
r={'bodies':[str(b.get_editor_property('bone_name')) for b in m.get_editor_property('skeletal_body_setups')]}
open('C:/Users/vk285/Documents/New folder/death-physics-bodies.json','w').write(json.dumps(r,indent=2))
