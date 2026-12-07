import json
INV='/Game/UI/WBP_Inventory.WBP_Inventory'
SLOT='/Game/UI/WBP_InventorySlot.WBP_InventorySlot'
PLAYER='/Game/Blueprints/Characters/BP_Player.BP_Player'
COMP='/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory'
functions={}
for alias,cls,fn in [('Text','TextBlock','SetText'),('Font','TextBlock','SetFontSize'),('Wrap','TextBlock','SetAutoWrapText'),('Content','ContentWidget','SetContent'),('BorderColor','Border','SetBrushColor'),('ButtonColor','Button','SetBackgroundColor'),('GridWidth','UniformGridPanel','SetMinDesiredSlotWidth'),('GridHeight','UniformGridPanel','SetMinDesiredSlotHeight'),('Anchors','CanvasPanelSlot','SetAnchors'),('Alignment','CanvasPanelSlot','SetAlignment')]:functions['Fn|'+alias]='/Script/UMG.'+cls+':'+fn
functions.update({'Fn|IntText':'/Script/Engine.KismetTextLibrary:Conv_IntToText','Fn|FloatString':'/Script/Engine.KismetStringLibrary:Conv_DoubleToString','Fn|InitializeSlot':SLOT+'_C:InitializeSlot','Fn|SelectItem':INV+'_C:SelectItem','Fn|UseItem':COMP+'_C:UseItem','Fn|DropItem':COMP+'_C:DropItem','Fn|CanUseItem':COMP+'_C:CanUseItem','Fn|InitializeInventory':INV+'_C:InitializeInventory','Fn|RefreshInventory':INV+'_C:RefreshInventory','Fn|PlayerClose':PLAYER+'_C:CloseInventory'})
def get(n):return '(Variables|Default|Get'+n+')'
def setv(n,v):return '(Variables|Default|Set'+n+' '+v+')'
def vec(x,y):return '(Math|Vector2D|MakeVector2D :X '+str(x)+' :Y '+str(y)+')'
def obj(n,cls):return '(bind '+n+' (Game|ConstructObjectfromClass :Class "/Script/UMG.'+cls+'" :self self))'
def place(parent,child,x,y,w,h):
 return '\n'.join(['(bind '+child+'Layout (CanvasPanel|AddChildtoCanvas :self '+parent+' :Content '+child+'))','(Layout|CanvasSlot|SetPosition :self '+child+'Layout :InPosition '+vec(x,y)+')','(Layout|CanvasSlot|SetSize :self '+child+'Layout :InSize '+vec(w,h)+')'])
def text(n,value,x,y,w,h,size=20,parent='main',member=None):
 s=[obj(n,'TextBlock'),'(Fn|Text :self '+n+' :InText '+value+')','(Fn|Font :self '+n+' :DisplayFontSize '+str(size)+')',place(parent,n,x,y,w,h)]
 if member:s.append(setv(member,n))
 return '\n'.join(s)
def button(n,label,x,y,w,h,handler):
 return '\n'.join([obj(n,'Button'),obj(n+'Text','TextBlock'),'(Fn|Text :self '+n+'Text :InText "'+label+'")','(Fn|Font :self '+n+'Text :DisplayFontSize 18.0)','(Fn|Content :self '+n+' :Content '+n+'Text)',place('main',n,x,y,w,h),setv(n[0].upper()+n[1:],n),'(Button|Event|BindEventtoOnClicked :self '+n+' :Delegate (Handler|'+handler+' :self self))'])
color='(Utilities|Struct|MakeLinearColor :R 0.035 :G 0.055 :B 0.075 :A 0.98)'
build=['(fn BuildInventoryUI ()','(if '+get('UIBuilt')+' (return))','(Widget|Panel|ClearChildren :self (Variables|WBP_Inventory|GetCanvasPanel_142))',obj('background','Border'),'(Fn|BorderColor :self background :InBrushColor '+color+')',obj('main','CanvasPanel'),'(Fn|Content :self background :Content main)',place('(Variables|WBP_Inventory|GetCanvasPanel_142)','background',0,0,1060,620),'(Fn|Anchors :self backgroundLayout :InAnchors (Utilities|Struct|MakeAnchors :Minimum '+vec(.5,.5)+' :Maximum '+vec(.5,.5)+'))','(Fn|Alignment :self backgroundLayout :InAlignment '+vec(.5,.5)+')',text('title','"INVENTORY"',30,24,530,42,30),text('hint','"Select an item to inspect it.  I: close  |  F: flashlight"',30,76,850,32,16),text('vitals','""',580,30,320,42,18,member='VitalsText'),obj('scroll','ScrollBox'),place('main','scroll',30,120,600,450),obj('grid','UniformGridPanel'),'(Fn|GridWidth :self grid :InMinDesiredSlotWidth 180.0)','(Fn|GridHeight :self grid :InMinDesiredSlotHeight 130.0)','(Widget|Panel|AddChild :self scroll :Content grid)',setv('ItemGrid','grid'),text('name','"Select an item"',680,150,345,60,24,member='DetailName'),text('description','"Your inventory is empty."',680,215,340,100,18,member='DetailDescription'),'(Fn|Wrap :self description :InAutoTextWrap true)',text('quantity','""',680,325,340,35,18,member='DetailQuantity'),obj('icon','Image'),place('main','icon',680,100,44,44),setv('DetailIcon','icon'),text('status','""',680,460,340,110,16,member='StatusText'),'(Fn|Wrap :self status :InAutoTextWrap true)',button('useButton','USE',680,395,145,44,'UseSelectedItem'),button('dropButton','DROP STACK',845,395,175,44,'DropSelectedItem'),button('closeButton','CLOSE',920,26,100,40,'CloseInventory'),setv('UIBuilt','true'),')']
init='''(fn InitializeInventory ()
 (CallFunction|BuildInventoryUI)
 (if (not (Variables|Default|GetUIInitialized))
  (bind player (Utilities|Casting|CastToBP_Player (Player|GetOwningPlayerPawn :self self))
   (:then
    (Variables|Default|SetPlayerReference player)
    (Variables|Default|SetInventoryComponent (Class|BPPlayer|GetBPCInventory :self player))
    (Default|BindEventtoOnInventoryChanged :self (Variables|Default|GetInventoryComponent) :Delegate (Handler|RefreshInventory :self self))
    (Default|BindEventtoOnVitalsChanged :self player :Delegate (Handler|UpdateVitals :self self))
    (Variables|Default|SetUIInitialized true))
   (:CastFailed)))
 (CallFunction|RefreshInventory))'''
refresh='''(fn RefreshInventory ()
 (Variables|Default|SetSelectedItemIndex -1)
 (Widget|Panel|ClearChildren :self (Variables|Default|GetItemGrid))
 (Utilities|IsValid (Variables|Default|GetInventoryComponent)
  (:"Is Valid"
   (bind items (Class|BPCInventory|GetInventoryItems :self (Variables|Default|GetInventoryComponent)))
   (for i (range (Utilities|Array|Length items))
    (bind slot (UserInterface|CreateWidget :Class "/Game/UI/WBP_InventorySlot.WBP_InventorySlot_C" :OwningPlayer (Game|GetPlayerController 0)))
    (Fn|InitializeSlot :self slot :Index i :Data (Utilities|Array|Get(aref) items i) :Parent self)
    (Widget|AddChildtoUniformGrid :self (Variables|Default|GetItemGrid) :Content slot :InRow (/ i 3) :InColumn (% i 3)))
   (CallFunction|UpdateDetails)
   (CallFunction|UpdateVitals))
  (:"Is Not Valid")))'''
select='''(fn SelectItem (Index)
 (if (Utilities|Array|IsValidIndex (Class|BPCInventory|GetInventoryItems :self (Variables|Default|GetInventoryComponent)) Index)
  (Variables|Default|SetSelectedItemIndex Index)
  (CallFunction|UpdateDetails)))'''
details='''(fn UpdateDetails ()
 (bind index (Variables|Default|GetSelectedItemIndex))
 (bind component (Variables|Default|GetInventoryComponent))
 (Widget|SetIsEnabled :self (Variables|Default|GetUseButton) :bInIsEnabled false)
 (Widget|SetIsEnabled :self (Variables|Default|GetDropButton) :bInIsEnabled false)
 (Widget|SetVisibility :self (Variables|Default|GetDetailIcon) :InVisibility "Collapsed")
 (if (not (Utilities|Array|IsValidIndex (Class|BPCInventory|GetInventoryItems :self component) index))
  (Fn|Text :self (Variables|Default|GetDetailName) :InText "Select an item")
  (Fn|Text :self (Variables|Default|GetDetailDescription) :InText "Choose a slot to inspect its contents.")
  (Fn|Text :self (Variables|Default|GetDetailQuantity) :InText "")
  (return))
 (bind item (Utilities|Array|Get(aref) (Class|BPCInventory|GetInventoryItems :self component) index))
 (Variables|Default|SetSelectedItem item)
 (bind (id label category count stack icon consumable usevalue description) (Utilities|Struct|BreakSTInventoryItem item))
 (Fn|Text :self (Variables|Default|GetDetailName) :InText label)
 (Fn|Text :self (Variables|Default|GetDetailDescription) :InText description)
 (Fn|Text :self (Variables|Default|GetDetailQuantity) :InText (Fn|IntText :Value count))
 (Appearance|SetBrushfromSoftTexture :self (Variables|Default|GetDetailIcon) :SoftTexture icon)
 (if (Utilities|IsValidSoftObjectReference icon) (Widget|SetVisibility :self (Variables|Default|GetDetailIcon) :InVisibility "HitTestInvisible"))
 (Widget|SetIsEnabled :self (Variables|Default|GetUseButton) :bInIsEnabled (Fn|CanUseItem :self component :Index index))
 (Widget|SetIsEnabled :self (Variables|Default|GetDropButton) :bInIsEnabled (not (Utilities|Enum|Equal(Enum) category (Utilities|Enum|LiteralenumE_ItemType :Enum "NewEnumerator0"))))
 (Fn|Text :self (Variables|Default|GetStatusText) :InText "Keycards and quest items cannot be used manually. Full health or power preserves consumables."))'''
use='''(fn UseSelectedItem ()
 (bind component (Variables|Default|GetInventoryComponent))
 (bind success (Fn|UseItem :self component :Index (Variables|Default|GetSelectedItemIndex)))
 (if success
  (Fn|Text :self (Variables|Default|GetStatusText) :InText "Item used.")
  (else (Fn|Text :self (Variables|Default|GetStatusText) :InText (Class|BPCInventory|GetLastFailureReason :self component)))))'''
drop='''(fn DropSelectedItem ()
 (bind component (Variables|Default|GetInventoryComponent))
 (bind success (Fn|DropItem :self component :Index (Variables|Default|GetSelectedItemIndex)))
 (if success
  (Fn|Text :self (Variables|Default|GetStatusText) :InText "Stack dropped. Press Interact to pick it up again.")
  (else (Fn|Text :self (Variables|Default|GetStatusText) :InText (Class|BPCInventory|GetLastFailureReason :self component)))))'''
vitals='''(fn UpdateVitals ()
 (bind player (Variables|Default|GetPlayerReference))
 (bind hp (Fn|FloatString :InDouble (Class|BPPlayer|GetHealth :self player)))
 (bind power (Fn|FloatString :InDouble (Class|BPPlayer|GetFlashlightPower :self player)))
 (Fn|Text :self (Variables|Default|GetVitalsText) :InText (Utilities|String|Append :A (Utilities|String|Append :A "Health: " :B hp) :B (Utilities|String|Append :A "  |  Power: " :B power)))
 (CallFunction|UpdateDetails))'''
slot=['(fn InitializeSlot (Index Data Parent)',setv('ItemIndex','Index'),setv('ItemData','Data'),setv('ParentInventory','Parent'),'(if '+get('UIBuilt')+' (return))',obj('main','CanvasPanel'),obj('slotButton','Button'),'(Fn|Content :self slotButton :Content main)',place('(Variables|WBP_InventorySlot|GetCanvasPanel_2)','slotButton',0,0,180,120),setv('SlotButton','slotButton'),'(Button|Event|BindEventtoOnClicked :self slotButton :Delegate (Handler|SelectSlot :self self))','(bind (id label category count stack icon consumable usevalue description) (Utilities|Struct|BreakSTInventoryItem Data))',text('slotName','label',12,15,155,40,18),text('quantityLabel','(Fn|IntText :Value count)',125,80,45,30,18),obj('icon','Image'),place('main','icon',15,65,40,40),'(Appearance|SetBrushfromSoftTexture :self icon :SoftTexture icon)','(Widget|SetVisibility :self icon :InVisibility "HitTestInvisible")',setv('UIBuilt','true'),')']
# Avoid the item Icon output and image object sharing a symbol.
slotcode='\n'.join(slot).replace('stack icon consumable','stack texture consumable').replace(':SoftTexture icon)',':SoftTexture texture)')
selectslot='''(fn SelectSlot ()
 (Utilities|IsValid (Variables|Default|GetParentInventory)
  (:"Is Valid" (Fn|SelectItem :self (Variables|Default|GetParentInventory) :Index (Variables|Default|GetItemIndex)))
  (:"Is Not Valid")))'''
close='''(fn CloseInventory () (Fn|PlayerClose :self (Variables|Default|GetPlayerReference)))'''
graphs={INV+':BuildInventoryUI':'\n'.join(build),INV+':InitializeInventory':init,INV+':RefreshInventory':refresh,INV+':SelectItem':select,INV+':UpdateDetails':details,INV+':UseSelectedItem':use,INV+':DropSelectedItem':drop,INV+':UpdateVitals':vitals,INV+':CloseInventory':close,SLOT+':InitializeSlot':slotcode,SLOT+':SelectSlot':selectslot}
json.dump({'functions':functions,'graphs':graphs},open('inventory-ui-job.json','w'),indent=2)

