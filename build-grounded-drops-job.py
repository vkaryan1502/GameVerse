import json,ast
from pathlib import Path
P='/Game/Blueprints/Characters/BP_Player.BP_Player:'
I='/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory:'
B='/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase:'
U='/Game/UI/WBP_Inventory.WBP_Inventory:'
graphs={}
enum=lambda i:'(Utilities|Enum|LiteralenumE_ItemType :Enum "NewEnumerator%d")'%i
eq=lambda i:'(Utilities|Enum|Equal(Enum) category '+enum(i)+')'
# Spawn actual existing pickup classes so keycard type remains authoritative.
spawn='(fn SpawnDropPickup (Data Location)\n(bind (id label category count stack icon consumable value description) (Utilities|Struct|BreakSTInventoryItem Data))\n'
for condition,name in [(eq(1),'BP_Battery'),(eq(2),'BP_Medkit'),(eq(6),'BP_Ammo'),('(and '+eq(0)+' (== id "BlueKeycard"))','BP_Keycard_Blue'),('(and '+eq(0)+' (== id "GreenKeycard"))','BP_Keycard_Green'),('(and '+eq(0)+' (== id "RedKeycard"))','BP_Keycard_Red')]:
 spawn+='(if '+condition+' (bind pickup (Game|SpawnActorfromClass :Class "/Game/Blueprints/Items/'+name+'.'+name+'_C" :SpawnTransform (Math|Transform|MakeTransform :Location Location) :CollisionHandlingOverride "AlwaysSpawn" :Owner (Components|GetOwner))) (return pickup))\n'
spawn+='(if '+eq(0)+' (return None))\n(bind pickup (Game|SpawnActorfromClass :Class "/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase_C" :SpawnTransform (Math|Transform|MakeTransform :Location Location) :CollisionHandlingOverride "AlwaysSpawn" :Owner (Components|GetOwner))) (return pickup))'
graphs[I+'SpawnDropPickup']=spawn
# Geometry bounds are derived after each real mesh and relative scale are configured.
graphs[B+'ConfigureWorldDrop']='''(fn ConfigureWorldDrop (Data)
(Variables|Default|SetItemData Data)
(Variables|Default|SetIsCollected false)
(Variables|Default|SetPickupInProgress false)
(Actor|SetActorHiddenInGame :bNewHidden false)
(Actor|SetActorEnableCollision :bNewActorEnableCollision true)
(Actor|SetLifeSpan :InLifespan 0.0)
(bind mesh (Variables|Default|GetItemMesh))
(Components|StaticMesh|SetStaticMesh :self mesh :NewMesh (Variables|Default|GetNewMesh))
(Transformation|SetRelativeScale3D :self mesh :NewScale3D (Math|Vector|MakeVector :X 0.2 :Y 0.2 :Z 0.2))
(bind (id label category count stack icon consumable value description) (Utilities|Struct|BreakSTInventoryItem Data))
'''
# Existing bottle20cm, imported battery18cm, existing key12cm, existing cube ammunition20x12x8cm.
for i,asset,scale in [(2,None,(1.488672,)*3),(1,'/Game/SketchFab/battery__rechargeable_battery_set/StaticMeshes/Object_4.Object_4',(0.035993,)*3),(0,'/Game/Blueprints/Items/key/StaticMeshes/key.key',(0.12,)*3),(6,'/Engine/BasicShapes/Cube.Cube',(0.20,0.12,0.08))]:
 graphs[B+'ConfigureWorldDrop']+='(if '+eq(i)+' '
 if asset:graphs[B+'ConfigureWorldDrop']+='(Components|StaticMesh|SetStaticMesh :self mesh :NewMesh "'+asset+'") '
 graphs[B+'ConfigureWorldDrop']+='(Transformation|SetRelativeScale3D :self mesh :NewScale3D (Math|Vector|MakeVector :X %s :Y %s :Z %s)))\n'%scale
graphs[B+'ConfigureWorldDrop']+='''(bind (low high) (Components|StaticMesh|GetLocalBounds :self mesh))
(bind scale (Fn|RelativeScale :self mesh))
(bind (sx sy sz) (Math|Vector|BreakVector scale))
(bind (lx ly lz) (Math|Vector|BreakVector low))
(bind (hx hy hz) (Math|Vector|BreakVector high))
(Transformation|SetRelativeLocation :self mesh :NewLocation (Math|Vector|MakeVector :X (* (* (+ lx hx) -0.5) sx) :Y (* (* (+ ly hy) -0.5) sy) :Z (* (- 0.0 lz) sz)))
(Rendering|SetVisibility :self mesh :bNewVisibility true)
(Collision|SetCollisionEnabled :self mesh :NewType "QueryOnly")
(Collision|SetCollisionResponsetoAllChannels :self mesh :NewResponse "ECR_Ignore")
(Collision|SetCollisionResponsetoChannel :self mesh :Channel "ECC_Visibility" :NewResponse "ECR_Block"))'''
graphs[I+'DropItemQuantity']='''(fn DropItemQuantity (Index Quantity)
(if (not (CallFunction|CanOwnerAct)) (return false))
(if (Variables|Default|GetDropInProgress) (return false))
(Variables|Default|SetLastFailureReason "Unable to drop: no reachable clear floor nearby.")
(bind items (Variables|Default|GetInventoryItems))
(if (not (Utilities|Array|IsValidIndex items Index)) (return false))
(bind data (Utilities|Array|Get(aref) items Index))
(bind (id label category count stack icon consumable value description) (Utilities|Struct|BreakSTInventoryItem data))
(if (or (<= Quantity 0) (> Quantity count)) (return false))
(if '''+eq(4)+''' (Variables|Default|SetLastFailureReason "This mission item cannot be dropped.") (return false))
(Variables|Default|SetDropInProgress true)
(bind owner (Components|GetOwner))
(bind origin (Transformation|GetActorLocation :self owner))
(bind player (Utilities|Casting|CastToBP_Player owner))
(bind feet (- origin (Math|Vector|MakeVector :Z (Components|Capsule|GetScaledCapsuleHalfHeight :self (Variables|Character|GetCapsuleComponent :self player)))))
(bind (fx fy fz) (Math|Vector|BreakVector feet))
(Utilities|Array|Clear (Variables|Default|GetDropIgnoredActors))
(Utilities|Array|Add (Variables|Default|GetDropIgnoredActors) owner)
(for attempt (range 4)
 (Variables|Default|SetDropCandidate (+ origin (* (Transformation|GetActorForwardVector :self owner) 140.0)))
 (if (== attempt 1) (Variables|Default|SetDropCandidate (+ origin (* (Transformation|GetActorRightVector :self owner) 140.0))))
 (if (== attempt 2) (Variables|Default|SetDropCandidate (- origin (* (Transformation|GetActorRightVector :self owner) 140.0))))
 (if (== attempt 3) (Variables|Default|SetDropCandidate (- origin (* (Transformation|GetActorForwardVector :self owner) 140.0))))
 (bind (pathHit blocked) (Collision|SphereTraceByChannel :Start origin :End (Variables|Default|GetDropCandidate) :Radius 24.0 :TraceChannel "TraceTypeQuery1" :bTraceComplex false :ActorsToIgnore (Variables|Default|GetDropIgnoredActors) :DrawDebugType "None" :bIgnoreSelf true))
 (if (not blocked)
  (bind (groundHit grounded) (Collision|LineTraceByChannel :Start (+ (Variables|Default|GetDropCandidate) (Math|Vector|MakeVector :Z 60.0)) :End (- (Variables|Default|GetDropCandidate) (Math|Vector|MakeVector :Z 450.0)) :TraceChannel "TraceTypeQuery1" :bTraceComplex false :ActorsToIgnore (Variables|Default|GetDropIgnoredActors) :DrawDebugType "None" :bIgnoreSelf true))
  (if grounded
   (bind (blocking overlap t distance loc point normal impactnormal) (Collision|BreakHitResult groundHit))
   (bind (nx ny nz) (Math|Vector|BreakVector impactnormal))
   (bind (gx gy gz) (Math|Vector|BreakVector point))
   (if (and (>= nz 0.65) (<= (Math|Float|Abs (- gz fz)) 120.0))
    (bind drop (CallFunction|SpawnDropPickup :Data data :Location (+ point (Math|Vector|MakeVector :Z 2.0))))
    (Utilities|IsValid drop
     (:"Is Valid"
      (Class|BPItemBase|ConfigureWorldDrop :self drop :Data (Utilities|Struct|MakeSTInventoryItem id label category Quantity stack icon consumable value description))
      (Utilities|Array|Add (Variables|Default|GetDropIgnoredActors) drop)
      (bind (center extent radius) (Collision|GetComponentBounds :Component (Variables|Default|GetItemMesh :self drop)))
      (bind (boxHit occupied) (Collision|BoxTraceByChannel :Start center :End (+ center (Math|Vector|MakeVector :Z 0.1)) :HalfSize (+ extent (Math|Vector|MakeVector :X 1.0 :Y 1.0 :Z 1.0)) :TraceChannel "TraceTypeQuery1" :bTraceComplex false :ActorsToIgnore (Variables|Default|GetDropIgnoredActors) :DrawDebugType "None" :bIgnoreSelf true))
      (if occupied
       (Actor|DestroyActor :self drop)
       (else
        (bind removed (CallFunction|RemoveItem :Index Index :Quantity Quantity))
        (if removed
         (if '''+eq(0)+'''
          (if (<= (CallFunction|GetItemQuantity :ItemID id) 0)
           (bind card (Utilities|Casting|CastToBP_Keycard_Base drop))
           (Utilities|Array|RemoveItem (Variables|Default|GetOwnedKeycards) (Variables|Default|GetKeycardType :self card))
           (CallFunction|RefreshKeycardMission)
           (Default|CallOnInventoryChanged)))
         (Variables|Default|SetLastFailureReason "Item dropped.")
         (Variables|Default|SetDropInProgress false)
         (return true)
         (else (Actor|DestroyActor :self drop) (Variables|Default|SetDropInProgress false) (return false))))))))))
(Variables|Default|SetDropInProgress false)
(return false))'''
# UI source retains all authored struct fields and current quantity dialog.
old=json.load(open('hud-dialog-icon-job.json'));code=old['graphs'][U+'DropSelectedItem']
code=code.replace('(or '+eq(0)+' '+eq(4)+')',eq(4)).replace('Mission items and keycards cannot be dropped.','This mission item cannot be dropped.')
graphs[U+'DropSelectedItem']=code
ui=json.load(open('inventory-ui-job.json'));code=ui['graphs'][U+'UpdateDetails']
code=code.replace('(not '+eq(0)+')','(not '+eq(4)+')')
graphs[U+'UpdateDetails']=code
functions=ui['functions']|old.get('functions',{})|{'Fn|RelativeScale':'/Script/Engine.SceneComponent:GetRelativeScale3D'}
Path('grounded-drops-job.json').write_text(json.dumps({'graphs':graphs,'functions':functions},indent=2))
s=Path('apply-player-death-editor.py').read_text().replace('player-death-job.json','grounded-drops-job.json').replace('player-death-editor-result.json','grounded-drops-editor-result.json')
Path('apply-grounded-drops-editor.py').write_text(s)
