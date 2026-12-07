from pathlib import Path
p=Path('fix-power-box-fitting.py');s=p.read_text();s=s.replace("def setp(path,v):return call(O,'set_properties',{'instance':{'refPath':path},'values':json.dumps(v)})",'''def setp(path,v):
 for key,value in v.items():
  if key in ['RelativeLocation','RelativeScale3D','RelativeRotation']:
   value='('+','.join(k.capitalize()+'='+str(x) for k,x in value.items())+')'
  call(O,'set_properties',{'instance':{'refPath':path},'values':json.dumps({key:value})})''');p.write_text(s)
