import unreal,json
p=unreal.load_asset('/Game/UI/WBP_GameplayHUD');tree=unreal.find_object(p,'WidgetTree')
r={'api':[x for x in dir(unreal) if ('Widget' in x and ('Editor' in x or 'Tree' in x))] ,'tree_methods':[x for x in dir(tree) if 'widget' in x or 'root' in x or 'construct' in x]}
for n in r['api']:
 try:r[n]=[x for x in dir(getattr(unreal,n)) if not x.startswith('_')]
 except:pass
open('C:/Users/vk285/Documents/New folder/hud-editor-probe-result.json','w').write(json.dumps(r))
