import json,re
A=json.load(open('storage-upgrade-before.json'))
for a in A:
 n=a['label']
 if n.startswith('R') and re.search(r'(Worktop|Bench_Top|_Table_Top|Shelf|Shelv|Bookcase|_Tank|_Drum|Generator|Tool_|Wrench|_Cart|_Sink|Toilet|_Bed|_Bunk|_Mop)',n) and not any(k in n for k in ['Ref_','Vent','Rivet','Flange','Lower_Rail','Upper_Rail','Crossbar','Gauge','Display','Status','Screen','Drawer_','Data_']):print(n)
