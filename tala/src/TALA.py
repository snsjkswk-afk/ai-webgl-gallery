exec(compile((__import__('pathlib').Path(__file__).parent/'core.py').read_text(encoding='utf-8-sig'),'core.py','exec'))
teal=mat('01 / Petrol enamel','195356',.33,.29,.002,220,coat=.32)
iv=mat('02 / Warm porcelain','e7dfca',.24,.33,.001,270)
al=mat('03 / Satin aluminium','dadbd6',.87,.295,.0006,300)
chrome=mat('04 / Nickel','dee1df',.94,.17)
ink=mat('05 / Anthracite','172127',.3,.31,.001)
rub=mat('06 / Vulcanized rubber','141616',.06,.53,.002)
red=mat('07 / Vermilion','ff521d',.24,.26,coat=.35)
tape=mat('08 / Oxide','452017',.36,.34)
lit=mat('09 / Tungsten','ffab42',.07,.42,emit=.69)
hot=mat('10 / Pilot','ff2906',.2,.25,emit=3)
cream=mat('11 / Silkscreen','fff2d6',.08)
brass=mat('12 / Brass','d69244',.82,.24)
def text(string,x,y,z,h,a,n='Print'):
 d=D.curves.new(n,'FONT');d.body=string;d.align_x='CENTER';d.align_y='CENTER';d.size=h;d.offset=h*.008;d.extrude=.0009;d.space_character=1.12
 return obj(n+' • '+string,d,(x,y,z),a)
def screw(x,y,z):
 cyl('M3 | seat',(x,y,z),.077,.011,ink,.004,32)
 cyl('M3 | head',(x,y,z+.009),.065,.025,chrome,.009,32)
 box('M3 | slot',(x,y,z+.022),(.095,.016,.003),ink).rotation_euler.z=random.random()*pi
group('01   Housing  |  机身')
for x in [-2.55,2.55]:
 for y in [-2.9,2.9]:cyl('Isolation foot',(x,y,.10),.28,.2,rub,.04)
box('Enamel shell',(0,0,.68),(6.36,7.52,1.1),teal,.145,.42)
box('Gasket',(0,0,1.18),(6.34,7.49,.074),rub,.021,.4)
box('Rolled rim',(0,0,1.243),(6.37,7.53,.1),chrome,.024,.42)
box('Deck',(0,0,1.31),(6.29,7.46,.14),iv,.048,.39)
for x in [-2.88,2.88]:
 for y in [-3.38,3.38,.04]:screw(x,y,1.38)
for k in [-1,1]:
 for i in range(23):
  o=box('Air intake',(k*3.18, .14+i*.115,.68),(.014,.064,.51),rub,.006)
 for y in [-2.65,-2.38]:
  cyl('Pin',(k*3.19,y,.72),.075,.07,chrome,.01).rotation_euler.y=pi/2
 box('Carrying arm',(k*3.246,-3.56,.695),(.115,2.36,.31),chrome,.05)
 cyl('Pivot',(k*3.31,-2.54,.7),.209,.12,ink,.028).rotation_euler.y=pi/2
 cyl('Pivot',(k*3.38,-2.54,.7),.137,.036,al,.01).rotation_euler.y=pi/2
box('Handle',(0,-4.67,.7),(6.55,.185,.32),chrome,.074)
box('Grip',(0,-4.67,.7),(4.53,.397,.479),ink,.14)
for k in [-1,1]:
 for i in range(4):box('Grip inlay',(k*(1.90+.065*i),-4.67,.7),(.021,.408,.485),al,.009)
for x in [-2.45,-1.98,-1.51]:
 for y,r,h,a in [(-3.773,.18,.075,chrome),(-3.817,.12,.022,ink),(-3.831,.079,.024,brass),(-3.85,.055,.023,rub)]:
  cyl('Jack',(x,y,.7),r,h,a,.009).rotation_euler.x=pi/2
for i in range(26): box('Speaker',(0.25+i*.096,-3.762,.695),(.05,.015,.51),rub,.006)
group('02   Tape path  |  磁带传动')
for k in [-1,1]:
 x=k*1.462;y=1.725
 cyl('Spindle mount',(x,y,1.435),1.39,.102,ink,.02,128)
 cyl('Lower flange',(x,y,1.522),1.366,.06,al,.016,128)
 R=1.19 if k<0 else .91
 cyl('Tape pack',(x,y,1.684),R,.254,tape,.005,160)
 for j in range(20):ring('Layers',x,y,1.811,R-j*.014,.002,rub)
 angle=math.atan2(1.702,.688)-math.acos((R-.215)/math.hypot(.688,1.702))
 pts=[(x+k*R*cos(i*angle/16),y-R*sin(i*angle/16)) for i in range(17)]+[(k*(2.15+.215*cos(t)),.023-.215*sin(t)) for t in [angle+(pi/2-angle)*i/16 for i in range(17)]]+[(0,-.192)]
 mesh('6.3 mm ribbon',[(u,v,z) for u,v in pts for z in [1.571,1.793]],[(i,i+1,i+3,i+2) for i in range(0,len(pts)*2-2,2)],(0,0,0),tape)
 for xx,yy,r in [(2.15,.023,.212),(1.682,-.35,.147)]:
  for z,rr,hh,a in [(1.44,r+.045,.09,ink),(1.627,r,.33,rub),(1.806,r+.001,.04,al),(1.842,r*.55,.04,chrome)]:
   cyl('Roller',(xx*k,yy,z),rr,hh,a,.012)
  screw(xx*k,yy,1.86)
 group(('03   Supply' if k<0 else '04   Take-up')+'  |  卷轴')
 hub=obj('DRIVE.'+('L' if k<0 else 'R'),None,(x,y,1.86));hub.empty_display_size=.3
 disk=cyl('Slotted flange',(0,0,0),1.366,.087,al,0,192)
 bpy.context.view_layer.objects.active=disk
 for j in range(3):
  t=j*tau/3
  cutter=cyl('tool',(.786*cos(t),.786*sin(t),0),.36,.44,ink,0,72)
  cutter.scale.y=1.26;cutter.rotation_euler.z=t
  mod=disk.modifiers.new('Aperture','BOOLEAN');mod.object=cutter;mod.operation='DIFFERENCE'
  bpy.ops.object.modifier_apply(modifier=mod.name);D.objects.remove(cutter,do_unlink=True)
 bevel(disk,.015,3)
 for r in [1.302,1.273,.391]:ring('Engraved rim',0,0,.043,r,.005,ink)
 for z,r,h,a in [(.059,.33,.055,ink),(.10,.285,.057,al),(.134,.17,.028,chrome),(.155,.122,.027,ink)]:
  cyl('Hub',(0,0,z),r,h,a,.009)
 box('Key',(0,0,.185),(.18,.06,.04),red,.012)
 for j in range(3):
  t=(j+.5)*tau/3
  screw(.64*cos(t),.64*sin(t),.044)
  if j==0:
   for q in range(3):
    u=t+.065*(q-1)
    box('Registration',(1.098*cos(u),1.098*sin(u),.046),(.228,.043,.004),red).rotation_euler.z=u
  else:
   o=text('TALA' if j==1 else 'R   7',1.03*cos(t),1.03*sin(t),.046,.18,ink);o.rotation_euler.z=t-pi/2
 for o in list(C.objects):
  if o!=hub:o.parent=hub
 for frame,angle in [(1,.37*k),(145,.37*k-tau*(3 if k<0 else 4))]:
  hub.rotation_euler.z=angle;hub.keyframe_insert('rotation_euler',index=2,frame=frame)
 for fc in hub.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
  for pt in fc.keyframe_points:pt.interpolation='LINEAR'
 group('Transport  |  '+str(k))
group('05   Bridge  |  磁头')
box('Head guard',(0,-.197,1.636),(2.828,.884,.492),teal,.091,.184)
box('Bridge trim',(0,-.197,1.884),(2.56,.64,.021),ink,.008,.12)
text('T A L A',-.34,-.18,1.896,.38,cream)
for j,h in enumerate([.12,.24,.37,.25,.15]):box('Wave logo',(-1.11+j*.07,-.182,1.898),(.041,h,.007),red)
text('S T E R E O',.795,-.12,1.896,.109,cream)
text('F T    /    0 7',.795,-.312,1.896,.111,cream)
for k in [-1,1]:
 for j in range(14):
  box('Vent',(k*(2.14+.047*j),-.58,1.383),(.024,.419,.009),ink,.003)
text('F I E L D    R E C O R D E R      /      S E R I E S    0 7',0,3.418,1.382,.114,ink)
group('06   Console  |  仪表与按键')
box('Fascia',(0,-2.182,1.422),(5.969,2.465,.119),teal,.044,.19)
for x in [-1.991,-.259]:
 y=-1.625
 box('Bezel',(x,y,1.526),(1.639,.909,.141),ink,.04,.079)
 box('Nickel trim',(x,y,1.6),(1.531,.804,.019),al,.008,.048)
 box('VU paper',(x,y,1.612),(1.461,.741,.014),lit,.005,.046)
 for i in range(29):
  t=(i-14)*.043;L=.098 if i%4==0 else .05
  o=box('VU scale',(x+.99*sin(t),y-.828+.99*cos(t),1.624),(.027,L,.005),ink if i<21 else red)
  o.rotation_euler.z=-t
 text('VU',x,y-.033,1.625,.109,ink)
 for i,string in enumerate(['-20','-10','-5','0','+3']):
  t=(i-2)*.269;text(string,x+1.108*sin(t),y-.828+1.108*cos(t),1.626,.064,ink)
 box('VU pivot cover',(x,y-.285,1.646),(.644,.15,.048),ink,.02,.047)
 o=box('Pointer',(0,.316,0),(.027,.632,.012),rub);pivot=obj('VU • '+str(x),None,(x,y-.332,1.637));o.parent=pivot
 for f in range(1,146,4):
  pivot.rotation_euler.z=.15+.42*sin((f-1)*tau/24+x)*cos((f-1)*tau/36);pivot.keyframe_insert('rotation_euler',frame=f)
for x,y,r,label in [(1.318,-1.687,.395,'L'),(2.352,-1.687,.395,'R'),(2.034,-2.789,.398,'MONITOR')]:
 cyl('Seat',(x,y,1.506),r+.025,.058,ink,.006)
 cyl('Knurl',(x,y,1.688),r*.87,.35,ink,.026)
 for j in range(44):
  t=j*tau/44
  box('Flute',(x+r*.865*cos(t),y+r*.865*sin(t),1.687),(.025,.021,.261),rub,.004).rotation_euler.z=t
 for j in range(21):
  t=-.74+j*.23
  box('Gain scale',(x+.442*cos(t),y+.442*sin(t),1.485),(.089 if j%5==0 else .047,.016,.006),cream).rotation_euler.z=t
 cyl('Dial',(x,y,1.868),r*.799,.056,al,.014)
 ring('Hairline',x,y,1.897,.279,.005,chrome)
 t=x*2.33
 box('Index',(x+.228*cos(t),y+.228*sin(t),1.899),(.171,.033,.005),red).rotation_euler.z=t
 text(label,x,y-.466,1.484,.088,cream)
box('Key well',(-.806,-2.765,1.531),(4.116,.878,.128),ink,.05)
for j in range(6):
 x=-2.49+.67*j;y=-2.757
 box('Keycap',(x,y,1.671),(.618,.753,.266),red if j==0 else iv,.045)
 if j==0:cyl('Record',(x,y,1.808),.098,.009,ink)
 if j==1:box('Stop',(x,y,1.808),(.177,.177,.009),ink)
 if j==5:
  for u in [-.055,.055]:box('Pause',(x+u,y,1.81),(.056,.222,.01),ink)
 if j in (2,3,4):
  for u in ([0] if j==2 else [-.086,.086]):
   o=extr('Play',[(-.073,-.109),(.083,0),(-.073,.109)],.01,(x+u,y,1.807),ink)
   if j==3:o.rotation_euler.z=pi
for j in range(3):
 x=-.24+j*.24;cyl('LED bezel',(x,-.813,1.399),.069,.032,ink,.006);cyl('Status',(x,-.813,1.427),.047,.038,hot if j==0 else rub,.012)
group('07   Studio  |  摄影棚')
box('Seamless',(0,0,-.1),(200,200,.2),mat('Paper','d19e73',0,.64))
bg.inputs[0].default_value=col('fff2dd');bg.inputs[1].default_value=.32
light('Key',(-7,1,7),(0,0,0),990,4,'fff4e7',3)
light('Strip',(5,2,6),(0,0,1),685,2,'d3eaff',6)
light('Fill',(1,-6,5),(0,0,1),235,5,'fff5de')
light('Back rim',(-1,10,4),(0,0,1),930,4,'ffd5a5',1)
s.camera=cam('01 | Cover',(6,-13.8,20),(0,-.61,1),68)
detail=cam('02 | VU',(-3.6,-7.55,6.55),(-.4,-1.44,1.61),72,.24)
for i,n in [(1,'Start'),(49,'Review A'),(97,'Review B'),(145,'Loop seam')]:s.timeline_markers.new(n,frame=i)
s.frame_set(1)
save('TALA',2160,2160,'TALA / FT-07   •   24 fps   •   1–144\nDRIVE.L / DRIVE.R: linear rotation, 3 and 4 turns. Frame 145 repeats frame 1. VU pointers are stylized, not audio-driven.\nAlternate camera 02 | VU. Built with Blender Python. No external textures.')
render('TALA',2160 if final else 840,2160 if final else 840,60 if final else 9)
if final:
 s.camera=detail;s.frame_set(49);render('TALA_detail',1920,1080,48)
