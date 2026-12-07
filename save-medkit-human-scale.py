import json
S='editor_toolset.toolsets.scene.SceneTools.'
A='editor_toolset.toolsets.actor.ActorTools.'
O='editor_toolset.toolsets.object.ObjectTools.'
M='editor_toolset.toolsets.static_mesh.StaticMeshTools.'
AS='editor_toolset.toolsets.asset.AssetTools.'
def get(c,ps):return json.loads(execute_tool(O+'get_properties',json.dumps({'instance':c,'properties':ps}))['returnValue'])
def run():
 bounds=execute_tool(M+'get_bounds',json.dumps({'mesh':{'refPath':'/Game/SketchFab/health_potion/StaticMeshes/health_potion.health_potion'}}))['returnValue']
 scale=20.0/(bounds['max']['z']-bounds['min']['z']);offset=-bounds['min']['z']*scale
 actors=execute_tool(S+'find_actors',json.dumps({'name':'','tag':'','collision_channels':[],'actor_type':{'refPath':'/Game/Blueprints/Items/BP_Medkit.BP_Medkit_C'}}))['returnValue'];verified=[]
 for a in actors:
  for component in execute_tool(A+'get_components',json.dumps({'actor':a,'component_type':{'refPath':'/Script/Engine.StaticMeshComponent'}}))['returnValue']:
   original=get(component,['relativeLocation'])['relativeLocation'];original['z']=offset
   ok=execute_tool(O+'set_properties',json.dumps({'instance':component,'values':json.dumps({'relativeScale3D':{'x':scale,'y':scale,'z':scale},'relativeLocation':original})}))['returnValue']
   assert ok
   actual=get(component,['relativeScale3D','relativeLocation'])
   height=actual['relativeScale3D']['z']*(bounds['max']['z']-bounds['min']['z'])
   bottom=actual['relativeLocation']['z']+bounds['min']['z']*actual['relativeScale3D']['z']
   assert abs(height-20)<.001 and abs(bottom)<.001
   verified.append({'actor':a,'height_cm':height,'bottom_relative_to_actor_cm':bottom})
 data=get({'refPath':'/Game/Blueprints/Items/BP_Medkit.BP_Medkit'},['ItemData'])['ItemData'];assert data['itemType']=='Medkit' and data['useValue']==50
 saved=execute_tool(AS+'save_assets',json.dumps({'asset_paths':['/Game/Blueprints/Items/BP_ItemBase','/Game/Blueprints/Items/BP_Medkit','/Game/Maps/LVL_Facility']}))['returnValue']
 return {'saved':saved,'placed_medkits':verified,'scale':scale,'healing_value_preserved':data['useValue'],'temporary_actor_removed':len(actors)==2}
