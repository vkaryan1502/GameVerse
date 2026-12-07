import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 root='/Game/Blueprints/Components/BPC_Inventory.BPC_Inventory:'
 code='''(fn DropItemQuantity (Index Quantity)
 (if (Variables|Default|GetDropInProgress) (return false))
 (Variables|Default|SetLastFailureReason "Unable to drop: no safe space or invalid quantity.")
 (bind items (Variables|Default|GetInventoryItems))
 (if (not (Utilities|Array|IsValidIndex items Index)) (return false))
 (bind data (Utilities|Array|Get(aref) items Index))
 (bind (id label category count stack icon consumable value description) (Utilities|Struct|BreakSTInventoryItem data))
 (if (or (<= Quantity 0) (> Quantity count)) (return false))
 (if (or (Utilities|Enum|Equal(Enum) category (Utilities|Enum|LiteralenumE_ItemType :Enum "NewEnumerator0")) (Utilities|Enum|Equal(Enum) category (Utilities|Enum|LiteralenumE_ItemType :Enum "NewEnumerator4")))
  (Variables|Default|SetLastFailureReason "Mission items and keycards cannot be dropped.") (return false))
 (Variables|Default|SetDropInProgress true)
 (bind owner (Components|GetOwner))
 (bind origin (+ (Transformation|GetActorLocation :self owner) (Math|Vector|MakeVector :Z -60.0)))
 (Utilities|Array|Clear (Variables|Default|GetDropIgnoredActors))
 (Utilities|Array|Add (Variables|Default|GetDropIgnoredActors) owner)
 (for attempt (range 3)
  (Variables|Default|SetDropCandidate (+ origin (* (Transformation|GetActorForwardVector :self owner) 140.0)))
  (if (== attempt 1) (Variables|Default|SetDropCandidate (+ origin (* (Transformation|GetActorRightVector :self owner) 140.0))))
  (if (== attempt 2) (Variables|Default|SetDropCandidate (- origin (* (Transformation|GetActorRightVector :self owner) 140.0))))
  (bind (hit blocked) (Collision|SphereTraceByChannel :Start origin :End (Variables|Default|GetDropCandidate) :Radius 25.0 :TraceChannel "TraceTypeQuery1" :bTraceComplex false :ActorsToIgnore (Variables|Default|GetDropIgnoredActors) :DrawDebugType "None" :bIgnoreSelf true))
  (if (not blocked)
   (bind drop (Game|SpawnActorfromClass :Class "/Game/Blueprints/Items/BP_ItemBase.BP_ItemBase_C" :SpawnTransform (Math|Transform|MakeTransform :Location (Variables|Default|GetDropCandidate)) :CollisionHandlingOverride "DontSpawnIfColliding" :Owner owner))
   (Utilities|IsValid drop
    (:"Is Valid"
     (Class|BPItemBase|ConfigureWorldDrop :self drop :Data (Utilities|Struct|MakeSTInventoryItem id label category Quantity stack icon consumable value description))
     (bind removed (CallFunction|RemoveItem :Index Index :Quantity Quantity))
     (Variables|Default|SetDropInProgress false)
     (if removed
      (Variables|Default|SetLastFailureReason "Item dropped.") (return true)
      (else (Actor|DestroyActor :self drop) (return false)))))))
 (Variables|Default|SetDropInProgress false)
 (return false))'''
 c('write_graph_dsl',{'graph':{'refPath':root+'DropItemQuantity'},'code':code})
 c('write_graph_dsl',{'graph':{'refPath':root+'DropItem'},'code':'''(fn DropItem (Index)
 (bind items (Variables|Default|GetInventoryItems))
 (if (not (Utilities|Array|IsValidIndex items Index)) (return false))
 (bind (id label category count stack icon consumable value description) (Utilities|Struct|BreakSTInventoryItem (Utilities|Array|Get(aref) items Index)))
 (bind dropped (CallFunction|DropItemQuantity :Index Index :Quantity count))
 (return dropped))'''})
 return {'drop':'compiled','compatibility':'compiled'}
