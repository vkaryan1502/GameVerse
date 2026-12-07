import json,re
from pathlib import Path
base=json.load(open('hud-drop-dialog-job.json'))
polish=json.load(open('hud-final-polish-job.json'))
root='/Game/UI/WBP_Inventory.WBP_Inventory:'
job={'functions':polish['functions'],'graphs':{}}
job['functions']['Fn|Head']='/Script/Engine.KismetStringLibrary:GetSubstring'
s=base['graphs'][root+'BuildDropDialog']
extra='''(bind glyph (Game|ConstructObjectfromClass :Class "/Script/UMG.TextBlock" :self self))
 (Variables|Default|SetDropIconGlyph glyph)
 (Fn|Font :self glyph :DisplayFontSize 32)
 (bind glyphLayout (CanvasPanel|AddChildtoCanvas :self canvas :Content glyph))
 (Layout|CanvasSlot|SetPosition :self glyphLayout :InPosition (Math|Vector2D|MakeVector2D :X 38 :Y 76))
 (Layout|CanvasSlot|SetSize :self glyphLayout :InSize (Math|Vector2D|MakeVector2D :X 50 :Y 50))
'''
s=s.replace('(Variables|Default|SetDropDialogBuilt true)',extra+'\n(Variables|Default|SetDropDialogBuilt true)')
for name,handler in re.findall(r'\(Button\|Event\|BindEventtoOnClicked :self (\w+) :Delegate \(Handler\|(\w+) :self self\)\)',s):
 s=s.replace(f'(Button|Event|BindEventtoOnClicked :self {name}',f'(Variables|Default|SetQuantity{handler}Button {name})\n(Button|Event|BindEventtoOnClicked :self {name}')
job['graphs'][root+'BuildDropDialog']=s
s=polish['graphs'][root+'DropSelectedItem']
s=s.replace('(CallFunction|UpdateDropQuantity)','''(Fn|Text :self (Variables|Default|GetDropIconGlyph) :InText (Fn|Head :SourceString label :StartIndex 0 :Length 1))
 (if (Utilities|IsValidSoftObjectReference icon)
  (Widget|SetVisibility :self (Variables|Default|GetDropIcon) :InVisibility "HitTestInvisible")
  (Widget|SetVisibility :self (Variables|Default|GetDropIconGlyph) :InVisibility "Collapsed")
  (else
   (Widget|SetVisibility :self (Variables|Default|GetDropIcon) :InVisibility "Collapsed")
   (Widget|SetVisibility :self (Variables|Default|GetDropIconGlyph) :InVisibility "HitTestInvisible")))
 (Widget|SetIsEnabled :self (Variables|Default|GetQuantityDropFiveButton) :bInIsEnabled (>= count 5))
 (Widget|SetIsEnabled :self (Variables|Default|GetQuantityDropTwoButton) :bInIsEnabled (>= count 2))
 (CallFunction|UpdateDropQuantity)''')
job['graphs'][root+'DropSelectedItem']=s
Path('hud-dialog-icon-job.json').write_text(json.dumps(job,indent=2))
writer=Path('apply_inventory_editor.py').read_text().replace('inventory-editor-job.json','hud-dialog-icon-job.json').replace('inventory-editor-result.json','hud-dialog-icon-result.json')
Path('apply-hud-dialog-icon-editor.py').write_text(writer)
