import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):
 r=execute_tool(B+n,json.dumps(a))
 if 'returnValue' not in r:raise RuntimeError(str(r))
 return r['returnValue']
def ref(p):return {'refPath':p}
P='/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol';G='/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard';U='/Game/Blueprints/Characters/BP_Player.BP_Player';I='/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory'
def run():
 out={'declared':[]}
 # Only assets proven missing during inspection are created.
 bp=c('create',{'folder_path':'/Game/Blueprints/Weapons','asset_name':'BP_Pistol','asset_type':ref('/Script/Engine.Actor')})
 c('set_parent',{'blueprint':bp,'parent_class':ref('/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase_C')});c('compile_blueprint',{'blueprint':bp})
 groups={P:[('Damage','float'),('FireDelay','float'),('MaximumRange','float'),('MagazineCapacity','int'),('CurrentMagazineAmmo','int'),('IsEquipped','bool'),('IsFiring','bool'),('IsReloading','bool'),('NextFireTime','float'),('ReloadDuration','float'),('InfiniteAmmo','bool'),('AttachmentSocket','name'),('AttachmentLocation','Vector'),('AttachmentRotation','Rotator'),('MuzzleOffset','Vector')],U:[],G:[('UsePistol','bool'),('GuardHealth','float'),('GuardMaxHealth','float'),('GuardIsDead','bool'),('RangedAttackRange','float')],I:[('AmmoConsumeIndex','int'),('AmmoConsumedThisCall','int'),('AmmoConsumeRequest','int')]}
 for path,items in groups.items():
  names=c('list_variables',{'blueprint':ref(path)})
  for name,t in items:
   if name not in names:c('add_variable',{'blueprint':ref(path),'name':name,'type_name':t})
   if path!=I:c('set_variable_instance_editable',{'blueprint':ref(path),'variable_name':name,'instance_editable':True})
 for path,name,cl in [(P,'WeaponOwner','/Script/Engine.Actor'),(U,'EquippedPistol',P+'_C'),(G,'RangedPistol',P+'_C')]:
  if name not in c('list_variables',{'blueprint':ref(path)}):c('add_object_variable',{'blueprint':ref(path),'name':name,'object_class':ref(cl)})
 declarations={P:{'TryEquip':[('Interactor','object','/Script/Engine.Actor',True),('Success','bool',None,False)],'EquipGuard':[('Guard','object','/Script/Engine.Actor',True)],'TryFire':[('AimOrigin','Vector',None,True),('AimDirection','Vector',None,True),('Fired','bool',None,False)],'FireFromPlayer':[('Fired','bool',None,False)],'CanWeaponAct':[('Allowed','bool',None,False)],'Reload':[],'CompleteReload':[],'StopFiring':[],'GetReserveAmmo':[('Reserve','int',None,False)]},U:{'FireEquippedPistol':[],'ReloadEquippedPistol':[]},G:{'TryRangedAttack':[('Fired','bool',None,False)],'TakeGuardDamage':[('Amount','float',None,True)],'DieGuard':[]},I:{'ConsumeAmmunition':[('Requested','int',None,True),('Consumed','int',None,False)]}}
 for path,functions in declarations.items():
  existing=c('list_graphs',{'blueprint':ref(path)})
  for name,params in functions.items():
   exists=any(g['refPath']==path+':'+name for g in existing)
   graph=c('add_function_graph',{'blueprint':ref(path),'graph_name':name})
   if not exists:
    for pname,ptype,cl,inp in params:
     args={'graph':graph,'param_name':pname,'input_param':inp}
     if ptype=='object':args['object_class']=ref(cl);c('add_object_function_param',args)
     else:args['param_type']=ptype;c('add_function_param',args)
   out['declared'].append(path+':'+name)
 for path in [P,U,G,I]:out[path]=c('compile_blueprint',{'blueprint':ref(path)})
 child=c('create',{'folder_path':'/Game/Blueprints/Weapons','asset_name':'BP_GuardPistol','asset_type':ref('/Script/Engine.Actor')});c('set_parent',{'blueprint':child,'parent_class':ref(P+'_C')});c('compile_blueprint',{'blueprint':child})
 graph=ref(P+':TryFire');out['node_types']={}
 for term in ['LineTraceByChannel','BreakHitResult','AttachActortoComponent','IsGamePaused','TransformLocation','PlayAnimation','MakeArray','SetOwner','PlayAnimMontage']:
  out['node_types'][term]=c('find_node_types',{'graph':graph,'type_id_filter':term,'context_pins':[]})
 out['break_hit_pins']=c('get_node_type_pins',{'graph':graph,'type_id':'Collision|BreakHitResult'})
 out['input_events']=c('find_nodes',{'graph':ref(U+':EventGraph'),'title':'EnhancedInput','entry_points_only':True})
 return out
