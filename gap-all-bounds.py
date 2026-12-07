import json
for a in json.load(open('prop-repair-before.json')):
 for c in a['components']:
  lo,hi=c['min'],c['max']
  if lo[0]<-1300 and hi[0]>-1600 and lo[1]<2340 and hi[1]>2250 and hi[2]-lo[2]>300:print(a['label'],a['path'],lo,hi)
