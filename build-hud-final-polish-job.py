import json,runpy
from pathlib import Path
ns=runpy.run_path('build-gameplay-hud-job.py');H=ns['H'];M=ns['M'];full=ns['job']
job={'functions':full['functions'],'graphs':{}}
s=full['graphs'][H+'UpdateInventory']
for id,fn in [('Battery','GetBatteryQuantity'),('Medkit','GetMedkitQuantity'),('Ammo','GetAmmunitionQuantity')]:
 s=s.replace(ns['qty'](id),'(Class|BPCInventory|'+fn+' :self (Variables|Default|GetInventoryReference))')
job['graphs'][H+'UpdateInventory']=s
drop=json.load(open('hud-drop-dialog-job.json'))['graphs']['/Game/UI/WBP_Inventory.WBP_Inventory:DropSelectedItem']
drop=drop.replace('(Fn|IntText :Value count)','(Fn|StringText :InString (Fn|Join :A "OWNED: " :B (Fn|IntString :InInt count)))')
job['graphs']['/Game/UI/WBP_Inventory.WBP_Inventory:DropSelectedItem']=drop
job['graphs'][M+'RecreateGameplayHUD']='''(fn RecreateGameplayHUD ()
 (Utilities|IsValid (Variables|Default|GetGameplayHUD)
  (:"Is Valid"
   (Widget|RemovefromParent :self (Variables|Default|GetGameplayHUD))
   (Variables|Default|SetGameplayHUD 0)
   (CallFunction|InitializeGameplayHUD))
  (:"Is Not Valid" (CallFunction|InitializeGameplayHUD))))'''
Path('hud-final-polish-job.json').write_text(json.dumps(job,indent=2))
writer=Path('apply_inventory_editor.py').read_text().replace('inventory-editor-job.json','hud-final-polish-job.json').replace('inventory-editor-result.json','hud-final-polish-result.json')
Path('apply-hud-final-polish-editor.py').write_text(writer)
