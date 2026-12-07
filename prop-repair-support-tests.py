import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];aa=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.Actor);by={a.get_actor_label():a for a in aa};p=unreal.GameplayStatics.get_player_character(w,0);r={'supports':[],'cart_grounding':[],'cabinet_materials':[]}
try:
 for i in range(2):
  cart=by[f'R12_Cart_Wheel_{i}_-45_-30_PH'];o,e=cart.get_actor_bounds(False);r['cart_grounding'].append({'label':cart.get_actor_label(),'mesh_bottom':o.z-e.z,'floor_top':180,'passed':abs(o.z-e.z-180)<.01})
  labels=[f'R12_Medical_Monitor_{i}',f'R12_Specimen_Vial_{i}_-1',f'R12_Specimen_Vial_{i}_1']
  if i==0:labels += [f'R12_Procedure_Record_{j}' for j in range(3)]
  for l in labels:
   a=by[l];o,e=a.get_actor_bounds(False);start=unreal.Vector(o.x,o.y,o.z-e.z+1);end=start-unreal.Vector(0,0,5);ignore=[b for b in aa if b!=cart];hit=unreal.SystemLibrary.line_trace_single(w,start,end,unreal.TraceTypeQuery.TRACE_TYPE_QUERY1,False,ignore,unreal.DrawDebugTrace.NONE);r['supports'].append({'label':l,'supported_by_cart_within_4cm':hit is not None})
 for a in aa:
  if a.get_class().get_name()!='BP_InteractiveStorage_C':continue
  for c in a.get_components_by_class(unreal.StaticMeshComponent):
   if c.static_mesh and '/utility_box_01/' in c.static_mesh.get_path_name():r['cabinet_materials'].append({'label':a.get_actor_label(),'component':c.get_name(),'interior_visible':all(c.get_material(j).get_editor_property('two_sided') for j in range(c.get_num_materials()))})
 r['passed']=all(t['passed'] for t in r['cart_grounding']) and all(t['supported_by_cart_within_4cm'] for t in r['supports']) and all(t['interior_visible'] for t in r['cabinet_materials'])
except Exception:r['error']=traceback.format_exc()
json.dump(r,open(R+'prop-repair-support-tests.json','w'),indent=2)
