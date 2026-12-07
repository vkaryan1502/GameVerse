import json,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder/');M=json.load(open(R/'free-model-import-manifest.json'));catalog=json.load(open(R/'FreeAsset_Upgrade_Source/polyhaven-models.json'));P=json.load(open(R/'prop-upgrade-plan.json'))['plans'];count={}
for p in P:count[p['model']]=count.get(p['model'],0)+1
lines=['# Free environment asset sources','','Downloaded through the Poly Haven public API (Powered by Poly Haven). These are offline, self-hosted assets; the game does not call the API.','','All listed assets are CC0. Source licence: https://polyhaven.com/license','','The models were prepared with embedded-script execution disabled. Mesh parts were combined for Unreal; doors, lids and drawers were separated where needed. Textures use 1K PBR maps, with normal-map conventions adjusted for Unreal.','', '| Model | Author | Source | Placed assemblies |','|---|---|---|---:|']
for m in M:
 a=catalog[m['id']];authors=', '.join(a.get('authors',{}));lines.append(f"| {a['name']} | {authors} | [Poly Haven]({m['source']}) | {count.get(m['id'],0)} |")
(R/'Free_Environment_Asset_Sources.md').write_text('\n'.join(lines),encoding='utf-8')
