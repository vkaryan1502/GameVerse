import pathlib,json
R=pathlib.Path('.');d=json.loads((R/'weapon-graph-job.json').read_text());p='/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol:TryFire';s=d[p];a=s.index(' (if blocked\n');b=s.index(' (bind character',a);s=s[:a]+''' (if blocked
  (bind pawn (Utilities|Casting|CastToPawn (Variables|Default|GetWeaponOwner)))
  (Game|Damage|ApplyDamage :DamagedActor hitActor :BaseDamage (Variables|Default|GetDamage) :EventInstigator (Pawn|GetController :self pawn) :DamageCauser self))
'''+s[b:];s=s.replace(':Start muzzle :End aim',':Start muzzle :End (+ aim (* AimDirection 5.0))');d[p]=s;(R/'weapon-graph-job.json').write_text(json.dumps(d,indent=2));(R/'weapon-fire-fix.py').write_text('import json\ndef run():\n return execute_tool("editor_toolset.toolsets.blueprint.BlueprintTools.write_graph_dsl",'+repr(json.dumps({'graph':{'refPath':p},'code':s}))+')\n')
