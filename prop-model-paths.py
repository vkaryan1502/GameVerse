import json
from pathlib import Path
R=Path('C:/Users/vk285/Documents/New folder');m=json.load(open(R/'free-model-import-manifest.json'));print([(r['id'],r['meshes']) for r in m if r['id'] in ['SchoolChair_01','utility_box_01']])
