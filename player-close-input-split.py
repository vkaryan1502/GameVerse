import unreal as u,json,pathlib,traceback,shutil
import toolset_registry
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
p='/Game/Blueprints/Characters/BP_Player.BP_Player'
out={}
def info(n):return B._get_node_info(n)
def pin(n,name,out=False):return next(x for x in (info(n).output_pins if out else info(n).input_pins) if x.name==name)
def ep(n,out=False):return next(x for x in (info(n).output_pins if out else info(n).input_pins) if x.type_id=='Exec')
def wire(a,b):B.connect_pins(a.pin_id,b.pin_id)
try:
 src=pathlib.Path('C:/Users/vk285/Documents/Shadow_Escape/Content/Blueprints/Characters/BP_Player.uasset')
 backup=r/'BP_Player_before_close_input_split.uasset'
 if not backup.exists():shutil.copy2(src,backup)
 bp=u.load_asset(p)
 if 'NextCloseCombatTime' not in [str(v) for v in B.list_variables(bp)]:B.add_variable(bp,'NextCloseCombatTime','float')
 name='TryCloseCombat'
 fn=next((g for g in B.list_graphs(bp) if g.get_name()==name),None)
 if not fn:
  fn=B.add_function_graph(bp,name)
  B.add_function_param(fn,'Handled','bool',False)
 entry=next(n for n in B.find_nodes(fn) if n.get_class().get_name()=='K2Node_FunctionEntry')
 if not any(x.name=='TakedownOnly' for x in info(entry).output_pins):B.add_function_param(fn,'TakedownOnly','bool',True)
 g=u.load_object(None,p+':Interact')
 oldcall=next(n for n in B.find_nodes(g) if info(n).type_id.endswith('|TryCloseCombat'))
 inlinks=list(ep(oldcall).connected_pins)
 outlinks=list(ep(oldcall,True).connected_pins)
 conditionlinks=list(pin(oldcall,'Handled',True).connected_pins)
 oldpos=oldcall.get_node_pos()
 B.delete_node(oldcall)
 montage='/Game/Characters/Mannequins/Anims/Unarmed/Attack/MM_Attack_01_Montage.MM_Attack_01_Montage'
 code=f'''(fn TryCloseCombat (TakedownOnly)
  (if (not (CallFunction|CanPerformGameplay)) (return false))
  (if (or (Variables|Default|GetIsInventoryOpen) (Variables|Default|GetIsReadingNote)) (return false))
  (bind origin (Transformation|GetActorLocation))
  (bind start (+ origin (Math|Vector|MakeVector 0.0 0.0 24.0)))
  (bind end (+ start (* (Transformation|GetActorForwardVector) 120.0)))
  (bind (hit blocked) (Collision|SphereTraceByChannel :Start start :End end :Radius 22.0 :TraceChannel "TraceTypeQuery1" :bIgnoreSelf true))
  (if (not blocked) (return false))
  (bind (b0 b1 t d l impact n normal pm actor component bone hb item elem face ts te) (Collision|BreakHitResult hit))
  (bind guard (Utilities|Casting|CastToBP_Guard actor)
   (:then
    (if (Class|BPGuard|GetGuardIsDead :self guard) (return false))
    (bind distance (Transformation|GetDistanceTo :OtherActor guard))
    (if (> distance 150.0) (return false))
    (bind now (Utilities|Time|GetGameTimeInSeconds))
    (if (< now (Variables|Default|GetNextCloseCombatTime)) (return TakedownOnly))
    (bind behind (Transformation|GetHorizontalDotProductTo :self guard :OtherActor self))
    (bind silent (and (<= distance 110.0) (and (< behind -0.5) (not (Class|BPGuard|GetPlayerDetected :self guard)))))
    (if (and TakedownOnly (not silent)) (return false))
    (bind duration (Animation|PlayAnimMontage :self self :AnimMontage "{montage}"))
    (if (<= duration 0.0) (return false))
    (Variables|Default|SetNextCloseCombatTime (+ now duration))
    (if TakedownOnly
     (Class|BPGuard|DieGuard :self guard)
     (else (Class|BPGuard|TakeGuardDamage :self guard :Amount 35.0)))
    (return true))
   (:CastFailed (return false))))'''
 with toolset_registry.tool_raising_exceptions():B.write_graph_dsl(fn,code)
 B.compile_blueprint(bp,True)
 g=u.load_object(None,p+':Interact')
 call=u.BlueprintGraphEditor.get_graph_editor(g).add_call_function_node(p+'_C:TryCloseCombat')
 call.set_node_pos(oldpos)
 for x in inlinks:B.connect_pins(x,ep(call).pin_id)
 for x in outlinks:B.connect_pins(ep(call,True).pin_id,x)
 for x in conditionlinks:B.connect_pins(pin(call,'Handled',True).pin_id,x)
 B.set_pin_value(pin(call,'TakedownOnly').pin_id,'true')
 fire=u.load_object(None,p+':FireEquippedPistol')
 fire_code='''(fn FireEquippedPistol ()
  (if (not (CallFunction|CanPerformGameplay)) (return))
  (if (or (Variables|Default|GetIsInventoryOpen) (Variables|Default|GetIsReadingNote)) (return))
  (if (< (Utilities|Time|GetGameTimeInSeconds) (Variables|Default|GetNextCloseCombatTime)) (return))
  (bind pistol (Variables|Default|GetEquippedPistol))
  (Utilities|IsValid pistol
   (:"Is Valid"
    (if (Class|BPPistol|GetIsEquipped :self pistol)
     (Class|BPPistol|FireFromPlayer :self pistol)
     (else (CallFunction|TryCloseCombat :TakedownOnly false))))
   (:"Is Not Valid" (CallFunction|TryCloseCombat :TakedownOnly false))))'''
 with toolset_registry.tool_raising_exceptions():B.write_graph_dsl(fire,fire_code)
 B.compile_blueprint(bp,True)
 assert u.EditorAssetLibrary.save_loaded_asset(bp,False)
 out['saved']=True
except:out['error']=traceback.format_exc()
(r/'player-close-input-split.json').write_text(json.dumps(out,indent=2))


