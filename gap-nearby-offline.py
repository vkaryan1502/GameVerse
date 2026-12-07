import json
A=json.load(open('prop-repair-before.json'))
for a in A:
 if any(k in a['label'] for k in ['Wall','Door','Opening']) and -1600<a['position'][0]<-950 and 1700<a['position'][1]<2800:print(a['label'],a['position'],a['components'])
