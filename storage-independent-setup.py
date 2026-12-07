import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bp={'refPath':'/Game/Blueprints/Interactables/BP_InteractiveStorage.BP_InteractiveStorage'};vs=c('list_variables',{'blueprint':bp})
 for n,t in [('StorageLabel','text'),('StorageMotion','int'),('StorageAngle','float'),('StorageAlpha','float'),('StorageGoal','float')]:
  if n not in vs:c('add_variable',{'blueprint':bp,'name':n,'type_name':t})
  c('set_variable_instance_editable',{'blueprint':bp,'variable_name':n,'instance_editable':True})
 for n in ['ToggleStorage','UpdateStorageMotion','InitializeStorage']:
  g=c('add_function_graph',{'blueprint':bp,'graph_name':n})
  if n=='UpdateStorageMotion':c('add_function_param',{'graph':g,'param_name':'DeltaSeconds','param_type':'float','input_param':True})
 c('compile_blueprint',{'blueprint':bp});return {'storage_ready':True}


