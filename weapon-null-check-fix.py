import pathlib,json
R=pathlib.Path('C:/Users/vk285/Documents/New folder');d=json.loads((R/'weapon-graph-job.json').read_text());G='/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard:'
for p in [G+'TryRangedAttack',G+'DieGuard']:
 c=d[p]
 for expression in ['(Variables|Default|GetRangedPistol)','(Variables|Default|GetCurrentWeapon)','brain']:
  c=c.replace('(== '+expression+' "None")','(not (CallFunction|IsWeaponReferenceValid :Reference '+expression+'))')
 d[p]=c
d[G+'IsWeaponReferenceValid']='''(fn IsWeaponReferenceValid (Reference)
 (Utilities|IsValid Reference (:"Is Valid" (return true)) (:"Is Not Valid" (return false))))'''
(R/'weapon-graph-job.json').write_text(json.dumps(d,indent=2))
s='import json\nB="editor_toolset.toolsets.blueprint.BlueprintTools."\ndef run():\n out={}\n';order=[G+'IsWeaponReferenceValid',G+'TryRangedAttack',G+'TakeGuardDamage',G+'DieGuard']
for p in order:s+=' out['+repr(p)+']=execute_tool(B+"write_graph_dsl",'+repr(json.dumps({'graph':{'refPath':p},'code':d[p]}))+')\n'
s+=' return out\n';(R/'weapon-guard-apply.py').write_text(s)
