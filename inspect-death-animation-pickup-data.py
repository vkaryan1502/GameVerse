import json
O='editor_toolset.toolsets.object.ObjectTools.'
def p(path,names):return json.loads(execute_tool(O+'get_properties',json.dumps({'instance':{'refPath':path},'properties':names}))['returnValue'])
def run():
 out={'player_mesh':p('/Game/Blueprints/Characters/BP_Player.Default__BP_Player_C:CharacterMesh0',['skeletalMeshAsset','animClass','relativeLocation','relativeScale3D']),'death_animations':{},'pickups':{}}
 for n in ['MM_Death_Front_01','MM_Death_Front_02','MM_Death_Front_03','MM_Death_Back_01','MM_Death_Left_01','MM_Death_Right_01']:
  out['death_animations'][n]=p('/Game/Characters/Mannequins/Anims/Death/'+n+'.'+n,['sequenceLength','numberOfSampledFrames','bEnableRootMotion','bForceRootLock','dataModel','skeleton'])
 for n in ['BP_ItemBase','BP_Battery','BP_Ammo','BP_Medkit','BP_Keycard_Blue','BP_Keycard_Green','BP_Keycard_Red']:
  names=['ItemData','New Mesh']+(['KeycardType'] if 'Keycard' in n else [])
  out['pickups'][n]=p('/Game/Blueprints/Items/'+n+'.'+n,names)
 return out
