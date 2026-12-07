import json
A=json.load(open('placement-before.json'))
for a in A:
 n=a['label']
 if n.startswith(('R08_Specimen','R08_Chemical','R06_Server','R15_','R16_')) and not any(k in n for k in ['Ref_','Supply','Flange','Cable','Drain','Pipe','Clamp','Wear','Rivet','Floor','Light_Fill','Grime']):
  print(n,','.join(str(round(x,1)) for x in a['min']),','.join(str(round(x,1)) for x in a['max']))
