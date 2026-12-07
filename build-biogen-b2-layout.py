import pathlib,json,traceback,unreal as u
root=pathlib.Path('C:/Users/vk285/Documents/New folder')
source=(root/'build-biogen-reception.py').read_text(encoding='utf-8-sig').split('\ntry:\n    build()')[0]
exec(compile(source,'layout-helpers','exec'))
report={'placed':{}}
# Rectangles use south as negative Y. Stair rise follows the indicated axis.
rooms=[
 ('01 Main Entrance',-240,240,-2450,-1640,-204),
 ('03 Locker and Decontamination',-1050,240,1640,2600,0),
 ('04 Staff Dormitory',-2700,-1550,1800,3200,0),
 ('05 Mess and Common Area',-2400,-650,3590,4630,0),
 ('06 Utility and Maintenance',-2800,-1330,-750,600,0),
 ('07 Medical Research',840,2320,6160,7040,408),
 ('08 Water Containment',620,2450,4660,5680,204),
 ('09 Chemical Storage',1230,2200,7390,8020,408),
 ('10 Secondary Research Lab',200,1500,8060,9380,408),
 ('11 Animal Observation',-2500,-560,5220,6820,204),
 ('12 Secret Research Chamber',-2500,-510,7340,8940,408),
 ('13 Equipment Workshop',1290,2430,1600,2600,0),
 ('13 Workshop Support Bay',1290,2430,2770,3460,0),
]
links=[
 ('West utility connector',-1330,-900,-370,-30,0),
 ('Utility to dormitory',-2270,-1930,600,1800,0),
 ('Dormitory to decontamination',-1550,-1050,2010,2350,0),
 ('Dormitory to mess',-2180,-1840,3200,3590,0),
 ('Reception north junction',-240,240,1160,1640,0),
 ('Reception service connector',240,950,1160,1500,0),
 ('Service spine',950,1290,1160,4180,0),
 ('Mess cross connector',-650,950,3830,4170,0),
 ('Observation to water bridge',-560,620,5320,5660,204),
 ('Medical to chemical connector',1550,1890,7040,7390,408),
 ('Main to secondary research bridge',-510,200,8230,8570,408),
]
stairs=[
 ('Entrance stair',-240,240,-1640,-1160,-204,0),
 ('Mess to observation stair',-2170,-1830,4630,5220,0,204),
 ('Service to water stair',950,1290,4180,4660,0,204),
 ('Water to medical stair',1510,1850,5680,6160,204,408),
 ('Observation to main research stair',-1700,-1300,6820,7340,204,408),
]
existing=[('02 Reception',-900,900,-800,800,0),('02 South stub',-240,240,-1160,-800,0),('02 North stub',-240,240,800,1160,0)]

def run():
 assert levels.load_level(level)
 old={a.get_actor_label():a for a in actors.get_all_level_actors()}
 assert 'Visitor reception' in old
 assert not any(str(a.get_folder_path()).startswith('B2 Layout') for a in old.values())
 wall=starter('Architecture/Wall_400x400')
 floor=starter('Architecture/Floor_400x400')
 tile=starter('Materials/M_Concrete_Tiles')
 concrete=starter('Materials/M_Concrete_Panels')
 ceiling=starter('Materials/M_Concrete_Poured')
 def place(asset,label,group,x,y,z,dimensions,material):
  a=mesh(asset,label,group,x,y,z,dimensions,material=material)
  a.set_folder_path('B2 Layout/'+group)
  return a
 def block(rect,z,top,asset,material,suffix,group=None):
  name,x0,x1,y0,y1=rect[:5]
  return place(asset,name+' '+suffix,group or name,(x0+x1)/2,(y0+y1)/2,z,(x1-x0,y1-y0,top-z),material)
 # Open a 3.4 m west connection through the one affected reception wall bay.
 west=old['Concrete side -1 bay 2']
 assert actors.destroy_actor(west)
 for i,(lo,hi) in enumerate([(-400,-370),(-30,0)]):
  a=place(wall,'Reception west jamb '+str(i),'02 Connection',-915,(lo+hi)/2,0,(30,hi-lo,500),concrete)
 block(('Reception west header',-930,-900,-370,-30),300,500,wall,concrete,'lintel','02 Connection')
 column=old['Perimeter column -1 -210']
 p=column.get_actor_location()
 column.set_actor_location(p+u.Vector(0,-176,0),False,False)
 # Shared boundaries are open. Exterior edges receive wall segments.
 all_rects=rooms+links+stairs+existing
 xs=sorted({v for r in all_rects for v in r[1:3]})
 ys=sorted({v for r in all_rects for v in r[3:5]})
 def occupied(x,y):
  return any(x0<=x<x1 and y0<=y<y1 for _,x0,x1,y0,y1,*_ in all_rects)
 def edges(rect,base,top):
  name,x0,x1,y0,y1=rect[:5]
  for horizontal,fixed,a,b,direction,cuts in [
   (True,y0,x0,x1,-1,xs),(True,y1,x0,x1,1,xs),
   (False,x0,y0,y1,-1,ys),(False,x1,y0,y1,1,ys)]:
   points=[v for v in cuts if a<=v<=b]
   spans=[]
   for lo,hi in zip(points,points[1:]):
    middle=(lo+hi)/2
    outside=(middle,fixed+direction*.5) if horizontal else (fixed+direction*.5,middle)
    if not occupied(*outside):
     if spans and spans[-1][1]==lo:spans[-1]=(spans[-1][0],hi)
     else:spans.append((lo,hi))
   for lo,hi in spans:
    center=(lo+hi)/2
    x,y=(center,fixed+direction*15) if horizontal else (fixed+direction*15,center)
    dims=(hi-lo,30,top-base) if horizontal else (30,hi-lo,top-base)
    place(wall,f'{name} wall {fixed} {lo}',name,x,y,base,dims,concrete)
 for rect in rooms+links:
  name,x0,x1,y0,y1,z=rect
  block(rect,z-24,z,floor,tile,'floor')
  block(rect,z+500,z+524,floor,ceiling,'roof')
  edges(rect,z,z+500)
 for rect in stairs:
  name,x0,x1,y0,y1,low,high=rect
  for i in range(12):
   start=y0+(y1-y0)*i/12
   end=y0+(y1-y0)*(i+1)/12
   block((name,x0,x1,start,end),low-24,low+(high-low)*(i+1)/12,floor,tile,f'tread {i+1:02}')
  block(rect,high+500,high+524,floor,ceiling,'roof')
  edges(rect,low,high+500)
  # Close the height difference over the low landing, retaining full headroom.
  block((name,x0,x1,y0-12,y0+12),low+500,high+500,wall,concrete,'upper bulkhead')
 # Keep the layout visible in Lit view while testing a floor plan without set dressing.
 for name,x0,x1,y0,y1,*z in rooms+links+stairs:
  zz=max(z)
  a=actors.spawn_actor_from_class(u.PointLight,u.Vector((x0+x1)/2,(y0+y1)/2,zz+420))
  a.set_actor_label(name+' layout light')
  a.set_folder_path('B2 Layout/Layout Lighting')
  c=a.point_light_component
  c.set_editor_property('mobility',u.ComponentMobility.MOVABLE)
  c.set_intensity(1150)
  c.set_attenuation_radius(max(600,min(1600,(x1-x0+y1-y0)/2)))
 # Confirm collision support, connector clearance and stair riser spacing.
 ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
 w=ed.get_editor_world()
 def trace(x,y,z1,z2):
  return u.SystemLibrary.line_trace_single(w,u.Vector(x,y,z1),u.Vector(x,y,z2),u.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[],u.DrawDebugTrace.NONE)
 report['floors']={n:bool(trace((a+b)/2,(c+d)/2,z+40,z-40)) for n,a,b,c,d,z in rooms+links}
 report['stairs']={n:sum(bool(trace((a+b)/2,c+(d-c)*(i+.5)/12,lo+(hi-lo)*(i+1)/12+8,lo+(hi-lo)*(i+1)/12-8)) for i in range(12)) for n,a,b,c,d,lo,hi in stairs}
 report['west_clear']=u.SystemLibrary.line_trace_single(w,u.Vector(-1180,-200,120),u.Vector(-810,-200,120),u.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[],u.DrawDebugTrace.NONE) is None
 ed.set_level_viewport_camera_info(u.Vector(0,3400,11600),u.Rotator(pitch=-90,yaw=90))
 report['saved']=levels.save_current_level()
 assert report['saved']
 (root/'Biogen_B2_layout.json').write_text(json.dumps({'rooms':rooms+existing[:1],'connectors':links,'stairs':stairs,'checks':report},indent=2))
try:
 run()
except Exception:
 (root/'Biogen_B2_layout_error.txt').write_text(traceback.format_exc())
 raise


