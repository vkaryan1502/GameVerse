import json
from pathlib import Path
p='/Game/Blueprints/Characters/BP_Player.BP_Player:InitializeInventorySystems'
s=json.load(open('hud-survival-job.json'))['graphs'][p]
s=s[:-1]+'\n (Development|ExecuteConsoleCommand :Command "py \\\"C:/Users/vk285/Documents/New folder/apply-hud-dialog-icon-editor.py\\\"")\n (Utilities|Time|SetTimerbyFunctionName :Object self :FunctionName "RunHUDDialogPreview" :Time 0.5 :bLooping false))'
Path('prepare-final-hud-preview.py').write_text(Path('prepare-final-hud-preview.template').read_text().replace('INITIALIZE_CODE',repr(s)))
