import json, math

def run():
    data=PLAN_DATA
    rects=data['rects']
    fixed={
        'Upper_Main':480, 'Upper_Right_Annex':600,
        'Central_Hall':240,
        'Hall_North_West_Recess':240,'Hall_North_East_Recess':240,
        'Hall_West_North_Wing':240,'Hall_West_South_Wing':240,
        'Hall_East_North_Wing':240,'Hall_East_South_Wing':240,
        'Left_Middle_Link':240,'Left_Middle_Chamber':240,
        'East_Hall_Down_Link':240,
        'Right_Main_Chamber':120,'Right_Upper_Chamber':240,
        'Right_Upper_Nook':360,
        'Lower_West_Chamber':120,
    }
    # name: axis, height at min coordinate, height at max, count, stair run.
    stairs={
        'Main_Stair_Plan_Link':('y',480,240,10,720),
        'Upper_Annex_Link':('x',480,600,5,320),
        'East_Hall_Across_Link':('x',240,120,5,320),
        'Right_Upper_Link':('y',240,120,5,320),
        'Right_Upper_Nook_Link':('y',360,240,5,360),
        'Sleeping_Entry':('y',240,0,10,420),
        'Left_Middle_South_Link':('y',240,0,10,360),
        'Right_Main_South_Link':('y',120,0,5,320),
        'Sleeping_South_Link':('y',0,120,5,320),
        'Lower_West_East_Link':('x',120,0,5,320),
        'Entrance_Steps':('y',0,-60,2,120),
    }
    fixed={name:height*1.2 for name,height in fixed.items()}
    stairs={name:((axis,h0*1.2,h1*1.2,int(round(n*1.2)),run) if name!='Entrance_Steps' else (axis,h0,h1,n,run)) for name,(axis,h0,h1,n,run) in stairs.items()}
    fixed={name:height*1.25 for name,height in fixed.items()}
    stairs={name:((axis,h0*1.25,h1*1.25,n,run) if name!='Entrance_Steps' else (axis,h0,h1,n,run)) for name,(axis,h0,h1,n,run) in stairs.items()}
    rects.append(['Entrance_Steps','Corridors',630,7200,1590,7320])
    for r in rects:
        if r[0] in stairs:
            axis=stairs[r[0]][0]
            if axis=='y':
                mid=(r[2]+r[4])/2; half=(r[4]-r[2])*.75
                r[2],r[4]=mid-half,mid+half
            else:
                mid=(r[3]+r[5])/2; half=(r[5]-r[3])*.75
                r[3],r[5]=mid-half,mid+half
    index={r[0]:r for r in rects}
    def height(r,x,y):
        name=r[0]
        if name not in stairs: return fixed.get(name,0)
        axis,h0,h1,n,run=stairs[name]
        coord=x if axis=='x' else y
        lo=r[2] if axis=='x' else r[3]
        # Ascending: first tread is one rise above the low landing.
        # Descending: first tread remains at the upper landing height.
        k=min(n,max(0,int((coord-lo)/(run/n))))
        if h1>h0: k=min(n,k+1)
        return h0+(h1-h0)*k/n
    specs=[]; checks=[]; flights=[]
    def slab(name,folder,x1,y1,x2,y2,top,bottom=-60):
        assert top>bottom,(name,top,bottom)
        specs.append([name,folder,(x1+x2)/2,(y1+y2)/2,(top+bottom)/2,x2-x1,y2-y1,top-bottom])
        checks.append([name,(x1+x2)/2,(y1+y2)/2,top])
    for r in rects:
        name,g,x1,y1,x2,y2=r
        if name not in stairs:
            slab('Floor_'+name,'Floors/'+g,x1,y1,x2,y2,fixed.get(name,0))
            continue
        axis,h0,h1,n,run=stairs[name]
        lo=x1 if axis=='x' else y1
        hi=x2 if axis=='x' else y2
        cuts=[lo+i*run/n for i in range(n+1)]
        if cuts[-1]<hi: cuts.append(hi)
        for k in range(len(cuts)-1):
            a,b=cuts[k:k+2]
            xx1,yy1,xx2,yy2=(a,y1,b,y2) if axis=='x' else (x1,a,x2,b)
            top=height(r,(xx1+xx2)/2,(yy1+yy2)/2)
            # The entrance joins terrain at -60; all other bases start at -50.
            bottom=-110 if name=='Entrance_Steps' else -60
            slab('Stair_%s_%02d'%(name,k+1),'Stairs/'+name,xx1,yy1,xx2,yy2,top,bottom)
        flights.append({'name':name,'low':min(h0,h1),'high':max(h0,h1),'risers':n,'riser_cm':abs(h1-h0)/n,'tread_cm':run/n})
    xs=set(v for r in rects for v in (r[2],r[4]))
    ys=set(v for r in rects for v in (r[3],r[5]))
    for name,(axis,h0,h1,n,run) in stairs.items():
        r=index[name]; lo=r[2] if axis=='x' else r[3]
        (xs if axis=='x' else ys).update(lo+i*run/n for i in range(n+1))
    xs=sorted(xs); ys=sorted(ys)
    cells={}
    for i in range(len(xs)-1):
        for j in range(len(ys)-1):
            x,y=(xs[i]+xs[i+1])/2,(ys[j]+ys[j+1])/2
            owner=next((r for r in rects if r[2]<x<r[4] and r[3]<y<r[5]),None)
            if owner: cells[i,j]=(owner,height(owner,x,y))
    edges={}
    for (i,j),(r,z) in cells.items():
        for orient,axis,lo,hi,neighbor,sign in [('H',ys[j],xs[i],xs[i+1],(i,j-1),-1),('H',ys[j+1],xs[i],xs[i+1],(i,j+1),1),('V',xs[i],ys[j],ys[j+1],(i-1,j),-1),('V',xs[i+1],ys[j],ys[j+1],(i+1,j),1)]:
            if neighbor not in cells:
                if r[0]=='Entrance_Steps' and orient=='H' and abs(axis-r[5])<.01: continue
                edges.setdefault((orient,axis,sign,r[1],z),[]).append((lo,hi))
    wallnum=0
    for (orient,axis,sign,g,z),intervals in edges.items():
        intervals.sort(); merged=[]
        for lo,hi in intervals:
            if merged and abs(merged[-1][1]-lo)<.01: merged[-1]=(merged[-1][0],hi)
            else: merged.append((lo,hi))
        for lo,hi in merged:
            wallnum+=1
            x,y,dx,dy=((lo+hi)/2,axis+sign*15,hi-lo,30) if orient=='H' else (axis+sign*15,(lo+hi)/2,30,hi-lo)
            specs.append(['Wall_Elevated_%s_%03d'%(g,wallnum),'Walls/'+g,x,y,z+200,dx,dy,400])
    # Check that every adjacent walkable region differs by at most one riser.
    bad=[]; seen=set(); pending=[next(iter(cells))]
    while pending:
        p=pending.pop()
        if p in seen: continue
        seen.add(p); i,j=p
        for q in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)):
            if q in cells:
                delta=abs(cells[p][1]-cells[q][1])
                if delta>30.01: bad.append([cells[p][0][0],cells[q][0][0],delta])
                elif q not in seen: pending.append(q)
    assert not bad,bad[:12]
    assert len(seen)==len(cells),'Unreachable elevation component'
    assert all(f['riser_cm']<=30 and f['tread_cm']>=30 for f in flights)
    # Reuse all existing box actors by subdividing collinear wall boxes.
    while len(specs)<482:
        k=max((i for i,s in enumerate(specs) if s[0].startswith('Wall_')),key=lambda i:max(specs[i][5:7]))
        s=specs.pop(k); a=list(s); b=list(s)
        a[0]+='_A'; b[0]+='_B'
        if s[5]>s[6]:
            a[2]-=s[5]/4; b[2]+=s[5]/4; a[5]=b[5]=s[5]/2
        else:
            a[3]-=s[6]/4; b[3]+=s[6]/4; a[6]=b[6]=s[6]/2
        specs.extend([a,b])
    return {'specs':specs,'checks':checks,'flights':flights,'fixed':fixed,'count':len(specs),'wall_count':wallnum,'all_elevation_regions_connected':True}
