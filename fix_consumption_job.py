import json
p=json.load(open('inventory-editor-job.json'))
original=json.load(open('inventory-integration-job.json'))
usejob=json.load(open('inventory-ui-job.json'))
# Existing authored use job carries the two effect calls.
source=open('prepare_use_job.py').read()
namespace={}
exec(compile(source,'prepare_use_job.py','exec'),namespace)
u=json.load(open('inventory-editor-job.json'))
usepath='/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory:UseItem'
code=u['graphs'][usepath]
code=code.replace('(return (CallFunction|RemoveItem :Index Index :Quantity 1))','(bind removed (CallFunction|RemoveItem :Index Index :Quantity 1)) (return removed)')
droppath='/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory:DropItem'
drop=original['graphs'][droppath].replace('(return (CallFunction|RemoveItem :Index Index :Quantity count))','(bind removed (CallFunction|RemoveItem :Index Index :Quantity count)) (return removed)')
functions={**u['functions'],**original['functions']}
json.dump({'functions':functions,'graphs':{usepath:code,droppath:drop}},open('inventory-editor-job.json','w'),indent=2)
