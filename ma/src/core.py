import bpy, math, sys, random, os
from math import pi,sin,cos,tau,radians,sqrt
from mathutils import Vector,Matrix
from pathlib import Path
root=Path(__file__).resolve().parent.parent
out=root/'out'; check=root/'check'
out.mkdir(exist_ok=True);check.mkdir(exist_ok=True)
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
final='final' in args
draft='draft' in args
random.seed(55)
bpy.ops.wm.read_factory_settings(use_empty=True)
D=bpy.data
s=bpy.context.scene
s.render.engine='CYCLES'
p=bpy.context.preferences.addons['cycles'].preferences
# Keep factory CPU rendering available on machines without CUDA.
s.cycles.device='CPU'
if 'cpu' not in args:
 try:
  p.compute_device_type='CUDA'
  p.refresh_devices()
  for d in p.devices:d.use=d.type=='CUDA'
  if any(d.use for d in p.devices):s.cycles.device='GPU'
 except (TypeError,RuntimeError):
  s.cycles.device='CPU'
s.cycles.samples=64;s.cycles.use_denoising=True;s.cycles.max_bounces=6
s.cycles.sample_clamp_indirect=6
s.cycles.adaptive_threshold=.018
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
s.render.resolution_percentage=100
s.render.fps=24;s.frame_end=144
s.world=D.worlds.new('Ambience');s.world.use_nodes=True
W=s.world.node_tree;bg=W.nodes.get('Background')
def col(c):
 if type(c)!=str:return c
 return tuple((int(c[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
def group(name):
 global C
 C=D.collections.new(name);s.collection.children.link(C)
def mat(n,c,m=0,r=.4,bump=0,scale=85,emit=0,coat=0):
 a=D.materials.new(n);a.use_nodes=True;a.diffuse_color=col(c);t=a.node_tree
 b=t.nodes.get('Principled BSDF');b.location=(120,180)
 for key,v in [('Base Color',col(c)),('Metallic',m),('Roughness',r),('Coat Weight',coat),('Emission Color',col(c)),('Emission Strength',emit)]:b.inputs[key].default_value=v
 if bump:
  q=node(t,'TexNoise',-460,30);q.inputs['Scale'].default_value=scale;q.inputs['Detail'].default_value=3
  h=node(t,'Bump',-160,0);h.inputs['Strength'].default_value=.42;h.inputs['Distance'].default_value=bump
  t.links.new(q.outputs[0],h.inputs['Height']);t.links.new(h.outputs[0],b.inputs['Normal'])
 return a
def node(t,k,x,y):
 o=t.nodes.new('ShaderNode'+k);o.location=(x,y);return o
def obj(n,d,loc,a=None):
 o=D.objects.new(n,d);C.objects.link(o);o.location=loc
 if a and not len(d.materials):d.materials.append(a)
 return o
def mesh(n,v,f,loc,a):
 d=D.meshes.new(n);d.from_pydata(v,[],f);d.update()
 return obj(n,d,loc,a)
def bevel(o,e,seg=4):
 if e:
  b=o.modifiers.new('Edge highlights','BEVEL');b.width=e;b.segments=seg;b.harden_normals=True
  b.limit_method='ANGLE';b.angle_limit=.45
  o.modifiers.new('Face normals','WEIGHTED_NORMAL')
 return o
def extr(n,P,h,loc,a,e=0):
 N=len(P)
 v=[(x,y,z) for z in (-h/2,h/2) for x,y in P]
 f=[tuple(reversed(range(N))),tuple(range(N,2*N))]+[(i,(i+1)%N,N+(i+1)%N,i+N) for i in range(N)]
 return bevel(mesh(n,v,f,loc,a),e)
def box(n,loc,size,a,e=0,R=0):
 x,y,h=size;x/=2;y/=2
 if R:
  P=[(u*(x-R)+R*cos(t),v*(y-R)+R*sin(t)) for j,(u,v) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]) for t in [(j+i/10)*pi/2 for i in range(11)]]
 else:P=[(x,y),(-x,y),(-x,-y),(x,-y)]
 return extr(n,P,h,loc,a,e)
def cyl(n,loc,r,h,a,e=0,N=80):
 o=extr(n,[(r*cos(i*tau/N),r*sin(i*tau/N)) for i in range(N)],h,loc,a,e)
 for poly in list(o.data.polygons)[2:]:poly.use_smooth=True
 return o
def tube(n,pts,r,a,loop=False,smooth=False):
 d=D.curves.new(n,'CURVE');d.dimensions='3D';d.bevel_depth=r;d.bevel_resolution=3;d.resolution_u=16
 sp=d.splines.new('BEZIER' if smooth else 'POLY')
 if smooth:
  sp.bezier_points.add(len(pts)-1)
  for b,pt in zip(sp.bezier_points,pts):b.co=pt;b.handle_left_type=b.handle_right_type='AUTO'
 else:
  sp.points.add(len(pts)-1)
  for b,pt in zip(sp.points,pts):b.co=(*pt,1)
 sp.use_cyclic_u=loop
 return obj(n,d,(0,0,0),a)
def ring(n,x,y,z,r,w,a,N=128):
 return tube(n,[(x+r*cos(i*tau/N),y+r*sin(i*tau/N),z) for i in range(N)],w,a,True)
def aim(o,t):
 o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler();return o
def light(n,loc,t,pow,size,c='ffffff',height=0):
 d=D.lights.new(n,'AREA');d.energy=pow;d.color=col(c)[:3];d.shape='DISK';d.size=size
 if height:d.shape='RECTANGLE';d.size_y=height
 return aim(obj(n,d,loc),t)
def cam(n,loc,t,lens,ap=0):
 d=D.cameras.new(n);d.lens=lens;d.passepartout_alpha=1
 if ap:d.dof.use_dof=True;d.dof.focus_distance=(Vector(t)-Vector(loc)).length;d.dof.aperture_fstop=ap
 return aim(obj(n,d,loc),t)
def save(n,w,h,notes):
 s.render.resolution_x=w;s.render.resolution_y=h
 s.render.filepath='//'+n+'_'
 s.render.image_settings.file_format='PNG'
 for screen in D.screens:
  for ar in screen.areas:
   if ar.type=='VIEW_3D':
    a=ar.spaces.active;a.region_3d.view_perspective='CAMERA';a.region_3d.view_camera_zoom=12
    a.overlay.show_overlays=False;a.shading.color_type='MATERIAL';a.shading.show_cavity=True;a.shading.cavity_type='BOTH'
 D.texts.new('00 • README').write(notes)
 bpy.context.preferences.filepaths.save_version=0
 for scr in D.screens:
  for ar in scr.areas:
   for sp in ar.spaces:
    if sp.type=='FILE_BROWSER' and sp.params:sp.params.directory=b'/'*128;sp.params.directory=b'//'
 bpy.ops.file.pack_all()
 bpy.ops.wm.save_as_mainfile(filepath=str((out if final else check)/(n+'.blend')),compress=True)
def render(n,w,h,S=12):
 s.render.resolution_x=w;s.render.resolution_y=h;s.cycles.samples=S
 s.render.filepath=str((out if final else check)/(n+'.png'))
 bpy.ops.render.render(write_still=True)
