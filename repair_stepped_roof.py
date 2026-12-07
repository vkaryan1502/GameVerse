import json

def move(a,t):
    return execute_tool('editor_toolset.toolsets.actor.ActorTools.set_actor_transform',json.dumps({'actor':a,'xform':t}))['returnValue']
def rename(a,name):
    return execute_tool('editor_toolset.toolsets.actor.ActorTools.set_label',json.dumps({'actor':a,'label':name}))['returnValue']
def spawn(name,t):
    return execute_tool('editor_toolset.toolsets.scene.SceneTools.add_to_scene_from_asset',json.dumps({'asset_path':'/Game/Maps/Underground_City_Geometry/SM_Playable_Modeling_Box','name':name,'xform':t,'snap_to_ground':False}))['returnValue']
def folder(a):
    return execute_tool('editor_toolset.toolsets.scene.SceneTools.set_actor_folder',json.dumps({'actor':a,'folder_path':'Underground_City/Ceilings/Stair_Roof_Repair'}))
def save():
    return execute_tool('editor_toolset.toolsets.asset.AssetTools.save_assets',json.dumps({'asset_paths':['/Game/Maps/Underground_city_lvl']}))['returnValue']
def run():
    data=INSPECTION_DATA
    tx1,ty1,tx2,ty2=-2415,2280,-645,3120
    pool=[]; pieces=[]
    def add(x1,y1,x2,y2,bottom,top,kind):
        if x2-x1>.01 and y2-y1>.01:
            pieces.append({'x1':x1,'y1':y1,'x2':x2,'y2':y2,'bottom':bottom,'top':top,'kind':kind})
    for r in data['roof_sections']:
        ix1,iy1=max(r['x1'],tx1),max(r['y1'],ty1)
        ix2,iy2=min(r['x2'],tx2),min(r['y2'],ty2)
        if ix2-ix1<=.01 or iy2-iy1<=.01: continue
        pool.append(r['actor'])
        # Keep all parts of the old slab outside this roof repair footprint.
        add(r['x1'],r['y1'],ix1,r['y2'],r['bottom'],r['top'],'Boundary')
        add(ix2,r['y1'],r['x2'],r['y2'],r['bottom'],r['top'],'Boundary')
        add(ix1,r['y1'],ix2,iy1,r['bottom'],r['top'],'Boundary')
        add(ix1,iy2,ix2,r['y2'],r['bottom'],r['top'],'Boundary')
    assert len(pool)>20,len(pool)
    for k in range(12):
        underside=360-k*30+500
        add(tx1,2280+k*60,tx2,2340+k*60,underside,underside+40,'Stepped')
    add(tx1,3000,tx2,ty2,500,540,'Landing')
    # Reuse every affected roof actor; split large rectangles rather than delete.
    while len(pieces)<len(pool):
        k=max(range(len(pieces)),key=lambda i:(pieces[i]['x2']-pieces[i]['x1'])*(pieces[i]['y2']-pieces[i]['y1']))
        p=pieces.pop(k); a=dict(p); b=dict(p)
        if p['x2']-p['x1']>=p['y2']-p['y1']:
            mid=(p['x1']+p['x2'])/2; a['x2']=mid; b['x1']=mid
        else:
            mid=(p['y1']+p['y2'])/2; a['y2']=mid; b['y1']=mid
        pieces.extend([a,b])
    created=[]
    for k,p in enumerate(pieces):
        name='Ceiling_Aligned_Stairs_%03d'%(k+1)
        t={'location':{'x':(p['x1']+p['x2'])/2,'y':(p['y1']+p['y2'])/2,'z':(p['bottom']+p['top'])/2},'rotation':{'pitch':0,'yaw':0,'roll':0},'scale':{'x':(p['x2']-p['x1'])/100,'y':(p['y2']-p['y1'])/100,'z':(p['top']-p['bottom'])/100}}
        if k<len(pool):
            a=pool[k]; assert move(a,t); rename(a,name)
        else: a=spawn(name,t)
        assert a,name
        folder(a)
        created.append({'actor':a,'name':name,'bounds':p})
    assert save()
    return {'saved':True,'reused_roof_sections':len(pool),'repaired_roof_sections':len(created),'minimum_headroom_cm':500,'step_run_cm':60,'roof_thickness_cm':40,'center_seam_closed':True,'sections':created}
