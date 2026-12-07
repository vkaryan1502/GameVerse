import unreal,json,traceback
R='C:/Users/vk285/Documents/New folder/';w=unreal.EditorLevelLibrary.get_pie_worlds(False)[0];p=unreal.GameplayStatics.get_player_character(w,0);aa=unreal.GameplayStatics.get_all_actors_of_class(w,unreal.Actor);r={'chairs':[],'solid_actors':[]};original=p.get_actor_transform();chair=None
try:
 for a in aa:
  for c in a.get_components_by_class(unreal.StaticMeshComponent):
   if not c.static_mesh or '/Game/Art/PolyHaven/' not in c.static_mesh.get_path_name() or not c.is_visible():continue
   if 'SchoolChair_01' in c.static_mesh.get_path_name():
    v=a.get_actor_location();start=v-a.get_actor_right_vector()*170+unreal.Vector(0,0,90);end=v+a.get_actor_right_vector()*170+unreal.Vector(0,0,90);ignore=[b for b in aa if b!=a];hit=unreal.SystemLibrary.capsule_trace_single(w,start,end,34,88,unreal.TraceTypeQuery.TRACE_TYPE_QUERY1,False,ignore,unreal.DrawDebugTrace.NONE);r['chairs'].append({'label':a.get_actor_label(),'blocks_player_capsule':hit is not None});chair=a
   if a.get_actor_label().endswith(('_PH','_Interactive')) and any(x in c.static_mesh.get_path_name() for x in ['SchoolChair_01','tool_cart','old_bed_frame','steel_frame_shelves_01','portable_generator','Barrel_01','Barrel_02','propane_tank','utility_box_01','metal_office_desk','old_military_crate','medical_box','wooden_crate_02','metal_toolbox','metal_tool_chest','power_box_01','plastic_crate_01']):r['solid_actors'].append({'label':a.get_actor_label(),'component':c.get_name(),'enabled':c.get_collision_enabled()!=unreal.CollisionEnabled.NO_COLLISION and a.get_actor_enable_collision()})
 # Sweep the actual player's capsule across a chair, instead of only checking asset settings.
 if chair:
  v=chair.get_actor_location();start=v-chair.get_actor_right_vector()*140+unreal.Vector(0,0,90);end=v+chair.get_actor_right_vector()*140+unreal.Vector(0,0,90);p.set_actor_location(start,False,True);hit=p.set_actor_location(end,True,False);r['actual_player']={'chair':chair.get_actor_label(),'blocked':hit is not None,'distance_short_of_target':(p.get_actor_location()-end).length()}
 r['passed']=len(r['chairs'])==12 and all(x['blocks_player_capsule'] for x in r['chairs']) and all(x['enabled'] for x in r['solid_actors']) and r['actual_player']['blocked'] and r['actual_player']['distance_short_of_target']>40
except Exception:r['error']=traceback.format_exc()
p.set_actor_transform(original,False,True);json.dump(r,open(R+'prop-repair-collision-tests.json','w'),indent=2)
