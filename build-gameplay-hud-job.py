import json
from pathlib import Path
H='/Game/UI/WBP_GameplayHUD.WBP_GameplayHUD:'
M='/Game/ThirdPerson/Blueprints/BP_ThirdPersonGameMode.BP_ThirdPersonGameMode:'
f=json.load(open('inventory-ui-job.json'))['functions']
f.update({'Fn|Join':'/Script/Engine.KismetStringLibrary:Concat_StrStr','Fn|StringText':'/Script/Engine.KismetTextLibrary:Conv_StringToText','Fn|TextString':'/Script/Engine.KismetTextLibrary:Conv_TextToString','Fn|IntString':'/Script/Engine.KismetStringLibrary:Conv_IntToString','Fn|Percent':'/Script/UMG.ProgressBar:SetPercent','Fn|BarColor':'/Script/UMG.ProgressBar:SetFillColorAndOpacity','Fn|FontColor':'/Script/UMG.TextBlock:SetColorAndOpacity'})
job={'functions':f,'graphs':{}}
def put(n,s):job['graphs'][H+n]=s
def get(n):return '(Variables|Default|Get'+n+')'
def join(*args):
 if len(args)==1:return args[0]
 return '(Fn|Join :A '+args[0]+' :B '+join(*args[1:])+')'
def stringtext(s):return '(Fn|StringText :InString '+s+')'
def istr(s):return '(Fn|IntString :InInt '+s+')'
def tstr(s):return '(Fn|TextString :InText '+s+')'
def textset(widget,s):return '(Fn|Text :self '+get(widget)+' :InText '+stringtext(s)+')'
def layout(n,parent,x,y,w,h,ax=0,ay=0):return f'''
 (bind {n}Layout (CanvasPanel|AddChildtoCanvas :self {parent} :Content {n}))
 (Layout|CanvasSlot|SetPosition :self {n}Layout :InPosition (Math|Vector2D|MakeVector2D :X {x} :Y {y}))
 (Layout|CanvasSlot|SetSize :self {n}Layout :InSize (Math|Vector2D|MakeVector2D :X {w} :Y {h}))
 (Fn|Anchors :self {n}Layout :InAnchors (Utilities|Struct|MakeAnchors :Minimum (Math|Vector2D|MakeVector2D :X {ax} :Y {ay}) :Maximum (Math|Vector2D|MakeVector2D :X {ax} :Y {ay})))
'''
s='''(fn BuildHUD ()
 (if (Variables|Default|GetHUDConstructed) (return))
 (Widget|Panel|ClearChildren :self (Variables|WBP_GameplayHUD|GetCanvasPanel_2))
'''
for n,x,y,w,h,ax,ay in [('missionPanel',28,28,460,136,0,0),('timePanel',-176,28,148,54,1,0),('vitalsPanel',28,-172,340,144,0,1),('weaponPanel',-318,-126,290,98,1,1)]:
 s+=f'''(bind {n} (Game|ConstructObjectfromClass :Class "/Script/UMG.Border" :self self))
 (Fn|BorderColor :self {n} :InBrushColor (Utilities|Struct|MakeLinearColor :R 0.016 :G 0.022 :B 0.029 :A 0.78))
'''+layout(n,'(Variables|WBP_GameplayHUD|GetCanvasPanel_2)',x,y,w,h,ax,ay)
for n,label,x,y,w,h,size,ax,ay in [('MissionText','MISSION',44,40,424,112,19,0,0),('TimeText','00:00',-159,40,122,34,24,1,0),('HealthText','HEALTH',44,-160,306,27,16,0,1),('StaminaText','STAMINA',44,-103,306,27,16,0,1),('WeaponText','UNARMED',-302,-114,258,70,20,1,1),('CapacityText','',28,-208,520,27,14,0,1),('DamageText','',-150,-90,300,40,25,0.5,0.5)]:
 s+=f'''(bind {n} (Game|ConstructObjectfromClass :Class "/Script/UMG.TextBlock" :self self))
 (Variables|Default|Set{n} {n})
 (Fn|Text :self {n} :InText "{label}") (Fn|Font :self {n} :DisplayFontSize {size})
 (Fn|Wrap :self {n} :InAutoTextWrap true)
'''+layout(n,'(Variables|WBP_GameplayHUD|GetCanvasPanel_2)',x,y,w,h,ax,ay)
for n,y,r,g,b in [('HealthBar',-128,0.65,0.82,0.72),('StaminaBar',-71,0.62,0.73,0.85)]:
 s+=f'''(bind {n} (Game|ConstructObjectfromClass :Class "/Script/UMG.ProgressBar" :self self))
 (Variables|Default|Set{n} {n})
 (Fn|BarColor :self {n} :InColor (Utilities|Struct|MakeLinearColor :R {r} :G {g} :B {b} :A 1.0))
'''+layout(n,'(Variables|WBP_GameplayHUD|GetCanvasPanel_2)',44,y,308,17,0,1)
s+='''(Variables|Default|SetHUDConstructed true)
 (Widget|SetVisibility :self self :InVisibility "HitTestInvisible"))'''
put('BuildHUD',s)
put('InitializeHUD','''(fn InitializeHUD ()
 (if (Variables|Default|GetHUDInitialized) (return))
 (CallFunction|BuildHUD)
 (bind player (Utilities|Casting|CastToBP_Player (Player|GetOwningPlayerPawn :self self)))
 (Utilities|IsValid player
  (:"Is Valid"
   (Variables|Default|SetPlayerReference player)
   (Variables|Default|SetInventoryReference (Utilities|Casting|CastToBPC_Inventory (Actor|GetComponentByClass :self player :ComponentClass "/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory_C")))
   (Variables|Default|SetStaminaReference (Utilities|Casting|CastToBPC_Stamina (Actor|GetComponentByClass :self player :ComponentClass "/Game/Blueprints/Components/BPC_Stamina.BPC_Stamina_C")))
   (Variables|Default|SetSessionReference (Utilities|Casting|CastToBP_ShadowEscapeGameState (Game|GetGameState)))
   (Default|BindEventtoOnVitalsChanged :self player :Delegate (Handler|UpdateHealth :self self))
   (Default|BindEventtoOnStaminaChanged :self (Variables|Default|GetStaminaReference) :Delegate (Handler|UpdateStamina :self self))
   (Default|BindEventtoOnInventoryChanged :self (Variables|Default|GetInventoryReference) :Delegate (Handler|UpdateInventory :self self))
   (Default|BindEventtoOnMissionChanged :self (Variables|Default|GetSessionReference) :Delegate (Handler|UpdateMission :self self))
   (Default|BindEventtoOnTimeChanged :self (Variables|Default|GetSessionReference) :Delegate (Handler|UpdateTime :self self))
   (Variables|Default|SetHUDInitialized true)
   (CallFunction|UpdateHealth) (CallFunction|UpdateStamina) (CallFunction|UpdateInventory) (CallFunction|UpdateMission) (CallFunction|UpdateTime) (CallFunction|UpdateWeapon))
  (:"Is Not Valid" (Utilities|Time|SetTimerbyFunctionName :Object self :FunctionName "InitializeHUD" :Time 0.1 :bLooping false))))''')
health='(Class|BPPlayer|GetHealth :self '+get('PlayerReference')+')'
maxhealth='(Class|BPPlayer|GetMaxHealth :self '+get('PlayerReference')+')'
put('UpdateHealth','''(fn UpdateHealth ()
 (bind health '''+health+''') (bind maximum (Math|Float|Max(Float) '''+maxhealth+''' 1.0))
 (Fn|Percent :self (Variables|Default|GetHealthBar) :InPercent (/ health maximum))
'''+textset('HealthText',join('"HEALTH  "',istr('(Math|Float|Round :A health)'),'" / "',istr('(Math|Float|Round :A maximum)')))+'''
 (if (< health (Variables|Default|GetPreviousHealth))
  (Variables|Default|SetDamageFeedbackActive true)
  (Fn|Text :self (Variables|Default|GetDamageText) :InText "DAMAGE")
  (Utilities|Time|SetTimerbyFunctionName :Object self :FunctionName "ClearDamageFeedback" :Time 0.45 :bLooping false))
 (if (<= (/ health maximum) (Variables|Default|GetLowHealthThreshold))
  (Fn|BarColor :self (Variables|Default|GetHealthBar) :InColor (Utilities|Struct|MakeLinearColor :R 0.95 :G 0.12 :B 0.08 :A 1.0))
  (if (not (Variables|Default|GetDamageFeedbackActive)) (Fn|Text :self (Variables|Default|GetDamageText) :InText "LOW HEALTH"))
  (else
   (Fn|BarColor :self (Variables|Default|GetHealthBar) :InColor (Utilities|Struct|MakeLinearColor :R 0.65 :G 0.82 :B 0.72 :A 1.0))
   (if (not (Variables|Default|GetDamageFeedbackActive)) (Fn|Text :self (Variables|Default|GetDamageText) :InText ""))))
 (Variables|Default|SetPreviousHealth health))''')
put('ClearDamageFeedback','''(fn ClearDamageFeedback ()
 (Variables|Default|SetDamageFeedbackActive false)
 (CallFunction|UpdateHealth))''')
put('UpdateStamina','''(fn UpdateStamina ()
 (bind stamina (Class|BPCStamina|GetStamina :self (Variables|Default|GetStaminaReference)))
 (bind maximum (Math|Float|Max(Float) (Class|BPCStamina|GetMaxStamina :self (Variables|Default|GetStaminaReference)) 1.0))
 (Fn|Percent :self (Variables|Default|GetStaminaBar) :InPercent (/ stamina maximum))
'''+textset('StaminaText',join('"STAMINA  "',istr('(Math|Float|Round :A stamina)'),'" / "',istr('(Math|Float|Round :A maximum)')))+')')
inventory=get('InventoryReference')
def qty(id):return '(Class|BPCInventory|GetItemQuantity :self '+inventory+' :ItemID (Utilities|Name|MakeLiteralName "'+id+'"))'
put('UpdateInventory','(fn UpdateInventory () '+textset('CapacityText',join('"BAT "',istr(qty('Battery')),'" / "',istr('(Class|BPCInventory|GetBatteryCapacity :self '+inventory+')'),'"    MED "',istr(qty('Medkit')),'" / "',istr('(Class|BPCInventory|GetMedkitCapacity :self '+inventory+')'),'"    AMMO "',istr(qty('Ammo')),'" / "',istr('(Class|BPCInventory|GetAmmunitionCapacity :self '+inventory+')')))+')')
session=get('SessionReference')
put('UpdateMission','''(fn UpdateMission ()
 (bind title (Class|BPShadowEscapeGameState|GetMissionTitle :self '''+session+'''))
 (bind objectives (Class|BPShadowEscapeGameState|GetObjectiveTexts :self '''+session+'''))
 (bind index (Class|BPShadowEscapeGameState|GetObjectiveIndex :self '''+session+'''))
 (if (Class|BPShadowEscapeGameState|GetSessionEnded :self '''+session+''')
  '''+textset('MissionText',join(tstr('title'),'"\n"','(select (Class|BPShadowEscapeGameState|GetSessionWon :self '+session+') "ESCAPED" "DEFEATED")'))+'''
  (else
   (if (Utilities|Array|IsValidIndex objectives index)
    '''+textset('MissionText',join(tstr('title'),'"\n"',tstr('(Utilities|Array|Get(aref) objectives index)'),'"\nACCESS CARDS: "',istr('(Class|BPShadowEscapeGameState|GetCollectedKeycardCount :self '+session+')'),'" / "',istr('(Class|BPShadowEscapeGameState|GetRequiredKeycards :self '+session+')')))+''')))))''')
put('UpdateTime','''(fn UpdateTime ()
 (bind elapsed (Class|BPShadowEscapeGameState|GetElapsedSeconds :self '''+session+'''))
 (bind minutes (/ elapsed 60)) (bind seconds (Math|Integer|%(Integer) elapsed 60))
'''+textset('TimeText',join(tstr('(Fn|IntText :Value minutes :bUseGrouping false :MinimumIntegralDigits 2)'),'":"',tstr('(Fn|IntText :Value seconds :bUseGrouping false :MinimumIntegralDigits 2)')))+')')
put('UpdateWeapon','''(fn UpdateWeapon () (Fn|Text :self (Variables|Default|GetWeaponText) :InText "UNARMED"))''')
put('SetWeaponPresentation','''(fn SetWeaponPresentation (Equipped Name Magazine Reserve)
 (if Equipped
'''+textset('WeaponText',join(tstr('Name'),'"\n"',istr('(Math|Integer|Max(Integer) Magazine 0)'),'" / "',istr('(Math|Integer|Max(Integer) Reserve 0)')))+'''
 (else (CallFunction|UpdateWeapon))))''')
cleanup='''(event UserInterface|EventConstruct (CallFunction|InitializeHUD))
 (event UserInterface|EventDestruct
 (Utilities|Time|ClearTimerbyFunctionName :Object self :FunctionName "InitializeHUD")
 (Utilities|Time|ClearTimerbyFunctionName :Object self :FunctionName "ClearDamageFeedback")
 (if (Variables|Default|GetHUDInitialized)
'''
for target,event,handler in [('PlayerReference','VitalsChanged','UpdateHealth'),('StaminaReference','StaminaChanged','UpdateStamina'),('InventoryReference','InventoryChanged','UpdateInventory'),('SessionReference','MissionChanged','UpdateMission'),('SessionReference','TimeChanged','UpdateTime')]:
 cleanup+=f'(Default|UnbindEventfromOn{event} :self {get(target)} :Delegate (Handler|{handler} :self self))\n'
cleanup+='(Variables|Default|SetHUDInitialized false)))'
put('EventGraph',cleanup)
job['graphs'][M+'InitializeGameplayHUD']='''(fn InitializeGameplayHUD ()
 (Utilities|IsValid (Variables|Default|GetGameplayHUD)
  (:"Is Valid")
  (:"Is Not Valid"
   (bind controller (Game|GetPlayerController :PlayerIndex 0))
   (bind widget (UserInterface|CreateWidget :Class "/Game/UI/WBP_GameplayHUD.WBP_GameplayHUD_C" :OwningPlayer controller))
   (Variables|Default|SetGameplayHUD widget)
   (UserInterface|Viewport|AddToViewport :self widget :ZOrder 0))))'''
job['graphs'][M+'EventGraph']='''(event EventBeginPlay
 (Utilities|FlowControl|DelayUntilNextTick)
 (CallFunction|InitializeGameplayHUD))'''
Path('gameplay-hud-job.json').write_text(json.dumps(job,indent=2))
writer=Path('apply_inventory_editor.py').read_text().replace('inventory-editor-job.json','gameplay-hud-job.json').replace('inventory-editor-result.json','gameplay-hud-result.json')
Path('apply-gameplay-hud-editor.py').write_text(writer)
