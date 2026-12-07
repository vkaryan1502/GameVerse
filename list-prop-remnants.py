import json
from pathlib import Path
R=Path('C:/Users/vk285/Documents/New folder');a=json.load(open(R/'prop-repair-before.json'))
for x in a:
 if x['label'].startswith('R10_') and x['components'] and not x['label'].endswith(('_PH','_Interactive')):
  print(x['label'],x['position'])
