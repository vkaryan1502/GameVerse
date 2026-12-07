import json,re
A=json.load(open('storage-upgrade-before.json'))
for a in A:
 n=a['label']
 if n.endswith('_Doors') or (n.startswith('R') and any(k in n for k in ['_Box','_Bin','Toolbox','Packing','Sterile','Supply','Storage']) and not any(k in n for k in ['Ref_','Shelf','Label','Marking','Tape','Data','Screen','Drawer','Cabinet','Vent','Rivet','Louvre','Patch','Bracket','Handle','Lid','Seam','Door','Valve'])):print(n)
