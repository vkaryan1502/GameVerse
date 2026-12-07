import json,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder');d=json.loads((R/'weapon-graph-job.json').read_text());p='/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory:ConsumeAmmunition';c=d[p]
c=c.replace('(bind take (Math|Integer|Min(Integer) quantity (- (Variables|Default|GetAmmoConsumeRequest) (Variables|Default|GetAmmoConsumedThisCall))))','(Variables|Default|SetAmmoConsumeTake (Math|Integer|Min(Integer) quantity (- (Variables|Default|GetAmmoConsumeRequest) (Variables|Default|GetAmmoConsumedThisCall))))\n   (bind take (Variables|Default|GetAmmoConsumeTake))')
d[p]=c;(R/'weapon-graph-job.json').write_text(json.dumps(d,indent=2))
script='import json\ndef run():\n return execute_tool("editor_toolset.toolsets.blueprint.BlueprintTools.write_graph_dsl",'+repr(json.dumps({'graph':{'refPath':p},'code':c}))+')\n';(R/'weapon-ammo-apply.py').write_text(script)
