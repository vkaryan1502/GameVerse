import json,runpy
runpy.run_path('prepare_ui_job.py')
p=json.load(open('inventory-ui-job.json'))
inv='/Game/UI/WBP_Inventory.WBP_Inventory'
slot='/Game/UI/WBP_InventorySlot.WBP_InventorySlot'
build=p['graphs'][inv+':BuildInventoryUI']
color='(Utilities|Struct|MakeLinearColor :R 0.12 :G 0.22 :B 0.32 :A 1.0)'
for name in ['useButton','dropButton','closeButton']:
 needle='(bind '+name+' (Game|ConstructObjectfromClass :Class "/Script/UMG.Button" :self self))'
 assert needle in build
 build=build.replace(needle,needle+'\n(Fn|ButtonColor :self '+name+' :InBackgroundColor '+color+')')
s=p['graphs'][slot+':InitializeSlot']
s=s.replace('(Widget|SetVisibility :self icon :InVisibility "HitTestInvisible")','''(Widget|SetVisibility :self icon :InVisibility "Collapsed")
 (if (Utilities|IsValidSoftObjectReference texture)
  (Widget|SetVisibility :self icon :InVisibility "HitTestInvisible")
  (else
   (bind glyph (Game|ConstructObjectfromClass :Class "/Script/UMG.TextBlock" :self self))
   (Fn|Text :self glyph :InText (Fn|Head :SourceString label :StartIndex 0 :Length 1))
   (Fn|Font :self glyph :DisplayFontSize 26.0)
   (bind glyphLayout (CanvasPanel|AddChildtoCanvas :self main :Content glyph))
   (Layout|CanvasSlot|SetPosition :self glyphLayout :InPosition (Math|Vector2D|MakeVector2D :X 15.0 :Y 65.0))
   (Layout|CanvasSlot|SetSize :self glyphLayout :InSize (Math|Vector2D|MakeVector2D :X 45.0 :Y 38.0))))''')
needle='(bind slotButton (Game|ConstructObjectfromClass :Class "/Script/UMG.Button" :self self))'
s=s.replace(needle,needle+'\n(Fn|ButtonColor :self slotButton :InBackgroundColor '+color+')')
s=s.replace('(Fn|Font :self slotName :DisplayFontSize 18)','(Fn|Font :self slotName :DisplayFontSize 18)\n(Fn|Wrap :self slotName :InAutoTextWrap true)')
p['functions']['Fn|Head']='/Script/Engine.KismetStringLibrary:GetSubstring'
# Preserve the verified grid implementation, including integer row/column arithmetic.
p['graphs']={inv+':BuildInventoryUI':build,slot+':InitializeSlot':s}
json.dump(p,open('inventory-style-job.json','w'),indent=2)
