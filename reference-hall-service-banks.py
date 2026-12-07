import json,traceback,math
R='C:/Users/vk285/Documents/New folder/';r={'created':[]};room='01'
try:
 exec(compile(open(R+'phase8-lib.py').read(),R+'phase8-lib.py','exec'));boxmesh=unreal.load_asset(folder+'SM_Equipment_Bevel_Box');screen=unreal.load_asset(folder+'M_Lab_Telemetry_Display');stations=[('West_A',-2710,-5580,1,220),('West_B',-2710,-5310,1,220),('West_C',-2710,-5040,1,220),('East_A',-350,-5940,-1,180),('East_B',-350,-4630,-1,180)]
 for name,x,y,face,width in stations:
  pre='Ref_Service_'+name;box(pre+'_Body',(x,y,845),(120,width,230),dark,'Reference_Rework/Service_Banks')
  xx=x+face*62;box(pre+'_Front_Panel',(xx,y,850),(4,width-12,214),steel,'Reference_Rework/Service_Banks',collision=False)
  box(pre+'_Telemetry',(xx+face*3,y,900),(1,width-45,62),screen,'Reference_Rework/Service_Banks',collision=False)
  for k in range(5):box(pre+'_Vent_'+str(k),(xx+face*3,y,770+k*10),(2,width-35,4),dark,'Reference_Rework/Service_Banks',collision=False)
  for j,off in enumerate([-width*.28,width*.28]):
   rot=unreal.MathLibrary.make_rot_from_z(unreal.Vector(face,0,0));cylinder(pre+'_Gauge_Case_'+str(j),(xx+face*3,y+off,947),20,4,dark,'Reference_Rework/Service_Banks',False,rot);cylinder(pre+'_Gauge_Face_'+str(j),(xx+face*7,y+off,947),16,1,paper,'Reference_Rework/Service_Banks',False,rot);box(pre+'_Gauge_Needle_'+str(j),(xx+face*8.5,y+off,950),(1,1.5,10),dark,'Reference_Rework/Service_Banks',collision=False)
   pipe_between(pre+'_Overhead_Feed_'+str(j),(x,y+off,960),(x,y+off,1135),10,rust,'Reference_Rework/Service_Banks')
  text(pre+'_ID','THERMAL PROCESS / '+name.replace('_',' '),(xx+face*6,y,990),0 if face>0 else 180,10,(200,190,160))
  point(pre+'_Work_Light',(xx+face*35,y,1010),170,(.5,.7,.9),350,False)
 unreal.SystemLibrary.execute_console_command(w,'RebuildNavigation');r['saved']=unreal.EditorLoadingAndSavingUtils.save_packages([w.get_outermost()],False)
except Exception:r['error']=traceback.format_exc()
open(R+'reference-hall-service-banks.json','w').write(json.dumps(r,indent=2))
