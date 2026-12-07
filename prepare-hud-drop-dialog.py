import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 bp={'refPath':'/Game/UI/WBP_Inventory.WBP_Inventory'}
 for n,t in [('DropDialogOpen','bool'),('DropQuantity','int'),('PendingDropIndex','int'),('PendingDropOwned','int'),('PendingDropID','name')]:c('add_variable',{'blueprint':bp,'name':n,'type_name':t})
 for n,t in [('DropDialog','Border'),('DropAmountText','TextBlock'),('DropOwnedText','TextBlock'),('DropNameText','TextBlock'),('DropIcon','Image')]:c('add_object_variable',{'blueprint':bp,'name':n,'object_class':{'refPath':'/Script/UMG.'+t}})
 for f in ['BuildDropDialog','CancelQuantityDrop','ConfirmQuantityDrop','UpdateDropQuantity','DropMinus','DropPlus','DropOne','DropTwo','DropFive','DropAll']:
  c('add_function_graph',{'blueprint':bp,'graph_name':f})
 c('compile_blueprint',{'blueprint':bp})
 return {'dialog_prepared':True}
