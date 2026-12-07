import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';r={}
try:
 s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();aa=s.get_all_level_actors();r['room_actors']=len([a for a in aa if a.get_actor_label().startswith('R17_')]);r['doors']=[{'name':a.get_actor_label(),'locked':a.get_editor_property('bIsLocked'),'open':a.get_editor_property('bIsOpen')} for a in aa if a.get_actor_label().startswith('R17_') and a.get_actor_label().endswith('_Isolation_Door')]
 nav=next(a for a in aa if isinstance(a,unreal.RecastNavMesh));p=unreal.NavigationSystemV1.find_path_to_location_synchronously(w,unreal.Vector(-1200,5130,10),unreal.Vector(660,5130,10),nav);r['crosspassage_complete']=p.is_valid() and not p.is_partial();assert r['crosspassage_complete'];assert len(r['doors'])==4 and all(not d['locked'] and not d['open'] for d in r['doors'])
 r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],True)
except Exception:r['error']=traceback.format_exc()
open(R+'phase8-room17-validation.json','w').write(json.dumps(r,indent=2))
