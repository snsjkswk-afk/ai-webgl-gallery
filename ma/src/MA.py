exec(compile((__import__('pathlib').Path(__file__).parent/'core.py').read_text(encoding='utf-8-sig'),'core.py','exec'))
def ramp(t,x,y,colors):
 o=node(t,'ValToRGB',x,y);els=o.color_ramp.elements;els.remove(els[1])
 for i,(v,c) in enumerate(colors):
  q=els.new(v) if i else els[0];q.position=v;q.color=col(c)
 return o
def stone(n,c,d):
 a=mat(n,c,.04,.64,.046,36)
 t=a.node_tree;b=t.nodes.get('Principled BSDF');links=t.links
 geo=node(t,'NewGeometry',-1330,380)
 sc=node(t,'VectorMath',-1110,380);sc.operation='MULTIPLY';sc.inputs[1].default_value=(.86,.86,2.65)
 links.new(geo.outputs[0],sc.inputs[0])
 q=node(t,'TexNoise',-876,380);q.inputs['Scale'].default_value=2.65;q.inputs['Detail'].default_value=7;q.inputs['Roughness'].default_value=.78
 links.new(sc.outputs[0],q.inputs[0])
 r=ramp(t,-524,414,[(.27,d),(.68,c)]);links.new(q.outputs[0],r.inputs[0]);links.new(r.outputs[0],b.inputs[0])
 links.new(geo.outputs[0],t.nodes.get('Noise Texture').inputs[0])
 return a
wall=stone('Travertine / sand','e1c19a','87664e')
wall2=stone('Travertine / chalk','e6cfaa','a17d62')
basalt=stone('Basalt / flamed','464649','232327')
br=mat('Patinated bronze','93532b',.78,.35,.004,45)
trim=mat('Pale gold','ffb85a',.88,.26)
strip=mat('Warm linear light','ffb262',.1,.34,emit=5)
black=mat('Reveal','291b15',.16,.64)
group('01  •  Threshold    月洞')
# Join four annular sectors to the square perimeter, keeping a true circular aperture
def portal(n,y,r,size,depth,a):
 N=256;v=[];f=[]
 for j in range(N):
  t=j*tau/N;u=cos(t);w=sin(t);b=size/max(abs(u),abs(w))
  for l,h in [(r,0),(b,0),(b,depth),(r,depth)]:v.append((u*l,h,w*l))
  for k in range(4):
   A=j*4+k;B=j*4+(k+1)%4
   f.append((A,B,(B+4)%(N*4),(A+4)%(N*4)))
 o=mesh(n,v,f,(0,y,3.17),a);bevel(o,.014,3)
 for poly in list(o.data.polygons)[3::4]:poly.use_smooth=True
 return o
portal('Oculus',6,3.65,9,1.12,wall)
portal('Liner',7.12,3.63,3.85,.093,br)
portal('Halo',7.22,3.616,3.73,.039,strip)
portal('Inner reveal',7.27,3.613,4,.29,wall2)
for j in range(-7,8):
 x=j*1.44
 for i in range(6):
  z=i*1.44+.72
  for k in [-1,1]:
   for v in [-1,1]:
    X=x+k*.533;Z=z+v*.538
    if math.hypot(X,Z-3.17)>3.76:
     cyl('Tie recess',(X,5.996,Z),.021,.012,black,.002,12).rotation_euler.x=pi/2
for j in range(-6,6):
 x=(j+.5)*1.44
 dz=sqrt(max(0,3.66**2-x*x))
 for u,v in [(-.1,3.17-dz),(3.17+dz,9)]:
  if v-u>.05:box('Form line',(x,5.997,(u+v)/2),(.011,.009,v-u),black)
for j in range(7):
 z=j*1.44;dx=sqrt(max(0,3.66**2-(z-3.17)**2))
 for k in [-1,1]:box('Form line',(k*(9+dx)/2,5.997,z),(9-dx,.008,.011),black)
group('02  •  Gallery    空廊')
for k in [-1,1]:
 box('Foundation',(k*5.675,-4,-.105),(4.25,20,.57),basalt,.03)
 for i in range(15):
  for j in range(3):
   x=k*(4.255+j*1.417);y=5.298-i*1.41
   box('Paver',(x,y,.202),(1.404,1.398,.151),wall if random.random()<.6 else wall2,.012)
 box('Cove light',(k*3.557,-4,.114),(.017,20,.028),strip,.004)
 box('Lintel',(k*6.87,-4,8.57),(3.58,20,.85),wall,.016)
for i in range(12):
 y=5.08-i*1.72
 box('West piers',(-6.05,y,4.12),(1.186,.564,8.25),wall2,.024)
 box('Bronze foot',(-6.05,y,.359),(1.216,.592,.154),br,.007)
for i in range(89):
 y=5.91-i*.216
 box('East fins',(6.029,y,4.16),(.62,.106,8.32),br,.008).rotation_euler.z=-.19
box('East backing',(6.64,-4,4.1),(.4,20,8.2),wall)
for j in range(9):
 x=-3.17-j*.313
 box('Floating tread',(x,3.635,.05+j*.158),(.341,4.68,.156),wall2,.012)
 box('Riser',(x-.015,3.635,-.028+j*.079),(.312,4.651,.14+j*.158),wall,.006)
box('Incense light',(5.699,2.81,1.96),(.038,.049,2.48),strip,.009)
group('03  •  Still water    水面')
a=mat('Obsidian pool','11343b',.46,.125,coat=.44)
t=a.node_tree;b=t.nodes.get('Principled BSDF')
b.inputs['IOR'].default_value=1.333
geo=node(t,'NewGeometry',-1180,160)
sc=node(t,'VectorMath',-907,150);sc.operation='MULTIPLY';sc.inputs[1].default_value=(.58,2.7,1);t.links.new(geo.outputs[0],sc.inputs[0])
q=node(t,'TexNoise',-668,150);q.inputs['Scale'].default_value=2.96;q.inputs['Detail'].default_value=3.5;q.inputs['Roughness'].default_value=.57;t.links.new(sc.outputs[0],q.inputs[0])
h=node(t,'Bump',-222,160);h.inputs['Strength'].default_value=.33;h.inputs['Distance'].default_value=.025;t.links.new(q.outputs[0],h.inputs['Height']);t.links.new(h.outputs[0],b.inputs['Normal']);t.links.new(h.outputs[0],b.inputs['Coat Normal'])
box('Water table',(0,36,-.092),(220,164,.184),a)
group('04  •  Equinox    赤日')
lac=mat('Cinnabar / lacquer','c6320e',.56,.305,.001,155,coat=.32)
# Lathed sphere, two hemispheres with a recessed equatorial belt
def shell(n,P,a):
 N=160;v=[];f=[]
 for j,(r,z) in enumerate(P):
  for i in range(N):
   t=i*tau/N;v.append((r*cos(t),r*sin(t),z))
   if j:
    u=(j-1)*N+i;w=(j-1)*N+(i+1)%N;f.append((u,w,w+N,u+N))
 o=mesh(n,v,f,(0,3.18,1.477),a)
 for p in o.data.polygons:p.use_smooth=True
 return o
for k in [-1,1]:
 P=[(1.124*cos(t),k*1.124*sin(t)) for t in [.008+i*(pi/2-.008)/64 for i in range(65)]]
 shell('Vermilion',P if k==1 else P[::-1],lac)
cyl('Equator',(0,3.18,1.477),1.118,.018,trim)
for r in [1.23,1.292,1.46,1.92,2.1]:ring('Meniscus',0,3.18,-.013,r,.016,a,256)
group('05  •  Horizon    远景')
# Distant ridgelines, each successive plane keyed to the haze colour
for j,color in enumerate(['334858','586575','998284','d59374']):
 a=mat('Mist '+str(j),color,0,.99,emit=.58)
 v=[];f=[]
 for i in range(601):
  x=(i-300)*.18;y=44+7*j
  z=.61+.66*j+.152*abs(x)+1.23*cos(.278*x+2.6*j)+.32*sin(.49*x-j*4)+sum(sin(x*2**l*.98+j*3.72+l)*.34*.63**l for l in range(6))
  v.extend([(x,y,-2),(x,y,z)])
  if i:f.append((2*i-2,2*i,2*i+1,2*i-1))
 mesh('Ridge '+str(j),v,f,(0,0,0),a)
tc=node(W,'TexCoord',-1040,140);sep=node(W,'SeparateXYZ',-811,140)
W.links.new(tc.outputs['Normal'],sep.inputs[0])
v=node(W,'Math',-620,140);v.operation='MULTIPLY_ADD';v.inputs[1].default_value=-2.35;v.inputs[2].default_value=.13;W.links.new(sep.outputs[2],v.inputs[0])
r=ramp(W,-395,210,[(0,'e79866'),(.175,'ffd29c'),(.38,'a5a4b2'),(.74,'467598'),(1,'365670')])
W.links.new(v.outputs[0],r.inputs[0]);W.links.new(r.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=1.08
cyl('Sundisc',(9.9,78,12.26),2.194,.072,mat('Sun','fff1b5',emit=5)).rotation_euler.x=pi/2
group('06  •  Light    采光')
d=D.lights.new('Sun through colonnade','SUN');d.energy=8.5;d.angle=.045;d.color=col('ffcd94')[:3]
aim(obj('Raking light',d,(-10,-6,4.2)),(0,1,0))
light('Skylight',(-3,-1,10),(0,1,0),510,7,'a0cfff')
light('Horizon bounce',(0,8,4),(0,3,1),870,5,'ffb677',4)
s.camera=cam('01 | Axial',(0,-13.9,1.61),(0,4,2.49),32)
alt=cam('02 | From the steps',(-2.51,-5.72,1.33),(-.47,3.5,1.67),49)
s.frame_end=1
save('MA',2048,1152,'MA / Interval. Architectural light study.\n01 Axial and 02 From the steps. Procedural stone and water, perspective relief background designed for these views. Built with Blender Python.')
render('MA',2048 if final else 960,1152 if final else 540,16 if final else 6)
s.camera=alt
render('MA_detail',1920 if final else 800,1080 if final else 450,12 if final else 6)
