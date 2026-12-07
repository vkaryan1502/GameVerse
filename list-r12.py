import json
A=json.load(open('prop-repair-before.json'))
for a in A:
 if a['label'].startswith('R12') and any(k in a['label'] for k in ['Cart','Monitor','Vial','Procedure']):print(a['label'],a['position'],[(c['min'],c['max']) for c in a['components']])
