import unreal,json,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder')
w=unreal.EditorLoadingAndSavingUtils.load_map('/Game/Maps/LVL_Z13_ContainmentHall');s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);actors=list(s.get_all_level_actors())
room=[a for a in actors if a.get_actor_label().startswith('R03_Z13_')]
checks={}
for label in ['Floor','Full_Roof','Connection_Floor','Connection_Roof']:
 a=next(a for a in room if a.get_actor_label()=='R03_Z13_'+label);o,e=a.get_actor_bounds(False)
 checks[label]={'min':list((o-e).to_tuple()),'max':list((o+e).to_tuple()),'blocking_profile':str(a.static_mesh_component.get_collision_profile_name()),'visible':not a.is_hidden_ed()}
blockers=[]
for a in room:
 if not isinstance(a,unreal.StaticMeshActor):continue
 c=a.static_mesh_component
 if c.get_collision_enabled()==unreal.CollisionEnabled.NO_COLLISION:continue
 o,e=a.get_actor_bounds(False)
 # A 100cm-wide, 180cm-high clear volume down the central aisle.
 if o.x-e.x<1850 and o.x+e.x>1750 and o.y-e.y<600 and o.y+e.y>-550 and o.z-e.z<425 and o.z+e.z>250:blockers.append(a.get_actor_label())
assets=unreal.AssetRegistryHelpers.get_asset_registry().get_assets_by_path('/Game',recursive=True)
animals=[str(a.package_name) for a in assets if any(x in str(a.asset_name).lower() for x in ['wolf','shepherd','doberman','sk_dog','infected_animal'])]
result={'map':w.get_path_name(),'room_actor_count':len(room),'units':sum(a.get_actor_label().endswith('_Base') and any(x in a.get_actor_label() for x in ['A-04','A-03','P-02','B-02']) for a in room),'room02_tanks_preserved':sum(a.get_actor_label().startswith('R02_Z13_Tank_Base') for a in actors)==2,'architecture':checks,'central_aisle_bounds_blockers':blockers,'potential_animal_assets':animals}
(R/'z13-room03-validation.json').write_text(json.dumps(result,indent=2))
