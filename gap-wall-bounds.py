import json
A=json.load(open('prop-repair-before.json'))
for a in A:
 if a['label'].startswith('Wall') and a['components']:
  c=a['components'][0]
  if c['min'][0]<-1300 and c['max'][0]>-1600 and c['min'][1]<2340 and c['max'][1]>2250:print(a['label'],a['path'],c['min'],c['max'])
