import json
def run():
 p='/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard:InitializeGuardPistol'
 code='''(fn InitializeGuardPistol ()
 (if (<= (Variables|Default|GetGuardMaxHealth) 0.0) (Variables|Default|SetGuardMaxHealth 100.0))
 (if (and (<= (Variables|Default|GetGuardHealth) 0.0) (not (Variables|Default|GetGuardIsDead))) (Variables|Default|SetGuardHealth (Variables|Default|GetGuardMaxHealth)))
 (if (<= (Variables|Default|GetRangedAttackRange) 0.0) (Variables|Default|SetRangedAttackRange 1600.0))
 (if (or (not (Variables|Default|GetUsePistol)) (Variables|Default|GetGuardIsDead)) (return))
 (bind valid (CallFunction|IsWeaponReferenceValid :Reference (Variables|Default|GetRangedPistol)))
 (if (not valid)
  (bind pistol (Game|SpawnActorfromClass :Class "/Game/Blueprints/Weapons/BP_GuardPistol.BP_GuardPistol_C" :SpawnTransform (Transformation|GetActorTransform) :CollisionHandlingOverride "AlwaysSpawn" :Owner self))
  (Variables|Default|SetRangedPistol pistol)
  (Class|BPPistol|EquipGuard :self pistol :Guard self)))'''
 return execute_tool('editor_toolset.toolsets.blueprint.BlueprintTools.write_graph_dsl',json.dumps({'graph':{'refPath':p},'code':code}))
