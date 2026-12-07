import json,struct,pathlib
for name in ['game_model_of_almira','computer_table','electric_door_electric_door_key_14mb']:
 b=pathlib.Path('C:/Users/vk285/Downloads/'+name+'.glb').read_bytes();l=struct.unpack_from('<I',b,12)[0];j=json.loads(b[20:20+l]);print(name);print([(n.get('name'),n.get('mesh')) for n in j.get('nodes',[])]);print([(m.get('name'),[(p.get('material'),j['accessors'][p['attributes']['POSITION']].get('min'),j['accessors'][p['attributes']['POSITION']].get('max')) for p in m['primitives']]) for m in j.get('meshes',[])])
