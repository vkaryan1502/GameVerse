import unreal,json,math
R='C:/Users/vk285/Documents/New folder/';s=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);aa=s.get_all_level_actors();by={a.get_actor_label():a for a in aa};before=json.load(open(R+'prop-repair-before.json'));allowed=set(json.load(open(R+'prop-repair-small-parts.json'))['moved']);allowed.update(x['label'] for x in json.load(open(R+'prop-repair-applied.json'))['moved']);allowed.update('R12_'+s for i in range(2) for s in [f'Medical_Monitor_{i}',f'Medical_Monitor_Display_{i}',f'Specimen_Vial_{i}_-1',f'Specimen_Vial_{i}_1']);allowed.update(f'R12_Procedure_Record_{j}' for j in range(3));errors=[];changed=[]
for b in before:
 a=by.get(b['label'])
 if not a:errors.append('Missing '+b['label']);continue
 pos=a.get_actor_location().to_tuple()
 if any(abs(pos[i]-b['position'][i])>.01 for i in range(3)):
  changed.append(b['label'])
  if b['label'] not in allowed:errors.append('Unexpected transform '+b['label'])
 if a.get_class().get_name()=='BP_InteractiveStorage_C':
  if a.get_editor_property('bIsOpen') or a.get_editor_property('StorageAlpha')!=0:errors.append('Saved open '+b['label'])
  for c in a.get_components_by_class(unreal.SceneComponent):
   if c.get_name()=='DoorPivot':
    rr=c.get_editor_property('relative_rotation')
    if abs(rr.pitch)+abs(rr.yaw)+abs(rr.roll)>.01:errors.append('Preview rotation remains '+b['label'])
json.dump({'actor_count':len(aa),'expected_count':len(before),'changed_positions':changed,'errors':errors,'dirty_maps':[p.get_path_name() for p in unreal.EditorLoadingAndSavingUtils.get_dirty_map_packages()],'dirty_assets':[p.get_path_name() for p in unreal.EditorLoadingAndSavingUtils.get_dirty_content_packages()],'passed':not errors and len(aa)==len(before)},open(R+'prop-repair-preservation.json','w'),indent=2)
