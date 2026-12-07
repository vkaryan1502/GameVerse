import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.';O='editor_toolset.toolsets.object.ObjectTools.'
def c(n,a):return execute_tool(n,json.dumps(a)).get('returnValue')
def run():
 out={};g={'refPath':'/Game/Blueprints/Weapons/BP_Pistol.BP_Pistol:TryFire'}
 for t in ['Collision|LineTraceByChannel','Transformation|AttachActorToComponent','Animation|PlayAnimMontage','Utilities|Array|MakeArray','Components|Animation|PlayAnimation','Math|Transform|TransformLocation']:
  out[t]=c(B+'get_node_type_pins',{'graph':g,'type_id':t})
 out['ammo']=c(O+'get_properties',{'instance':c(B+'get_default_object',{'blueprint':{'refPath':'/Game/Blueprints/Items/BP_Ammo.BP_Ammo'}}),'properties':['ItemData']})
 for name,p in [('player','/Game/Animations/ABP_Player.ABP_Player'),('guard','/Game/Animations/ABP_Guard.ABP_Guard')]:
  nodes=c(B+'find_nodes',{'graph':{'refPath':p+':AnimGraph'},'title':'Slot','entry_points_only':False});out[name+'_slots']=c(B+'get_node_infos',{'nodes':nodes}) if nodes else []
 out['controller_graph']=c(B+'read_graph_dsl',{'graph':{'refPath':'/Game/ThirdPerson/Blueprints/BP_ThirdPersonPlayerController.BP_ThirdPersonPlayerController:EventGraph'}})
 return out
