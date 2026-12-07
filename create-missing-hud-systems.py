import json
B='editor_toolset.toolsets.blueprint.BlueprintTools.'
def c(n,a):return execute_tool(B+n,json.dumps(a)).get('returnValue')
def run():
 out={}
 for folder,n,parent in [('/Game/Blueprints/Components','BPC_Stamina','/Script/Engine.ActorComponent'),('/Game/Blueprints','BP_ShadowEscapeGameState','/Script/Engine.GameStateBase'),('/Game/UI','WBP_GameplayHUD','/Script/UMG.UserWidget')]:
  out[n]=c('create',{'folder_path':folder,'asset_name':n,'asset_type':{'refPath':parent}})
 return out
