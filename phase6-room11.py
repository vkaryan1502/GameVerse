import json,traceback
R='C:/Users/vk285/Documents/New folder/';r={'created':[]};room='11'
try:
 exec(compile(open(R+'phase6-lib.py').read(),R+'phase6-lib.py','exec'));assert not any(a.get_actor_label().startswith('R11_') for a in s.get_all_level_actors());z=0
 path=folder+'M_Staff_Wet_Tile';tile=unreal.load_asset(path);ml=unreal.MaterialEditingLibrary
 if not tile:
  tile=unreal.AssetToolsHelpers.get_asset_tools().create_asset('M_Staff_Wet_Tile',folder.rstrip('/'),unreal.Material,unreal.MaterialFactoryNew());pos=ml.create_material_expression(tile,unreal.MaterialExpressionWorldPosition,-500,0);normal=ml.create_material_expression(tile,unreal.MaterialExpressionVertexNormalWS,-500,150);c=ml.create_material_expression(tile,unreal.MaterialExpressionCustom,-200,0)
  i=unreal.CustomInput();i.set_editor_property('input_name','P');j=unreal.CustomInput();j.set_editor_property('input_name','N');c.set_editor_property('inputs',[i,j]);c.set_editor_property('output_type',unreal.CustomMaterialOutputType.CMOT_FLOAT3);c.set_editor_property('code','float3 n=abs(N);float2 uv=n.z>.7?P.xy:(n.x>n.y?P.yz:P.xz);float2 q=abs(frac(uv/30)-.5);float seam=step(.488,max(q.x,q.y));float check=frac((floor(uv.x/30)+floor(uv.y/30))*.5)*2;float damp=.88+.12*sin(uv.x*.018)*cos(uv.y*.014);float3 col=lerp(float3(.30,.36,.36),float3(.25,.31,.32),check*.4)*damp;return lerp(col,float3(.045,.058,.055),seam);');ml.connect_material_expressions(pos,'',c,'P');ml.connect_material_expressions(normal,'',c,'N');ml.connect_material_property(c,'',unreal.MaterialProperty.MP_BASE_COLOR)
  c=ml.create_material_expression(tile,unreal.MaterialExpressionConstant,-200,220);c.set_editor_property('r',.33);ml.connect_material_property(c,'',unreal.MaterialProperty.MP_ROUGHNESS);r['material_errors']=list(ml.recompile_material(tile));assert not r['material_errors'];unreal.EditorAssetLibrary.save_loaded_asset(tile)
 a=next(a for a in s.get_all_level_actors() if a.get_actor_label()=='Floor_Lower_Right_South');a.static_mesh_component.set_material(0,tile)
 retune('Lower_Right_South',700,(.45,.64,.82))
 box('North_Tile_Splashback',(3540,5380,140),(1180,8,280),tile,'Tiling')
 box('South_Tile_Splashback',(3540,6618,140),(1180,8,280),tile,'Tiling')
 box('East_Lower_Tiling',(4158,6000,90),(8,1200,180),tile,'Tiling')
 for x in [3210,3490,3770,4050]:box('Shower_Divider_'+str(x),(x,5505,115),(8,260,230),tile,'Shower_Stalls')
 for i,x in enumerate([3350,3630,3910]):
  box('Shower_Tray_'+str(i),(x,5505,5),(280,260,10),tile,'Shower_Stalls')
  cylinder('Shower_Riser_'+str(i),(x,5390,30),6,210,steel,'Plumbing')
  cylinder('Shower_Arm_'+str(i),(x,5390,240),6,40,steel,'Plumbing',False,unreal.Rotator(pitch=90,yaw=90))
  cylinder('Shower_Head_'+str(i),(x,5430,240),23,8,chrome,'Plumbing',False,unreal.Rotator(pitch=180))
  for dx in [-22,22]:cylinder('Shower_Valve_'+str(i)+'_'+str(dx),(x+dx,5390,110),10,7,steel,'Plumbing',False,unreal.Rotator(pitch=90,yaw=90))
  box('Soap_Tray_'+str(i),(x+85,5395,130),(42,25,5),steel,'Shower_Stalls',collision=False)
  text('Shower_Number_'+str(i),'SHOWER '+str(i+1),(x,5390,280),90,14)
 for i,x in enumerate([3370,3690]):
  box('Basin_Pedestal_'+str(i),(x,6500,40),(80,45,80),paper,'Washbasins')
  box('Basin_Bottom_'+str(i),(x,6500,82),(110,60,6),paper,'Washbasins')
  for dy in [-30,30]:box('Basin_Rim_'+str(i)+'_'+str(dy),(x,6500+dy,94),(120,10,20),paper,'Washbasins')
  for dx in [-55,55]:box('Basin_Side_'+str(i)+'_'+str(dx),(x+dx,6500,94),(10,60,20),paper,'Washbasins')
  cylinder('Tap_Stem_'+str(i),(x,6520,94),5,35,chrome,'Plumbing')
  cylinder('Tap_Spout_'+str(i),(x,6520,129),5,32,chrome,'Plumbing',False,unreal.Rotator(pitch=90 if i==0 else 103,yaw=-90))
  cylinder('Waste_Pipe_'+str(i),(x,6530,5),8,70,steel,'Plumbing')
  box('Mirror_Frame_'+str(i),(x,6610,200),(165,12,135),dark,'Mirrors')
  box('Mirror_'+str(i),(x,6602,200),(148,2,118),chrome,'Mirrors',collision=False)
 box('Shower_Drain_Bed',(3630,5680,1),(880,42,2),dark,'Drains',collision=False)
 for i in range(36):box('Shower_Drain_Bar_'+str(i),(3200+i*24,5680,3),(5,42,2),steel,'Drains',collision=False)
 drain('West_Service_Drain',3100,6030,0,900)
 cylinder('Ceiling_Water_Main',(4090,5420,420),14,1100,steel,'Plumbing',False,unreal.Rotator(pitch=90,yaw=90))
 box('Damaged_Access_Cover',(4070,6250,15),(90,20,30),rust,'Damaged_Fixtures',yaw=12)
 for i,y in enumerate([5660,6350]):luminaire('Cold_Practical_'+str(i),3560,y,430)
 point('Emergency_Indicator',(3020,6260,260),260,(1,.025,.015),250)
 text('Room_ID','11 / WASHROOM & SHOWERS',(3540,5387,365),90,23)
 finish_room((3060,6040,175),0)
except Exception:r['error']=traceback.format_exc()
open(R+'phase6-room11-construction.json','w').write(json.dumps(r,indent=2))
