import json
for a in json.load(open('free-model-inspection.json')):print(a['id'],[o['name'] for o in a.get('objects',[]) if o['type']=='MESH'])
