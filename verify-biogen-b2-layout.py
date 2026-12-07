import json,pathlib,unreal as u
r=pathlib.Path('C:/Users/vk285/Documents/New folder')
data=json.loads((r/'Biogen_B2_layout.json').read_text())
ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
w=ed.get_editor_world()
assert w.get_path_name().startswith('/Game/Maps/LVL_ResearchFacility.')
sub=u.get_editor_subsystem(u.EditorActorSubsystem)
actors=sub.get_all_level_actors()
def probe(a,b):
 return u.SystemLibrary.line_trace_single(w,u.Vector(*a),u.Vector(*b),u.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[],u.DrawDebugTrace.NONE)
def verify():
 result={'floors':{},'stairs':{},'west_passage':probe((-1180,-200,120),(-810,-200,120)) is None}
 for n,x0,x1,y0,y1,z in data['rooms']+data['connectors']:
  x,y=(x0+x1)/2,(y0+y1)/2
  result['floors'][n]=probe((x,y,z+30),(x,y,z-30)) is not None
 for n,x0,x1,y0,y1,lo,hi in data['stairs']:
  hits=[]
  for i in range(12):
   x,y,z=(x0+x1)/2,y0+(y1-y0)*(i+.5)/12,lo+(hi-lo)*(i+1)/12
   hits.append(probe((x,y,z+7),(x,y,z-7)) is not None)
  result['stairs'][n]=sum(hits)
 return result
result=verify()
if not all(result['floors'].values()) or min(result['stairs'].values())<12:
 for a in actors:
  if isinstance(a,u.StaticMeshActor) and str(a.get_folder_path()).startswith('B2 Layout'):
   if a.get_actor_label().endswith(' floor') or ' tread ' in a.get_actor_label():
    a.static_mesh_component.set_collision_profile_name('BlockAll')
 assert u.get_editor_subsystem(u.LevelEditorSubsystem).save_current_level()
 result=verify()
(r/'Biogen_B2_editor_checks.json').write_text(json.dumps(result,indent=2))
