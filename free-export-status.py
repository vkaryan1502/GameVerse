import json
M=json.load(open('free-model-export-manifest.json'))
print('EXPORTED',len(M));print('ERRORS',[(m['id'],m.get('error')) for m in M if m.get('error')]);print([(m['id'],[round(v,1) for v in m.get('dimensions_cm',[])],list(m.get('files',{}))) for m in M[:8]])
