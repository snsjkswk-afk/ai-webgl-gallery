import bpy,sys
from pathlib import Path
root=Path(__file__).resolve().parent.parent
s=bpy.context.scene
s.render.engine='BLENDER_WORKBENCH'
s.display.render_aa='8'
sh=s.display.shading;sh.light='STUDIO';sh.color_type='MATERIAL'
sh.show_shadows=False;sh.show_cavity=True;sh.cavity_type='BOTH'
sh.curvature_ridge_factor=1.42;sh.curvature_valley_factor=1.12
s.render.resolution_x=1080;s.render.resolution_y=1080
s.render.filepath=str(root/'frames'/'loop_')
s.render.image_settings.file_format='PNG';s.render.image_settings.compression=12
s.render.use_overwrite=False
s.camera.location=(0,-.51,20)
s.camera.rotation_euler=(0,0,0)
s.camera.data.type='ORTHO';s.camera.data.ortho_scale=9.78
from mathutils import Vector
from math import tau,cos,sin
s.view_settings.exposure=.5
bpy.data.materials['Paper'].diffuse_color=(.095,.133,.145,1)
for f in range(1,146):
 t=(f-1)*tau/144
 c=s.camera;c.location=(6.7*sin(t),-5.4-4*cos(t),19)
 # Keep the control panel aligned to the lower edge
 c.rotation_euler=Vector((0,0,1)).rotation_difference((c.location-Vector((0,-.51,1.05))).normalized()).to_euler()
 c.keyframe_insert('location',frame=f);c.keyframe_insert('rotation_euler',frame=f)
s.frame_set(1)
if 'test' in sys.argv:s.frame_end=2
bpy.ops.render.render(animation=True)
