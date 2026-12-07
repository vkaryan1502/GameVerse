import json
r=json.load(open('prop-repair-before.json'))
for a in r:
 if a['label'].startswith('R08') and '_Ref_' not in a['label'] and a['components']:print(a['label'],a['position'])
