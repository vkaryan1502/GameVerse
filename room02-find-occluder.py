import unreal,json
w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();out=[]
for x,y in [(1140,-5310),(1140,-4500),(1140,-6200)]:
 hit=unreal.SystemLibrary.line_trace_single(w,unreal.Vector(x,y,4000),unreal.Vector(x,y,850),unreal.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[],unreal.DrawDebugTrace.NONE);out.append(str(hit))
open('C:/Users/vk285/Documents/New folder/room02-occlusion.json','w').write(json.dumps(out,indent=2))
