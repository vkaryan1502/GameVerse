import json
from pathlib import Path
R=Path('C:/Users/vk285/Documents/New folder');a=json.load(open(R/'prop-repair-before.json'))
for x in a:
 l=x['label']
 if l.startswith('R') and any(k in l.lower() for k in ['bottle','binder','monitor','screen','medical','book','file','tube','sample','desk','console']) and x['components'] and not l.endswith(('_PH','_Interactive')) and '_Ref_' not in l:
  print(l,x['position'])
