import unreal,json,traceback,math
R='C:/Users/vk285/Documents/New folder/';r={'created':[],'desk_changes':[]};room='08'
try:
 exec(compile(open(R+'phase8-lib.py').read(),R+'phase8-lib.py','exec'));boxmesh=unreal.load_asset(folder+'SM_Equipment_Bevel_Box');screen=unreal.load_asset(folder+'M_Lab_Telemetry_Display')
 # Central research island, with a clear route on either side.
 for x in [-920,-780]:
  for y in [1370,1530]:box('Ref_Island_Leg_'+str(x)+'_'+str(y),(x,y,402),(14,14,84),steel,'Reference_Rework/Research_Island')
 box('Ref_Island_Worktop',(-850,1450,452),(220,260,10),steel,'Reference_Rework/Research_Island')
 box('Ref_Island_Lower_Shelf',(-850,1450,385),(170,210,6),dark,'Reference_Rework/Research_Island')
 box('Ref_Island_Instrument_Tray',(-850,1475,460),(88,60,5),steel,'Reference_Rework/Research_Island',collision=False)
 for i,x in enumerate([-910,-850,-790]):
  cylinder('Ref_Island_Sample_'+str(i),(x,1380,458),15,32,glass,'Reference_Rework/Research_Island',False);cylinder('Ref_Island_Sample_Cap_'+str(i),(x,1380,490),17,4,dark,'Reference_Rework/Research_Island',False)
 for i in range(4):box('Ref_Island_Lab_Tool_'+str(i),(-878+i*17,1470,464),(3,36,3),steel,'Reference_Rework/Research_Island',yaw=i*12,collision=False)
 # Opposite control console makes a functional security control workspace.
 room='06'
 for y in [1280,1720]:box('Ref_East_Console_Pedestal_'+str(y),(-1450,y,403),(70,60,86),dark,'Reference_Rework/Control_Console')
 box('Ref_East_Console_Worktop',(-1450,1500,452),(105,520,10),steel,'Reference_Rework/Control_Console')
 for j,y in enumerate([1340,1500,1660]):
  box('Ref_East_Monitor_Stand_'+str(j),(-1450,y,481),(12,20,50),steel,'Reference_Rework/Control_Console',collision=False)
  box('Ref_East_Monitor_'+str(j),(-1440,y,518),(12,115,70),dark,'Reference_Rework/Control_Console',collision=False)
  box('Ref_East_Screen_'+str(j),(-1447,y,518),(1,103,58),screen,'Reference_Rework/Control_Console',collision=False)
  box('Ref_East_Keyboard_'+str(j),(-1470,y,461),(35,75,3),dark,'Reference_Rework/Control_Console',collision=False)
 for y in [1340,1660]:mesh('Ref_East_Operator_Chair_'+str(y),unreal.load_asset('/Game/StarterContent/Props/SM_Chair'),(-1680,y,360),(.95,.95,.95),None,'Reference_Rework/Control_Console',180,False)
 # Give the existing workstation bases a real knee opening rather than one solid box.
 aa=s.get_all_level_actors()
 for a in aa:
  n=a.get_actor_label()
  if not isinstance(a,unreal.StaticMeshActor) or 'Ref_' in n or not n.endswith('_Base') or not any(k in n for k in ['Control_Desk','Research_Computer','Primary_Desk','Records_Desk','Monitoring_Station']):continue
  room=n[1:3];p=a.get_actor_location();rot=a.get_actor_rotation();sc=a.get_actor_scale3d();rad=math.radians(rot.yaw);dx=math.cos(rad)*60;dy=math.sin(rad)*60;a.set_actor_location(unreal.Vector(p.x-dx,p.y-dy,p.z),False,False);a.set_actor_scale3d(unreal.Vector(sc.x*.28,sc.y,sc.z));b=mesh('Ref_Desk_Right_Pedestal_'+a.get_name(),boxmesh,(p.x+dx,p.y+dy,p.z),(sc.x*.28,sc.y,sc.z),dark,'Reference_Rework/Desk_Pedestals',rot.yaw,True);r['desk_changes'].append(n)
 # Remove the central ceiling hotspot; the floor and task practicals now define the hall.
 for a in s.get_all_level_actors():
  if a.get_actor_label()=='R01_Central_Array_Fill' and isinstance(a,unreal.PointLight):a.point_light_component.set_intensity(25)
 w=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world();r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
except Exception:r['error']=traceback.format_exc()
open(R+'reference-workspaces.json','w').write(json.dumps(r,indent=2))
