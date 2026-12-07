import json
from pathlib import Path
s=json.load(open('hud-survival-job.json'))['graphs']['/Game/Blueprints/Characters/BP_Player.BP_Player:InitializeInventorySystems']
Path('finalize-hud-assets.py').write_text(Path('finalize-hud-assets.template').read_text().replace('INITIALIZE_CODE',repr(s)))
