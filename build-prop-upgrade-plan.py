import json,re,math,collections
R='C:/Users/vk285/Documents/New folder/';A=json.load(open(R+'storage-upgrade-before.json'));by={a['label']:a for a in A};plans=[];used=set()
def add(key,names,model,kind='storage',dims=None,pos=None,yaw=None,label=None,angle=None):
 names=list(dict.fromkeys(n for n in names if n in by and n not in used))
 if not names:return
 a=by[key];lo=a['min'];hi=a['max'];w,d,h=[hi[i]-lo[i] for i in range(3)];dims=dims or [abs(v)*100 for v in a['scale']];pos=pos or [a['location'][0],a['location'][1],lo[2]];yaw=a['rotation'][1] if yaw is None else yaw
 plans.append({'key':key,'sources':names,'model':model,'kind':kind,'dimensions':dims,'position':pos,'yaw':yaw,'label':label or re.sub('_',' ',key[4:]),'angle_limit':angle});used.update(names)
def prefix(pre):return [n for n in by if n.startswith(pre)]
for n in by:
 if n.endswith('_Doors') and n[:-6]+'_Body' in by:
  pre=n[:-6];a=by[pre+'_Body'];names=prefix(pre+'_');extras=[]
  if pre=='R06_Server_Rack_A':extras=prefix('R06_Server_Vent_0_')+prefix('R06_Server_Status_0_')
  if pre=='R06_Server_Rack_B':extras=prefix('R06_Server_Vent_1_')+prefix('R06_Server_Status_1_')
  if pre=='R08_Specimen_Refrigerator':extras=['R08_Fridge_Status','R08_Cold_Label']
  if pre=='R08_Chemical_Cabinet':extras=['R08_Chemical_Label']
  if pre.startswith('R09_Filing_Cabinet'):extras=prefix('R09_File_Drawer_'+str(round(a['location'][0]))+'_')
  if pre.startswith('R10_Staff_Locker_'):extras=['R10_Locker_ID_'+pre[-1]]
  if pre.startswith('R12_Sterile_Storage_'):extras=['R12_Cabinet_Label_'+('0' if pre[-1]=='A' else '1')]
  add(pre+'_Body',names+extras,'utility_box_01',label=re.sub('_',' ',pre[4:]))
for i in range(4):
 n='R01_Storage_'+str(i);names=[n,'R01_Storage_Door_'+str(i),'R01_Storage_Handle_'+str(i),'R01_Storage_ID_'+str(i)]+prefix('R01_Storage_Vent_'+str(i)+'_');add(n,names,'utility_box_01',label='Archive Cabinet')
for n in list(by):
 if re.match(r'R01_Ref_Service_(West|East)_[ABC]_Body$',n):
  a=by[n];pre=n[:-4];west='_West_' in n;size=[a['max'][i]-a['min'][i] for i in range(3)];add(n,prefix(pre),'utility_box_01',dims=[size[1],size[0],size[2]+10],pos=[a['location'][0],a['location'][1],a['min'][2]-10],yaw=-90 if west else 90,label='Service Cabinet')
for n in list(by):
 if re.match(r'R01_(West|East)_Equipment_Case_\d+$',n):
  pre=n.split('_Equipment_Case_')[0];i=n.rsplit('_',1)[1];add(n,[n,pre+'_Case_Trim_'+i],'old_military_crate',label='Equipment Case')
 elif n=='R03_Abandoned_Transport_Case':add(n,[n],'old_military_crate',label='Transport Case')
 elif n=='R04_Medical_Crate':add(n,[n,'R04_Medical_Marking','R04_Medical_Marking_Vertical'],'medical_box',label='Medical Supply Crate')
 elif n=='R04_Toolbox':add(n,[n,n+'_Lid'],'metal_toolbox',label='Toolbox')
 elif n=='R04_Damaged_Packing_Case':add(n,[n,'R04_Broken_Case_Flap'],'wooden_crate_02',label='Packing Crate')
 elif re.match(r'R05_Transport_Crate_\d+$',n):
  i=n[-1];add(n,[n]+prefix('R05_Crate_Vent_'+i+'_')+['R05_Crate_Handle_'+i],'wooden_crate_02',label='Transport Crate')
 elif n=='R08_Evacuation_Case':add(n,[n,n+'_Lid'],'old_military_crate',label='Evacuation Case')
 elif re.match(r'R08_Instrument_Case_\d+_-?\d+$',n):add(n,[n,n.replace('Instrument_Case_','Instrument_Case_Label_')],'medical_box',label='Instrument Case',angle=25)
 elif n=='R09_Archive_Box':add(n,[n],'wooden_crate_02',label='Archive Crate')
 elif re.match(r'R10_Bunk_\d+_Personal_Locker$',n):add(n,[n,n.replace('_Personal_Locker','_Locker_Handle')],'metal_toolbox',label='Personal Locker')
 elif n=='R10_Emergency_Supply_Crate':add(n,[n,'R10_Supply_Cross_Horizontal','R10_Supply_Cross_Vertical'],'medical_box',label='Emergency Supplies')
 elif re.match(r'R04_Supply_Box_\d+_\d+_-?\d+$',n):add(n,[n,n.replace('Supply_Box_','Packing_Tape_')],'wooden_crate_02',label='Supply Box',angle=20)
 elif re.match(r'R14_Parts_Bin_\d+_\d+$',n):add(n,[n,n.replace('Parts_Bin_','Bin_Label_')],'metal_toolbox',label='Parts Box',angle=35)
# Replace workstation bodies with the imported desk and working drawers, retaining surface equipment.
for n,a in by.items():
 if not (n.endswith('_Worktop') or n in ['R08_Lab_Bench_Top','R08_Instrument_Bench_Top','R14_Repair_Bench_Top','R14_Assembly_Bench_Top']):continue
 pre=n.rsplit('_',1)[0];names=[n]+[k for k in by if k.startswith(pre+'_') and any(t in k[len(pre)+1:] for t in ['Base','Pedestal','Drawer']) and 'Sample_Base' not in k];basez=min(by[k]['min'][2] for k in names);dims=[abs(a['scale'][0])*100,abs(a['scale'][1])*100,a['max'][2]-basez];yaw=a['rotation'][1]
 if n.startswith('R01_'):
  dims[0],dims[1]=dims[1],dims[0];yaw=-90 if '_West_' in n else 90
 add(n,names,'metal_office_desk',dims=dims,pos=[a['location'][0],a['location'][1],basez],yaw=yaw,label='Workstation Drawers')
# Static prop substitutions throughout the whole level.
for n,a in by.items():
 if n in used or not a['components']:continue
 meshes=[c['mesh'] or '' for c in a['components']]
 if any(m.endswith('/SM_Chair.SM_Chair') for m in meshes):
  lo,hi=a['min'],a['max'];sz=[hi[i]-lo[i] for i in range(3)];yaw=a['rotation'][1];
  if abs(math.sin(math.radians(yaw)))>.5:sz[0],sz[1]=sz[1],sz[0]
  add(n,[n],'SchoolChair_01','static',dims=sz,pos=[(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]],yaw=yaw-90)
 elif re.match(r'R04_Floor_Barrel_\d+$',n):add(n,[n,n.replace('Floor_Barrel_','Barrel_Rim_')],'Barrel_01','static')
 elif re.match(r'R04_Chemical_Drum_',n):add(n,[n,n.replace('Chemical_Drum_','Drum_Cap_')],'Barrel_02','static')
 elif n in ['R05_Cleaning_Water_Drum','R10_Thermos']:add(n,[n],'Barrel_02' if 'Drum' in n else 'bleach_bottle','static')
 elif re.match(r'R07_Chemical_Drum_\d+$',n):add(n,[n,n.replace('Chemical_Drum_','Chemical_Cap_')],'Barrel_01','static')
 elif re.match(r'R07_Storage_Tank_\d+$',n):add(n,[n,n.replace('Storage_Tank_','Tank_Collar_'),n.replace('Storage_Tank_','Tank_Status_')],'propane_tank','static')
 elif re.match(r'R09_Bound_Record_\d+_\d+$',n):add(n,[n],'book_encyclopedia_set_01','static')
 elif re.match(r'R12_Abandoned_Tool_\d+$',n):add(n,[n],'adjustable_wrench','static')
 elif re.match(r'R14_Rack_Handle_\d+$',n):add(n,[n,n.replace('Handle','Ring')],'pipe_wrench','static')
 elif re.match(r'R13_Tool_Handle_\d+$',n):add(n,[n,n.replace('Handle','Head')],'adjustable_wrench','static')
 elif re.match(r'R14_Hammer_Handle_\d+$',n):add(n,[n,n.replace('Handle','Head')],'adjustable_wrench','static')
 elif n=='R13_Generator_Plinth':
  names=prefix('R13_Generator_')+prefix('R13_Engine_Mount_')+prefix('R13_Cooling_Vent_');names=[k for k in names if 'Riser' not in k];lo=[min(by[k]['min'][i] for k in names) for i in range(3)];hi=[max(by[k]['max'][i] for k in names) for i in range(3)];add(n,names,'portable_generator','static',dims=[hi[i]-lo[i] for i in range(3)],pos=[(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]])
# Include nearby fasteners that belonged to geometry being replaced.
for p in plans:
 ss=[by[n] for n in p['sources'] if by[n]['components']]
 lo=[min(a['min'][i] for a in ss) for i in range(3)];hi=[max(a['max'][i] for a in ss) for i in range(3)]
 for n,a in by.items():
  if n not in used and '_Ref_Rivet_' in n and n[:3]==p['key'][:3] and all(lo[i]-4<=a['location'][i]<=hi[i]+4 for i in range(3)):p['sources'].append(n);used.add(n)
json.dump({'plans':plans,'source_count':len(used),'counts':dict(collections.Counter(p['kind'] for p in plans)),'models':dict(collections.Counter(p['model'] for p in plans))},open(R+'prop-upgrade-plan.json','w'),indent=2)
print('PLANS',len(plans),'SOURCES',len(used),'KINDS',collections.Counter(p['kind'] for p in plans),'MODELS',collections.Counter(p['model'] for p in plans))
# Lights use the same replacement pass in every room; gameplay light actors remain the light sources.
used=set(n for p in plans for n in p['sources'])
for n,a in by.items():
 if n in used or not a['components']:continue
 if re.search(r'_Ref_\d+_Caged_Sconce_[01]$',n) or re.match(r'R15_[ABCD]_Wall_Light_\d+$',n):
  lo,hi=a['min'],a['max'];sz=[hi[i]-lo[i] for i in range(3)];axis=0 if sz[0]<sz[1] else 1;normal=1
  if 'Caged_Sconce' in n:
   normal=1 if (math.cos(math.radians(a['rotation'][1])) if axis==0 else math.sin(math.radians(a['rotation'][1])))>0 else -1
  yaw=(-90 if normal>0 else 90) if axis==0 else (0 if normal>0 else 180);dims=[sz[1],sz[0],sz[2]] if axis==0 else sz
  names=[n];other=n.replace('Wall_Light','Diffuser')
  if other!=n and other in by:names.append(other)
  add(n,names,'industrial_wall_lamp','static',dims=dims,pos=[(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]],yaw=yaw,label='Industrial Wall Lamp')
 if (n.endswith('_Housing') and n[:-8]+'_Diffuser' in by) or '_Luminaire_Housing_' in n:
  other=n[:-8]+'_Diffuser' if n.endswith('_Housing') else n.replace('_Housing_','_Diffuser_');lo,hi=a['min'],a['max'];add(n,[n,other],'hanging_industrial_lamp','static',dims=[65,65,60],pos=[a['location'][0],a['location'][1],hi[2]-60],yaw=a['rotation'][1],label='Industrial Ceiling Lamp')
json.dump({'plans':plans,'source_count':len(used),'counts':dict(collections.Counter(p['kind'] for p in plans)),'models':dict(collections.Counter(p['model'] for p in plans))},open(R+'prop-upgrade-plan.json','w'),indent=2)
print('FINAL PLANS',len(plans),'SOURCES',len(used),'ROOMS',sorted(set(p['key'][1:3] for p in plans)))
# Imported shelving keeps boxes and books seated on its measured board surfaces.
shelf_heights=[13.3,63.9,114.5,165.1,213.0];shelf_h=214.1
for tag,names,center,width,depth,yaw,oldlevels,child_prefix in [
 ('R04_Shelf_0',[n for n in by if n.startswith(('R04_Shelf_Post_0_','R04_Shelf_Deck_0_'))],(1600,-3510,540),345,70,0,[568,643,718,783],'R04'),
 ('R04_Shelf_1',[n for n in by if n.startswith(('R04_Shelf_Post_1_','R04_Shelf_Deck_1_'))],(2170,-3510,540),345,70,0,[568,643,718,783],'R04'),
 ('R14_Parts_Shelves',[n for n in by if n.startswith(('R14_Shelf_Post_','R14_Parts_Shelf_'))],(1055,6470,0),180,60,90,[38,108,178,243],'R14'),
 ('R09_Records_Shelves',[n for n in by if n.startswith('R09_Bookcase_')],(4100,4430,0),320,70,90,[28,93,158,223],'R09')]:
 if not names:continue
 # add uses a real source label as its anchor.
 add(names[0],names,'steel_frame_shelves_01','static',dims=[width,depth,280],pos=list(center),yaw=yaw,label=tag)
 for p in plans:
  key=p['key'];level=None
  if child_prefix=='R04':
   m=re.match(r'R04_(?:Supply_Box|Chemical_Drum)_(\d+)_(\d+)_',key)
   if m and int(m[1])==int(tag[-1]):level=int(m[2])
  elif child_prefix=='R14':
   m=re.match(r'R14_Parts_Bin_(\d+)_',key)
   if m:level=int(m[1])
  else:
   m=re.match(r'R09_Bound_Record_(\d+)_',key)
   if m:level=int(m[1])
  if level is not None:
   support=center[2]+shelf_heights[level]*280/shelf_h;p['position'][2]+=support-oldlevels[level]
   if p['kind']=='storage':p['angle_limit']=15 if child_prefix=='R04' else 30
# Real bed frames, fitted to the existing mattress height.
for i in range(1,6):
 for level in [0,1]:
  n=f'R10_Bunk_{i}_Frame_{level}';a=by[n];add(n,[n],'old_bed_frame','static',dims=[110,216,120.15*(49/49.2)],pos=[a['location'][0],a['location'][1],level*120],yaw=0,label='Steel Bunk Frame')
# Surgical service carts, with their top trays aligned to the existing equipment.
for i in [0,1]:
 names=[n for n in by if n.startswith((f'R12_Cart_Wheel_{i}_',f'R12_Cart_Post_{i}_',f'R12_Cart_Shelf_{i}_'))]
 if names:
  lo=[min(by[n]['min'][k] for n in names) for k in range(3)];hi=[max(by[n]['max'][k] for n in names) for k in range(3)];add(names[0],names,'tool_cart','static',dims=[hi[0]-lo[0],hi[1]-lo[1],100],pos=[(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,0],label='Medical Service Cart');plans[-1]['surface_align_cm']=87.5;plans[-1]['source_surface_cm']=89.7
for n,a in by.items():
 if n in used:continue
 if re.match(r'R01_Electrical_Panel_\d+$',n) or n=='R04_Electrical_Panel':
  lo,hi=a['min'],a['max'];sz=[hi[k]-lo[k] for k in range(3)];axis=0 if sz[0]<sz[1] else 1;dims=[sz[1],sz[0],sz[2]] if axis==0 else sz;names=[n]
  if n.startswith('R01_'):i=n[-1];names+=['R01_Electrical_Inset_'+i,'R01_Electrical_Text_'+i]
  else:names+=['R04_Electrical_Warning']
  add(n,names,'power_box_01','storage',dims=dims,pos=[a['location'][0],a['location'][1],lo[2]],yaw=90 if axis==0 else 0,label='Electrical Panel')
 elif n=='R12_Medical_Waste_Bin':add(n,[n],'plastic_crate_01','static',label='Medical Waste Container')
# Tool geometry has its longest axis aligned to the original placement.
for p in plans:
 if p['model'] in ['adjustable_wrench','pipe_wrench']:p['align_long_axis']=True
 if p['model']=='book_encyclopedia_set_01':p['book_rotate']=True
 if p['key']=='R04_Toolbox':p['model']='metal_tool_chest'
json.dump({'plans':plans,'source_count':len(used),'counts':dict(collections.Counter(p['kind'] for p in plans)),'models':dict(collections.Counter(p['model'] for p in plans))},open(R+'prop-upgrade-plan.json','w'),indent=2)
print('FINAL EXTENDED',len(plans),'SOURCES',len(used),'MODELS',len(set(p['model'] for p in plans)))
