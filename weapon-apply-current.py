import json,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder');d=json.loads((R/'weapon-graph-job.json').read_text())
for p,c in d.items():
 c=c.replace('Actor|SetActorEnableCollision','Collision|SetActorEnableCollision').replace('(CallFunction|TryEquip Interactor)','(CallFunction|TryEquip :Interactor Interactor)').replace('|GetbPlayerDetected','Variables|Default|GetPlayerDetected').replace('|SetbPlayerDetected','Variables|Default|SetPlayerDetected').replace('Utilities|Equal(Object)','==').replace(' None)',' "None")')
 d[p]=c
(R/'weapon-graph-job.json').write_text(json.dumps(d,indent=2))
s='import json\nB="editor_toolset.toolsets.blueprint.BlueprintTools."\ndef run():\n out={}\n';start=False
for p,c in d.items():
 if p.endswith(':TryFire'):start=True
 if start:s+=' out['+repr(p)+']=execute_tool(B+"write_graph_dsl",'+repr(json.dumps({'graph':{'refPath':p},'code':c}))+')\n'
s+=' return out\n';(R/'weapon-apply-remaining.py').write_text(s)
