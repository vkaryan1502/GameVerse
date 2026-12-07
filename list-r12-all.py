import json
A=json.load(open('prop-repair-before.json'))
for a in A:
 if a['label'].startswith('R12') and a['components'] and not '_Ref_' in a['label']:print(a['label'],a['position'])
