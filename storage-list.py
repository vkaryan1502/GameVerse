import json,re,collections
A=json.load(open('storage-upgrade-before.json'));p=collections.Counter()
for a in A:
 n=a['label']
 if re.search(r'Cabinet|Locker|Crate|Case|Chest|Storage_Box|Archive_Box',n) and not any(t in n for t in ['Rivet','Flange','Ref_Wear']):print(n,[round(v,1) for v in a['location']])
for a in A:
 if a['label'].startswith('R'):
  n=a['label'][4:];p[n.split('_')[0]]+=1
print('CATEGORIES',p.most_common(70))
