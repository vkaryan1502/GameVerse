import json
from pathlib import Path
j=json.load(open('gameplay-hud-job.json'))
p='/Game/UI/WBP_GameplayHUD.WBP_GameplayHUD:UpdateMission'
s=j['graphs'][p]
print(s)
s=s[:-1]
j['graphs'][p]=s
# Resume only the graphs not yet successfully authored.
start=list(j['graphs']).index(p)
j['graphs']={k:v for k,v in list(j['graphs'].items())[start:]}
Path('gameplay-hud-job.json').write_text(json.dumps(j,indent=2))
