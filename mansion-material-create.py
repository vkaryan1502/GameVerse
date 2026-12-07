import unreal as u,json,pathlib,traceback,math
R=pathlib.Path('C:/Users/vk285/Documents/New folder');ROOT='/Game/MansionEstate/Materials';E=u.MaterialEditingLibrary;A=u.AssetToolsHelpers.get_asset_tools();report={'masters':[],'instances':[]}
def rgba(h):
 v=[int(h[i:i+2],16)/255 for i in (0,2,4)];return u.LinearColor(*[(c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4) for c in v],1)
def node(m,cls,x,y):return E.create_material_expression(m,cls,x,y)
def wire(a,b,name,output=''):
 ok=E.connect_material_expressions(a,output,b,name)
 if not ok and name=='Input':ok=E.connect_material_expressions(a,output,b,'')
 assert ok,(str(a),str(b),name)
def prop(n,p,out=''):assert E.connect_material_property(n,out,p)
def scalar(m,name,v,x,y):
 n=node(m,u.MaterialExpressionScalarParameter,x,y);n.set_editor_property('parameter_name',name);n.set_editor_property('default_value',v);n.set_editor_property('group','Surface Controls');return n
def vector(m,name,v,x,y):
 n=node(m,u.MaterialExpressionVectorParameter,x,y);n.set_editor_property('parameter_name',name);n.set_editor_property('default_value',v);n.set_editor_property('group','Surface Controls');return n
def custom(m,code,inputs,typ,x,y,desc):
 n=node(m,u.MaterialExpressionCustom,x,y);n.set_editor_property('code',code);n.set_editor_property('output_type',typ);n.set_editor_property('description',desc);ins=[]
 for k in inputs:
  ci=u.CustomInput();ci.set_editor_property('input_name',k);ins.append(ci)
 n.set_editor_property('inputs',ins)
 for k,a in inputs.items():wire(a,n,k)
 return n
def asset(name,path,cls,factory):return u.load_asset(path+'/'+name) if u.EditorAssetLibrary.does_asset_exist(path+'/'+name) else A.create_asset(name,path,cls,factory)
noise='''struct Field { float h(float3 p) { p=frac(p*0.1031); p+=dot(p,p.yzx+33.33); return frac((p.x+p.y)*p.z); } float n(float3 p) {float3 i=floor(p),f=frac(p); f=f*f*(3-2*f); return lerp(lerp(lerp(h(i),h(i+float3(1,0,0)),f.x),lerp(h(i+float3(0,1,0)),h(i+float3(1,1,0)),f.x),f.y),lerp(lerp(h(i+float3(0,0,1)),h(i+float3(1,0,1)),f.x),lerp(h(i+float3(0,1,1)),h(i+float3(1,1,1)),f.x),f.y),f.z); }}; Field F;
float3 q=P/max(Scale,0.01);float broad=F.n(q*1.7),fine=F.n(q*46.0);float pattern=broad*.72+fine*.28;float relief=fine;float seam=0;float3 tint=Base.rgb;
'''
normalcode='''float3 N=normalize(Normal);float3 dx=ddx(Position),dy=ddy(Position);float3 rx=cross(dy,N),ry=cross(N,dx);float det=dot(dx,rx);float3 grad=sign(det)*(ddx(Height)*rx+ddy(Height)*ry);return normalize(max(abs(det),1e-8)*N-grad*Strength*0.18);'''
specs=[('Limestone','D8CBB5',.72,0,'stone',100,.045,.25),('InteriorPlaster','E9E0D2',.85,0,'plaster',70,.018,.10),('Travertine','BDA88B',.48,0,'travertine',120,.075,.30),('Walnut','493021',.38,0,'wood',100,.24,.24),('GraphiteMetal','242526',.32,.85,'metal',100,.035,.12),('BrushedBronze','96734D',.35,.9,'metal',100,.06,.16),('CharcoalStone','414344',.65,0,'stone',85,.08,.32),('OutdoorPaving','77736B',.8,0,'paving',100,.12,.45),('Garden','3D5429',.93,0,'grass',80,.28,.30),('Concrete','777973',.78,0,'stone',95,.08,.24),('PoolBasin','3A817C',.32,0,'travertine',60,.08,.15)]
materials={}
try:
 u.EditorAssetLibrary.make_directory(ROOT+'/Masters');u.EditorAssetLibrary.make_directory(ROOT+'/Instances')
 for name,h,rough,metal,style,scale,variation,strength in specs:
  m=asset('M_Master_'+name,ROOT+'/Masters',u.Material,u.MaterialFactoryNew());E.delete_all_material_expressions(m);m.set_editor_property('blend_mode',u.BlendMode.BLEND_OPAQUE);m.set_editor_property('shading_model',u.MaterialShadingModel.MSM_DEFAULT_LIT);m.set_editor_property('tangent_space_normal',False)
  base=vector(m,'Base Color',rgba(h),-1100,-350);rou=scalar(m,'Roughness',rough,-1100,-130);met=scalar(m,'Metallic',metal,-1100,0);ns=scalar(m,'Normal Strength',strength,-1100,130);sc=scalar(m,'Texture Scale',scale,-1100,260);va=scalar(m,'Surface Variation',variation,-1100,390);tile=scalar(m,'Tile Size',120 if style=='travertine' else 60,-1100,520)
  pos=node(m,u.MaterialExpressionWorldPosition,-1400,600);vn=node(m,u.MaterialExpressionVertexNormalWS,-1400,760)
  code=noise
  if style=='plaster':code+='pattern=fine*.25+broad*.75;relief=fine*.15;\n'
  if style=='wood':code+='float grain=sin(q.z*7.0+F.n(float3(q.x*13,q.y*13,q.z*.4))*13);float lines=sin(q.z*80+grain*2.0);pattern=.5+grain*.22+lines*.08;relief=pattern*.4;\n'
  if style=='metal':code+='pattern=.5+.24*sin(q.z*210.0+sin(q.x*9.0)*.25);relief=pattern*.22;\n'
  if style=='travertine':code+='pattern=.5+.19*sin(q.y*8.0+broad*5.0)+fine*.12;relief=pow(saturate(1-fine),5)*1.2;\n'
  if style in ['travertine','paving']:
   code+='float2 uv=(abs(N.z)>.65)?P.xy:((abs(N.x)>abs(N.y))?P.yz:P.xz);float2 cell=uv/max(Tile,1.0);float2 edge=min(frac(cell),1-frac(cell))*max(Tile,1.0);float aa=max(max(fwidth(uv.x),fwidth(uv.y)),.035);seam=1-smoothstep(.12,.12+aa,min(edge.x,edge.y));tint=lerp(tint,tint*.64,seam*.5);relief-=seam*.35;\n'
  if style=='grass':code+='pattern=F.n(q*2.5)*.7+fine*.3;tint*=float3(.86,1.0,.76);relief=fine*.7;\n'
  code+='return float4(max(tint*(1+(pattern-.5)*Variation*2),0.001),relief);'
  field=custom(m,code,{'P':pos,'N':vn,'Base':base,'Scale':sc,'Variation':va,'Tile':tile},u.CustomMaterialOutputType.CMOT_FLOAT4,-550,-250,'World-space procedural surface; Texture Scale in centimetres')
  rgb=node(m,u.MaterialExpressionComponentMask,-220,-250);rgb.set_editor_property('r',True);rgb.set_editor_property('g',True);rgb.set_editor_property('b',True);wire(field,rgb,'Input');prop(rgb,u.MaterialProperty.MP_BASE_COLOR)
  height=node(m,u.MaterialExpressionComponentMask,-240,60);height.set_editor_property('r',False);height.set_editor_property('a',True);wire(field,height,'Input')
  bump=custom(m,normalcode,{'Position':pos,'Normal':vn,'Height':height,'Strength':ns},u.CustomMaterialOutputType.CMOT_FLOAT3,60,220,'Subtle derivative normal in world space; no UV stretching');prop(bump,u.MaterialProperty.MP_NORMAL)
  rnode=custom(m,'return clamp(Roughness+(Height-.5)*Variation*.22,0.035,1.0);',{'Roughness':rou,'Height':height,'Variation':va},u.CustomMaterialOutputType.CMOT_FLOAT1,50,-80,'Restrained roughness variation');prop(rnode,u.MaterialProperty.MP_ROUGHNESS);prop(met,u.MaterialProperty.MP_METALLIC)
  E.recompile_material(m);assert u.EditorAssetLibrary.save_loaded_asset(m,False);materials[name]=m;report['masters'].append(m.get_path_name())
 # Dedicated transparent architectural glass.
 m=asset('M_Master_Glass',ROOT+'/Masters',u.Material,u.MaterialFactoryNew());E.delete_all_material_expressions(m);m.set_editor_property('blend_mode',u.BlendMode.BLEND_TRANSLUCENT);m.set_editor_property('shading_model',u.MaterialShadingModel.MSM_THIN_TRANSLUCENT);m.set_editor_property('translucency_lighting_mode',u.TranslucencyLightingMode.TLM_SURFACE_PER_PIXEL_LIGHTING)
 tint=vector(m,'Base Color',u.LinearColor(.91,.95,.94,1),-700,-200);rough=scalar(m,'Roughness',.04,-700,0);metal=scalar(m,'Metallic',0,-700,120);opacity=scalar(m,'Opacity',.12,-700,240);ns=scalar(m,'Normal Strength',0,-700,360);sc=scalar(m,'Texture Scale',100,-700,480);va=scalar(m,'Surface Variation',0,-700,600)
 prop(tint,u.MaterialProperty.MP_BASE_COLOR);prop(rough,u.MaterialProperty.MP_ROUGHNESS);prop(metal,u.MaterialProperty.MP_METALLIC);prop(opacity,u.MaterialProperty.MP_OPACITY)
 trans=node(m,u.MaterialExpressionThinTranslucentMaterialOutput,-200,200);wire(tint,trans,'TransmittanceColor');E.recompile_material(m);assert u.EditorAssetLibrary.save_loaded_asset(m,False);materials['Glass']=m;report['masters'].append(m.get_path_name())
 # Opaque single-layer water with analytical ripples, no imported textures.
 m=asset('M_Master_PoolWater',ROOT+'/Masters',u.Material,u.MaterialFactoryNew());E.delete_all_material_expressions(m);m.set_editor_property('shading_model',u.MaterialShadingModel.MSM_SINGLE_LAYER_WATER);m.set_editor_property('tangent_space_normal',False)
 base=vector(m,'Base Color',rgba('164E50'),-1000,-300);rou=scalar(m,'Roughness',.09,-1000,-150);met=scalar(m,'Metallic',0,-1000,0);ns=scalar(m,'Normal Strength',.12,-1000,150);sc=scalar(m,'Texture Scale',150,-1000,300);va=scalar(m,'Surface Variation',.04,-1000,450);pos=node(m,u.MaterialExpressionWorldPosition,-1000,620);tm=node(m,u.MaterialExpressionTime,-1000,770)
 wav=custom(m,'float2 q=P.xy/max(Scale,1);float2 d=float2(cos(q.x*6.28+Time*.35)+.4*cos((q.x+q.y)*4.0-Time*.25),.65*cos(q.y*5.0-Time*.27));return normalize(float3(d*Strength,1));',{'P':pos,'Time':tm,'Scale':sc,'Strength':ns},u.CustomMaterialOutputType.CMOT_FLOAT3,-300,150,'Low amplitude procedural pool ripples');prop(wav,u.MaterialProperty.MP_NORMAL);prop(base,u.MaterialProperty.MP_BASE_COLOR);prop(rou,u.MaterialProperty.MP_ROUGHNESS);prop(met,u.MaterialProperty.MP_METALLIC)
 output=node(m,u.MaterialExpressionSingleLayerWaterMaterialOutput,-220,500);scatter=vector(m,'Scattering',u.LinearColor(.0005,.0035,.004,1),-700,900);absorb=vector(m,'Absorption',u.LinearColor(.018,.007,.004,1),-700,1050);wire(scatter,output,'ScatteringCoefficients');wire(absorb,output,'AbsorptionCoefficients');E.recompile_material(m);assert u.EditorAssetLibrary.save_loaded_asset(m,False);materials['PoolWater']=m;report['masters'].append(m.get_path_name())
 instances=[('Exterior_Limestone','Limestone',{}),('Interior_CreamPlaster','InteriorPlaster',{}),('Travertine_Floors','Travertine',{}),('Travertine_Stairs','Travertine',{'Roughness':.56,'Tile Size':120}),('Travertine_Terrace','Travertine',{'Roughness':.62}),('Walnut_Doors','Walnut',{}),('Graphite_FramesRailings','GraphiteMetal',{}),('Bronze_Accents','BrushedBronze',{}),('Charcoal_RoofFeature','CharcoalStone',{}),('Glass_Windows','Glass',{}),('Paving_Driveway','OutdoorPaving',{}),('Paving_Entrance','OutdoorPaving',{'Tile Size':90,'Roughness':.74}),('Garden_Green','Garden',{}),('Basement_Travertine','Travertine',{'Base Color':rgba('8C7C65'),'Roughness':.63}),('Basement_Charcoal','CharcoalStone',{'Roughness':.76}),('Garage_Concrete','Concrete',{}),('Garage_Charcoal','CharcoalStone',{'Roughness':.74}),('Pool_Basin','PoolBasin',{}),('Pool_Water','PoolWater',{}),('Boundary_Limestone','Limestone',{'Roughness':.78}),('Neighbor_Neutral','Concrete',{'Base Color':rgba('8B8D85')})]
 for name,parent,values in instances:
  mi=asset('MI_'+name,ROOT+'/Instances',u.MaterialInstanceConstant,u.MaterialInstanceConstantFactoryNew());E.set_material_instance_parent(mi,materials[parent])
  for k,v in values.items():
   if isinstance(v,u.LinearColor):E.set_material_instance_vector_parameter_value(mi,k,v)
   else:E.set_material_instance_scalar_parameter_value(mi,k,v)
  E.update_material_instance(mi);assert u.EditorAssetLibrary.save_loaded_asset(mi,False);report['instances'].append(mi.get_path_name())
 report['success']=True
except Exception:report['error']=traceback.format_exc()
(R/'mansion-material-create-result.json').write_text(json.dumps(report,indent=2))


