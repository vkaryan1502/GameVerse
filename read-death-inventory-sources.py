import json
from pathlib import Path
for fn in ['inventory-editor-job.json','inventory-ui-job.json','inventory-style-job.json','hud-dialog-icon-job.json']:
 j=json.load(open(fn));print(fn)
 for k,v in j.get('graphs',{}).items():
  if k.endswith((':UseItem',':CanUseItem',':UpdateDetails')):print(k,v[:8000])
