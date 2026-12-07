import json
for a in json.load(open('prop-repair-before.json')):
 x,y,z=a['position']
 if abs(x+1660)<180 and abs(y-6200)<150 and 300<z<400:print(a['label'],a['position'])
