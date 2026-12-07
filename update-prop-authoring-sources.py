import json,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder');f=R/'prop-upgrade-plan.json';p=json.load(open(f))
for x in p['plans']:
 if x['model']=='tool_cart' and x['key'].startswith('R12_'):x['position'][2]=180.0
f.write_text(json.dumps(p,indent=2),encoding='utf-8')
for n in ['refine-storage-fit.py','apply-prop-upgrade.py']:
 f=R/n;s=f.read_text();s=s.replace('leaf.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)',"leaf.set_collision_profile_name('BlockAll');leaf.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS)")
 if n=='apply-prop-upgrade.py':s=s.replace("collision=not p['model'].endswith('lamp') and any(o.get_actor_enable_collision() for o in original)","collision=p['model'] in {'SchoolChair_01','tool_cart','old_bed_frame','steel_frame_shelves_01','portable_generator','Barrel_01','Barrel_02','propane_tank','plastic_crate_01'}")
 f.write_text(s,encoding='utf-8')
