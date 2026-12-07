import json
from pathlib import Path
root='/Game/UI/WBP_Inventory.WBP_Inventory:'
job={'functions':json.load(open('inventory-ui-job.json'))['functions'],'graphs':{}}
def put(f,s):job['graphs'][root+f]=s
def layout(name,parent,x,y,w,h):
 return f'''(bind {name}Layout (CanvasPanel|AddChildtoCanvas :self {parent} :Content {name}))
 (Layout|CanvasSlot|SetPosition :self {name}Layout :InPosition (Math|Vector2D|MakeVector2D :X {x} :Y {y}))
 (Layout|CanvasSlot|SetSize :self {name}Layout :InSize (Math|Vector2D|MakeVector2D :X {w} :Y {h}))'''
def text(n,label,x,y,w,h,size,var=None):
 s=f'''(bind {n} (Game|ConstructObjectfromClass :Class "/Script/UMG.TextBlock" :self self))
 (Fn|Text :self {n} :InText "{label}") (Fn|Font :self {n} :DisplayFontSize {size})
 {layout(n,'canvas',x,y,w,h)}'''
 if var:s+=f'\n(Variables|Default|Set{var} {n})'
 return s
s='''(fn BuildDropDialog ()
 (if (Variables|Default|GetDropDialogBuilt) (return))
 (bind panel (Game|ConstructObjectfromClass :Class "/Script/UMG.Border" :self self))
 (Variables|Default|SetDropDialog panel)
 (Fn|BorderColor :self panel :InBrushColor (Utilities|Struct|MakeLinearColor :R 0.025 :G 0.035 :B 0.05 :A 1.0))
 (bind canvas (Game|ConstructObjectfromClass :Class "/Script/UMG.CanvasPanel" :self self))
 (Fn|Content :self panel :Content canvas)
'''+layout('panel','(Variables|WBP_Inventory|GetCanvasPanel_142)',0,0,620,360)+'''
 (Fn|Anchors :self panelLayout :InAnchors (Utilities|Struct|MakeAnchors :Minimum (Math|Vector2D|MakeVector2D :X 0.5 :Y 0.5) :Maximum (Math|Vector2D|MakeVector2D :X 0.5 :Y 0.5)))
 (Fn|Alignment :self panelLayout :InAlignment (Math|Vector2D|MakeVector2D :X 0.5 :Y 0.5))
 (Layout|CanvasSlot|SetZOrder :self panelLayout :InZOrder 100)
'''
s+=text('title','DROP QUANTITY',30,18,540,36,25)
s+=text('itemName','Item',100,70,470,40,22,'DropNameText')
s+=text('owned','Owned',100,112,470,35,18,'DropOwnedText')
s+=text('amount','1',260,165,100,40,26,'DropAmountText')
s+='''(bind icon (Game|ConstructObjectfromClass :Class "/Script/UMG.Image" :self self))
 (Variables|Default|SetDropIcon icon)
'''+layout('icon','canvas',30,74,54,54)
for n,label,handler,x,y,w in [('minus','-','DropMinus',175,165,65),('plus','+','DropPlus',380,165,65),('one','1','DropOne',30,225,120),('two','2','DropTwo',175,225,120),('five','5','DropFive',320,225,120),('all','ALL','DropAll',465,225,120),('confirm','DROP','ConfirmQuantityDrop',95,295,190),('cancel','CANCEL','CancelQuantityDrop',335,295,190)]:
 s+=f'''(bind {n} (Game|ConstructObjectfromClass :Class "/Script/UMG.Button" :self self))
 (Fn|ButtonColor :self {n} :InBackgroundColor (Utilities|Struct|MakeLinearColor :R 0.12 :G 0.22 :B 0.32 :A 1.0))
 (bind {n}Label (Game|ConstructObjectfromClass :Class "/Script/UMG.TextBlock" :self self))
 (Fn|Text :self {n}Label :InText "{label}") (Fn|Font :self {n}Label :DisplayFontSize 20)
 (Fn|Content :self {n} :Content {n}Label)
 {layout(n,'canvas',x,y,w,42)}
 (Button|Event|BindEventtoOnClicked :self {n} :Delegate (Handler|{handler} :self self))
'''
s+='(Variables|Default|SetDropDialogBuilt true) (Widget|SetVisibility :self panel :InVisibility "Collapsed"))'
put('BuildDropDialog',s)
put('CancelQuantityDrop','''(fn CancelQuantityDrop ()
 (Variables|Default|SetDropDialogOpen false)
 (Utilities|IsValid (Variables|Default|GetDropDialog) (:"Is Valid" (Widget|SetVisibility :self (Variables|Default|GetDropDialog) :InVisibility "Collapsed"))))''')
put('UpdateDropQuantity','''(fn UpdateDropQuantity ()
 (Variables|Default|SetDropQuantity (Math|Integer|Clamp(Integer) :Value (Variables|Default|GetDropQuantity) :Min 1 :Max (Variables|Default|GetPendingDropOwned)))
 (Fn|Text :self (Variables|Default|GetDropAmountText) :InText (Fn|IntText :Value (Variables|Default|GetDropQuantity))))''')
for f,expr in [('DropMinus','(- (Variables|Default|GetDropQuantity) 1)'),('DropPlus','(+ (Variables|Default|GetDropQuantity) 1)'),('DropOne','1'),('DropTwo','2'),('DropFive','5'),('DropAll','(Variables|Default|GetPendingDropOwned)')]:
 put(f,f'(fn {f} () (Variables|Default|SetDropQuantity {expr}) (CallFunction|UpdateDropQuantity))')
put('DropSelectedItem','''(fn DropSelectedItem ()
 (bind items (Class|BPCInventory|GetInventoryItems :self (Variables|Default|GetInventoryComponent)))
 (bind index (Variables|Default|GetSelectedItemIndex))
 (if (not (Utilities|Array|IsValidIndex items index)) (return))
 (bind (id label category count stack icon consumable value description) (Utilities|Struct|BreakSTInventoryItem (Utilities|Array|Get(aref) items index)))
 (if (or (Utilities|Enum|Equal(Enum) category (Utilities|Enum|LiteralenumE_ItemType :Enum "NewEnumerator0")) (Utilities|Enum|Equal(Enum) category (Utilities|Enum|LiteralenumE_ItemType :Enum "NewEnumerator4")))
  (Fn|Text :self (Variables|Default|GetStatusText) :InText "Mission items and keycards cannot be dropped.") (return))
 (CallFunction|BuildDropDialog)
 (Variables|Default|SetPendingDropIndex index) (Variables|Default|SetPendingDropID id)
 (Variables|Default|SetPendingDropOwned count) (Variables|Default|SetDropQuantity 1)
 (Fn|Text :self (Variables|Default|GetDropNameText) :InText label)
 (Fn|Text :self (Variables|Default|GetDropOwnedText) :InText (Fn|IntText :Value count))
 (Appearance|SetBrushfromSoftTexture :self (Variables|Default|GetDropIcon) :SoftTexture icon)
 (CallFunction|UpdateDropQuantity)
 (Variables|Default|SetDropDialogOpen true)
 (Widget|SetVisibility :self (Variables|Default|GetDropDialog) :InVisibility "Visible"))''')
put('ConfirmQuantityDrop','''(fn ConfirmQuantityDrop ()
 (if (not (Variables|Default|GetDropDialogOpen)) (return))
 (CallFunction|CancelQuantityDrop)
 (bind items (Class|BPCInventory|GetInventoryItems :self (Variables|Default|GetInventoryComponent)))
 (bind index (Variables|Default|GetPendingDropIndex))
 (if (not (Utilities|Array|IsValidIndex items index)) (return))
 (bind (id label category count stack icon consumable value description) (Utilities|Struct|BreakSTInventoryItem (Utilities|Array|Get(aref) items index)))
 (if (or (not (== id (Variables|Default|GetPendingDropID))) (not (== count (Variables|Default|GetPendingDropOwned)))) (return))
 (bind success (Class|BPCInventory|DropItemQuantity :self (Variables|Default|GetInventoryComponent) :Index index :Quantity (Variables|Default|GetDropQuantity)))
 (Fn|Text :self (Variables|Default|GetStatusText) :InText (Class|BPCInventory|GetLastFailureReason :self (Variables|Default|GetInventoryComponent))))''')
flows=json.load(open('hud-integration-points.json'))
refresh=flows[root+'RefreshInventory'].replace('(fn RefreshInventory ()','(fn RefreshInventory ()\n (CallFunction|CancelQuantityDrop)')
put('RefreshInventory',refresh)
# Start from the existing authored build source to preserve struct pins and style.
style=json.load(open('inventory-style-job.json'))
build=style['graphs'][root+'BuildInventoryUI'].replace('DROP STACK','DROP...')
put('BuildInventoryUI',build)
Path('hud-drop-dialog-job.json').write_text(json.dumps(job,indent=2))
writer=Path('apply_inventory_editor.py').read_text().replace('inventory-editor-job.json','hud-drop-dialog-job.json').replace('inventory-editor-result.json','hud-drop-dialog-result.json')
Path('apply-hud-drop-dialog-editor.py').write_text(writer)

