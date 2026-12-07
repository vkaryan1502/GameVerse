import json
p=json.load(open('inventory-ui-job.json'))
p['graphs']={k:v for k,v in p['graphs'].items() if not k.endswith((':BuildInventoryUI',':InitializeInventory'))}
p['functions'].update({'Fn|IntDivide':'/Script/Engine.KismetMathLibrary:Divide_IntInt','Fn|Modulo':'/Script/Engine.KismetMathLibrary:Percent_IntInt'})
p['graphs']={k:v.replace('(/ i 3)','(Fn|IntDivide :A i :B 3)').replace('(% i 3)','(Fn|Modulo :A i :B 3)') for k,v in p['graphs'].items()}
json.dump(p,open('inventory-editor-job.json','w'),indent=2)
