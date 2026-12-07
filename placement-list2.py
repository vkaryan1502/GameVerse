import json
A=json.load(open('placement-before.json'))
for a in A:
 n=a['label'];lo=a['min'];hi=a['max']
 if (n.startswith('Wall_') and ((lo[1]<2320 and hi[1]>2250 and lo[0]<-1400 and hi[0]>-1800) or (lo[0]<-230 and hi[0]>-1400 and lo[1]<750 and hi[1]>690))) or n.startswith(('R01_West_1_','R08_Fridge','R08_Cold')): print(n,[round(v,1) for v in lo],[round(v,1) for v in hi])
