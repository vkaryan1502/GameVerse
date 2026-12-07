import json,re
R='C:/Users/vk285/Documents/New folder/';j=json.load(open(R+'prop-upgrade-plan.json'))
for p in j['plans']:
 if p['key']=='R04_Medical_Crate':p['dimensions']=[70,45,14]
 if p['key']=='R10_Emergency_Supply_Crate':p['dimensions']=[90,60,20]
 if re.match(r'R08_Instrument_Case_\d+_-?\d+$',p['key']):p['model']='metal_toolbox';p['dimensions']=[60,34,36];p['yaw']=-90
json.dump(j,open(R+'prop-upgrade-plan.json','w'),indent=2)
