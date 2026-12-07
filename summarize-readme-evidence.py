import json
from pathlib import Path
for name in ['comfortable-stair-result.json','equal-stair-result.json','roof-light-result.json','wall-height-result.json','second-stair-alignment-result.json','stepped-roof-repair-result.json','elevation-result.json']:
 d=json.load(open(name));print(name, {k:(len(v) if isinstance(v,list) else v) for k,v in d.items() if not isinstance(v,dict)})
p=Path('C:/Users/vk285/Documents/Shadow_Escape/Content')
print('asset_counts', {x.name:sum(1 for f in x.rglob('*.uasset')) for x in p.iterdir() if x.is_dir() and not x.name.startswith('__')})
