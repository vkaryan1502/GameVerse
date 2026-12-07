import json
A=json.load(open('prop-repair-before.json'))
for a in A:
 if a['label'].startswith('R09') and '_Ref_' not in a['label'] and a['components']:print(a['label'],a['position'])
