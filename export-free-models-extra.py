import bpy,bmesh,json,pathlib,re,traceback,shutil
from mathutils import Vector,Matrix
R=pathlib.Path('C:/Users/vk285/Documents/New folder/');exports=R/'FreeAsset_Upgrade_Source/Exports';exports.mkdir(exist_ok=True);manifest=json.load(open(R/'FreeAsset_Upgrade_Source/download-manifest.json'));out=[m for m in json.load(open(R/'free-model-export-manifest.json')) if m['id'] not in ['power_box_01','metal_office_desk']];manifest=[m for m in manifest if m['id'] in ['power_box_01','metal_office_desk']]
def clean(s):return re.sub('[^a-zA-Z0-9_]','_',s)
def bounds(obs):
 vs=[o.matrix_world@v.co for o in obs for v in o.data.vertices];return Vector([min(v[i] for v in vs) for i in range(3)]),Vector([max(v[i] for v in vs) for i in range(3)])
def fbx(obs,path):
 if bpy.context.object and bpy.context.object.mode!='OBJECT':bpy.ops.object.mode_set(mode='OBJECT')
 bpy.ops.object.select_all(action='DESELECT')
 for o in obs:o.select_set(True)
 bpy.context.view_layer.objects.active=obs[0]
 bpy.ops.export_scene.fbx(filepath=str(path),use_selection=True,object_types={'MESH'},use_mesh_modifiers=True,add_leaf_bones=False,bake_anim=False,axis_forward='Y',axis_up='Z',use_space_transform=False,apply_unit_scale=True,path_mode='ABSOLUTE')
for item in manifest:
 if item.get('error'):continue
 try:
  id=item['id'];bpy.ops.wm.open_mainfile(filepath=item['file'],load_ui=False,use_scripts=False);dest=exports/id;dest.mkdir(exist_ok=True);scene=bpy.context.scene;scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGB';scene.render.image_settings.color_depth='8';scene.view_settings.view_transform='Raw'
  sources=[o for o in bpy.data.objects if o.type=='MESH' and not o.hide_render and not o.name.startswith(('wdg_','Sphere_stash'))]
  if id=='old_military_crate':sources=[o for o in sources if o.name.endswith('_a')]
  if id=='book_encyclopedia_set_01':sources=sources[:1]
  rec={'id':id,'source':item['source'],'materials':{},'files':{}}
  for mat in {s.material for o in sources for s in o.material_slots if s.material}:
   maps={}
   for node in mat.node_tree.nodes if mat.use_nodes else []:
    if node.type!='TEX_IMAGE' or not node.image:continue
    im=node.image;src=pathlib.Path(bpy.path.abspath(im.filepath).replace('\\','/'));name=src.name
    if not src.exists():continue
    kind=next((k for k in ['diff','nor_gl','nor_dx','rough','metal','emissive','alpha','ao'] if '_'+k in name.lower()),None)
    if not kind:continue
    target=dest/(clean(src.stem)+('.png' if src.suffix.lower()=='.exr' else src.suffix.lower()))
    if not target.exists():
     if src.suffix.lower()=='.exr':im.save_render(str(target),scene=scene)
     else:shutil.copyfile(src,target)
    maps[kind]=str(target)
   rec['materials'][mat.name]=maps
  dg=bpy.context.evaluated_depsgraph_get();obs=[]
  for src in sources:
   me=bpy.data.meshes.new_from_object(src.evaluated_get(dg),depsgraph=dg);me.transform(src.matrix_world);o=bpy.data.objects.new('Export_'+src.name,me);scene.collection.objects.link(o);obs.append(o)
  lo,hi=bounds(obs);shift=Vector(((lo.x+hi.x)/2,(lo.y+hi.y)/2,lo.z))
  for o in obs:o.data.transform(Matrix.Translation(-shift))
  lo,hi=bounds(obs);rec['bounds_cm']={'min':[v*100 for v in lo],'max':[v*100 for v in hi]};rec['dimensions_cm']=[v*100 for v in (hi-lo)]
  rec['files']['full']=str(dest/('SM_'+id+'.fbx'));fbx(obs,rec['files']['full'])
  body=list(obs);moving=[];pivot=None;motion=None
  if id=='utility_box_01':
   o=obs[0];adj=[[] for v in o.data.vertices]
   for e in o.data.edges:a,b=e.vertices;adj[a].append(b);adj[b].append(a)
   seen=set();selected=set()
   for i in range(len(adj)):
    if i in seen:continue
    todo=[i];seen.add(i);island=[]
    while todo:
     j=todo.pop();island.append(j)
     for k in adj[j]:
      if k not in seen:seen.add(k);todo.append(k)
    vs=[o.data.vertices[j].co+shift for j in island]
    if max(v.y for v in vs)<=-.1699 and min(v.z for v in vs)>.139 and max(v.z for v in vs)<1.069:selected.update(island)
   def subset(src,keep,name):
    me=src.data.copy();bm=bmesh.new();bm.from_mesh(me);bm.verts.ensure_lookup_table();faces=[f for f in bm.faces if all(v.index in selected for v in f.verts)==keep];bmesh.ops.delete(bm,geom=[f for f in bm.faces if f not in faces],context='FACES');bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS');bm.to_mesh(me);bm.free();obj=bpy.data.objects.new(name,me);scene.collection.objects.link(obj);return obj
   moving=[subset(o,True,'Door')];body=[subset(o,False,'CabinetBody')];pivot=Vector((.2418,-.17,.15))-shift;motion=0
  elif id=='metal_office_desk':
   moving=[o for o in obs if '_drawer_' in o.name];body=[o for o in obs if o not in moving];pivot=Vector((0,0,0));motion=2
  elif id in ['old_military_crate','medical_box','wooden_crate_02','metal_toolbox','metal_tool_chest','power_box_01']:
   moving=[o for o in obs if ('_lid' in o.name.lower() or id=='power_box_01' and '_door' in o.name.lower()) and 'hinge_chest' not in o.name];body=[o for o in obs if o not in moving]
   if moving:
    ml,mh=bounds(moving);pivot=Vector((0,mh.y,ml.z));motion=1
    if id=='power_box_01':pivot=Vector((ml.x,ml.y,ml.z));motion=0
  if moving and body:
   rec['pivot_cm']=[v*100 for v in pivot];rec['motion']=motion;rec['angle']=100 if motion==0 else -100
   for label,objects in [('body',body),('moving',moving)]:rec['files'][label]=str(dest/('SM_'+id+'_'+label+'.fbx'));fbx(objects,rec['files'][label])
  out.append(rec);json.dump(out,open(R/'free-model-export-manifest.json','w'),indent=2);print('EXPORTED',id,flush=True)
 except Exception:out.append({'id':item['id'],'error':traceback.format_exc()});json.dump(out,open(R/'free-model-export-manifest.json','w'),indent=2);print('ERROR',item['id'],traceback.format_exc(),flush=True)

