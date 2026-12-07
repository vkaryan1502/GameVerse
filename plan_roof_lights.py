import json, math

def find_all():
    return execute_tool('editor_toolset.toolsets.scene.SceneTools.get_actors_in_folder',json.dumps({'folder_path':'Underground_City','recursive':True}))['returnValue']
def label(a):
    return execute_tool('editor_toolset.toolsets.actor.ActorTools.get_label',json.dumps({'actor':a}))['returnValue']
def transform(a):
    return execute_tool('editor_toolset.toolsets.actor.ActorTools.get_actor_transform',json.dumps({'actor':a}))['returnValue']
def run():
    sources=[]
    for a in find_all():
        name=label(a)
        if not name.startswith(('Floor_','Stair_')): continue
        t=transform(a); p=t['location']; s=t['scale']
        dx,dy,dz=abs(s['x'])*100,abs(s['y'])*100,abs(s['z'])*100
        assert abs(t['rotation']['pitch'])<.01 and abs(t['rotation']['roll'])<.01
        sources.append({'name':name,'x1':p['x']-dx/2,'y1':p['y']-dy/2,'x2':p['x']+dx/2,'y2':p['y']+dy/2,'top':p['z']+dz/2})
    assert len(sources)>80,len(sources)
    xs=sorted(set(v for r in sources for v in (r['x1'],r['x2'])))
    ys=sorted(set(v for r in sources for v in (r['y1'],r['y2'])))
    cells={}
    for i in range(len(xs)-1):
        for j in range(len(ys)-1):
            x,y=(xs[i]+xs[i+1])/2,(ys[j]+ys[j+1])/2
            heights=[r['top'] for r in sources if r['x1']<x<r['x2'] and r['y1']<y<r['y2']]
            if heights: cells[i,j]=max(heights)+400
    # Merge adjacent ceiling cells into rectangular slabs without overlaps.
    roof_rects=[]; active={}
    for j in range(len(ys)-1):
        runs=[]; i=0
        while i<len(xs)-1:
            if (i,j) not in cells: i+=1; continue
            z=cells[i,j]; lo=i; i+=1
            while i<len(xs)-1 and cells.get((i,j))==z: i+=1
            runs.append((lo,i,z))
        keys=set(runs)
        for key in list(active):
            if key not in keys:
                lo,hi,z=key; start,end=active.pop(key)
                roof_rects.append([xs[lo],ys[start],xs[hi],ys[end],z])
        for key in runs:
            if key in active: active[key][1]=j+1
            else: active[key]=[j,j+1]
    for (lo,hi,z),(start,end) in active.items(): roof_rects.append([xs[lo],ys[start],xs[hi],ys[end],z])
    ceilings=[]
    for k,(x1,y1,x2,y2,z) in enumerate(roof_rects):
        ceilings.append(['Ceiling_%03d'%(k+1),(x1+x2)/2,(y1+y2)/2,z+20,x2-x1,y2-y1,40])
    def floor_at(x,y):
        tops=[r['top'] for r in sources if r['x1']-.01<=x<=r['x2']+.01 and r['y1']-.01<=y<=r['y2']+.01]
        assert tops,(x,y)
        return max(tops)
    lights=[]; groups={}
    for r in sources:
        if r['name'].startswith('Stair_'):
            name=r['name'][6:].rsplit('_',1)[0]
            groups.setdefault(name,[]).append(r)
        else:
            name=r['name'][6:]
            dx=r['x2']-r['x1']; dy=r['y2']-r['y1']
            nx=max(1,int(math.ceil(dx/1050))); ny=max(1,int(math.ceil(dy/1050)))
            for j in range(ny):
                for i in range(nx):
                    x=r['x1']+dx*(i+.5)/nx; y=r['y1']+dy*(j+.5)/ny
                    lights.append(['Light_%s_%02d'%(name,j*nx+i+1),'Rooms/'+name,x,y,floor_at(x,y)+280,8000,1100])
    for name,rs in groups.items():
        x1=min(r['x1'] for r in rs); y1=min(r['y1'] for r in rs)
        x2=max(r['x2'] for r in rs); y2=max(r['y2'] for r in rs)
        nx=max(1,int(math.ceil((x2-x1)/950))); ny=max(1,int(math.ceil((y2-y1)/950)))
        for j in range(ny):
            for i in range(nx):
                x=x1+(x2-x1)*(i+.5)/nx; y=y1+(y2-y1)*(j+.5)/ny
                lights.append(['Light_%s_%02d'%(name,j*nx+i+1),'Corridors/'+name,x,y,floor_at(x,y)+280,6500,1050])
    return {'ceilings':ceilings,'lights':lights,'sources':sources,'ceiling_headroom_cm':400,'ceiling_thickness_cm':40,'covered_floor_sections':len(sources),'lit_space_groups':len(set(l[1] for l in lights))}
