import json,re
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a))['returnValue']
def norm(g,code):
 for token in set(re.findall(r'Variables\|Default\|[A-Za-z0-9_]+',code)):
  leaf=token.rsplit('|',1)[1];hits=[n for n in c('find_node_types',{'graph':g,'type_id_filter':leaf,'context_pins':[]}) if n.startswith('Variables|') and n.rsplit('|',1)[-1].lower()==leaf.lower()]
  if hits:code=code.replace(token,hits[0])
 return code

def run():
 bp={'refPath':'/Game/Blueprints/AI/BP_Guard.BP_Guard'}
 g=c('add_function_graph',{'blueprint':bp,'graph_name':'ConfigureRE4GuardTest'})
 
 code='''(fn ConfigureRE4GuardTest (Kind)
 (bind visiblePlayer (Utilities|Casting|CastToBP_Player :Object (Game|GetPlayerCharacter :PlayerIndex 0)))
 (if (== Kind 3) (Class|BPPlayer|SetIsHidden :self visiblePlayer :IsHidden false) (Class|BPPlayer|SetHealth :self visiblePlayer :Health 100.0) (return))
 (CallFunction|CancelGuardAttack)
 (CallFunction|FinishGuardInvestigation)
 (Variables|Default|SetReturningtoPatrol false)
 (bind player (Utilities|Casting|CastToBP_Player :Object (Game|GetPlayerCharacter :PlayerIndex 0)))
 (Class|BPPlayer|SetHealth :self player :Health 100.0)
 (Class|BPPlayer|SetIsHidden :self player :IsHidden true)
 (switch int Kind
  (:0 (Variables|Default|SetDetectionValue 0.0))
  (:1
   (Variables|Default|SetLastKnownLoacation (Transformation|GetActorLocation))
   (Variables|Default|SetHasLastKnownLocation true)
   (Variables|Default|SetSearchEndsAt (+ (Utilities|Time|GetGameTimeinSeconds) (Variables|Default|GetSearchDuration))))
  (:2
   (Class|BPPlayer|SetIsHidden :self player :IsHidden false)
   (Variables|Default|SetNextAttackTime 0.0))))'''
 c('write_graph_dsl',{'graph':g,'code':norm(g,code)});c('compile_blueprint',{'blueprint':bp})
 code=c('read_graph_dsl',{'graph':{'refPath':bp['refPath']+':UpdateStealthAI'}})
 return {'temporary_test_fixture':True,'refresh_wired':('RefreshGuardInspection' in code),'presentation_wired':('ApplyInspectionPresentation' in code)}

