import bpy,json,pathlib
R=pathlib.Path('C:/Users/vk285/Documents/New folder/');bpy.ops.wm.open_mainfile(filepath=str(R/'FreeAsset_Upgrade_Source/utility_box_01/utility_box_01.blend'),load_ui=False,use_scripts=False);o=next(o for o in bpy.data.objects if o.type=='MESH');adj=[[] for v in o.data.vertices]
for e in o.data.edges:a,b=e.vertices;adj[a].append(b);adj[b].append(a)
seen=set();out=[]
for i in range(len(adj)):
 if i in seen:continue
 todo=[i];seen.add(i);vs=[]
 while todo:
  j=todo.pop();vs.append(o.data.vertices[j].co)
  for k in adj[j]:
   if k not in seen:seen.add(k);todo.append(k)
 if len(vs)>15:out.append({'n':len(vs),'min':[min(v[k] for v in vs) for k in range(3)],'max':[max(v[k] for v in vs) for k in range(3)]})
json.dump(out,open(R/'utility-islands.json','w'),indent=2)
