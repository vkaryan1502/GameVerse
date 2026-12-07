import unreal as u,pathlib,json,traceback
import toolset_registry
from editor_toolset.toolsets.blueprint import BlueprintTools as B
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
p='/Game/Blueprints/Characters/BP_Player.BP_Player'
guard='/Game/Blueprints/AI/AI_Character/BP_Guard.BP_Guard_C'
out={}
def info(n):return B._get_node_info(n)
def pin(n,name,out=False):return next(x for x in (info(n).output_pins if out else info(n).input_pins) if x.name==name)
def ep(n,out=False):return next(x for x in (info(n).output_pins if out else info(n).input_pins) if x.type_id=='Exec')
def wire(a,b):B.connect_pins(a.pin_id,b.pin_id)
def write(g,s):
 with toolset_registry.tool_raising_exceptions():B.write_graph_dsl(g,s)
try:
 bp=u.load_asset(p)
 if 'RearTakedownPromptActive' not in [str(v) for v in B.list_variables(bp)]:B.add_variable(bp,'RearTakedownPromptActive','bool')
 g=B.add_function_graph(bp,'FindCloseCombatGuard')
 B.add_function_param(g,'TakedownOnly','bool',True)
 B.add_object_function_param(g,'Target',u.load_class(None,guard),False)
 write(g,'''(fn FindCloseCombatGuard (TakedownOnly)
  (bind facing (Math|Rotator|MakeRotator :Roll 0.0 :Pitch 0.0 :Yaw (.yaw (Pawn|GetBaseAimRotation))))
  (bind start (+ (Transformation|GetActorLocation) (Math|Vector|MakeVector 0.0 0.0 20.0)))
  (bind end (+ start (* (Math|Vector|GetForwardVector facing) 125.0)))
  (bind (hit blocked) (Collision|SphereTraceByChannel :Start start :End end :Radius 25.0 :TraceChannel "TraceTypeQuery1" :bIgnoreSelf true))
  (if (not blocked) (return "None"))
  (bind (b0 b1 t d l impact n normal pm actor component bone hb item elem face ts te) (Collision|BreakHitResult hit))
  (bind guard (Utilities|Casting|CastToBP_Guard actor)
   (:then
    (if (Class|BPGuard|GetGuardIsDead :self guard) (return "None"))
    (bind distance (Transformation|GetDistanceTo :OtherActor guard))
    (if (> distance 150.0) (return "None"))
    (if TakedownOnly
     (bind behind (Transformation|GetHorizontalDotProductTo :self guard :OtherActor self))
     (if (or (> distance 110.0) (or (>= behind -0.5) (Class|BPGuard|GetPlayerDetected :self guard))) (return "None")))
    (return guard))
   (:CastFailed (return "None"))))''')
 g=u.load_object(None,p+':TryCloseCombat')
 for n in list(B.find_nodes(g)):
  if n.get_class().get_name() not in ['K2Node_FunctionEntry','K2Node_FunctionResult']:B.delete_node(n)
 script=(r/'close-combat-camera-fix.py').read_text()
 code=script.split(" code=f'''",1)[1].split("'''",1)[0]
 code=code.replace('{melee}','/Game/Characters/Mannequins/Anims/Unarmed/Attack/MM_Attack_01_Montage.MM_Attack_01_Montage').replace('{rear}','/Game/Animations/Animations/Interactions/Takedowns/SE_AM_M_relaxed_takedown_stand_B_A.SE_AM_M_relaxed_takedown_stand_B_A')
 a=code.index('  (bind start');b=code.index('     (Transformation|SetActorRotation',a)
 code=code[:a]+'''  (bind guard (CallFunction|FindCloseCombatGuard :TakedownOnly TakedownOnly))
  (Utilities|IsValid guard
   (:"Is Not Valid" (return (not TakedownOnly)))
   (:"Is Valid"
    (if TakedownOnly
'''+code[b:]
 code=code.replace('    (return true))\n   (:CastFailed (return (not TakedownOnly)))))','    (return true))))')
 write(g,code)
 g=B.add_function_graph(bp,'RefreshRearTakedownPrompt')
 B.add_function_param(g,'Handled','bool',False)
 write(g,'''(fn RefreshRearTakedownPrompt ()
  (if (and (CallFunction|CanPerformGameplay) (and (not (Variables|Default|GetIsInventoryOpen)) (not (Variables|Default|GetIsReadingNote))))
   (if (>= (Utilities|Time|GetGameTimeInSeconds) (Variables|Default|GetNextCloseCombatTime))
    (bind guard (CallFunction|FindCloseCombatGuard :TakedownOnly true))
    (Utilities|IsValid guard (:"Is Valid"
     (Variables|Default|SetRearTakedownPromptActive true)
     (CallFunction|UpdateInteractionPrompt :Prompt "E - Silent Takedown" :Requirement "")
     (CallFunction|ShowInteractionWidget)
     (return true)) (:"Is Not Valid"))))
  (if (Variables|Default|GetRearTakedownPromptActive)
   (Variables|Default|SetRearTakedownPromptActive false)
   (CallFunction|HideInteractionWidget))
  (return false))''')
 g=u.load_object(None,p+':RefreshNearbyItemPrompt')
 entry=next(n for n in B.find_nodes(g) if n.get_class().get_name()=='K2Node_FunctionEntry')
 old=list(ep(entry,True).connected_pins)
 call=u.BlueprintGraphEditor.get_graph_editor(g).add_call_function_node(p+'_C:RefreshRearTakedownPrompt')
 branch=B.create_node(g,'Utilities|FlowControl|Branch',u.IntPoint(-450,-520))
 call.set_node_pos(u.IntPoint(-750,-520))
 wire(pin(call,'Handled',True),pin(branch,'Condition'))
 wire(ep(call,True),ep(branch))
 for q in old:
  B.break_pins(ep(entry,True).pin_id,q)
  B.connect_pins(pin(branch,'else',True).pin_id,q)
 wire(ep(entry,True),ep(call))
 B.compile_blueprint(bp,True)
 assert u.EditorAssetLibrary.save_loaded_asset(bp,False)
 out['saved']=True
except:out['error']=traceback.format_exc()
(r/'close-takedown-hint-result.json').write_text(json.dumps(out,indent=2))
