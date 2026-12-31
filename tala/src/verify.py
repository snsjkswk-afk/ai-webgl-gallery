import bpy,sys,json,math
from pathlib import Path
from bpy_extras.object_utils import world_to_camera_view
root=Path(__file__).resolve().parent.parent
for n in ['TALA']:
 bpy.ops.wm.open_mainfile(filepath=str(root/'out'/(n+'.blend')))
 s=bpy.context.scene
 missing=[p for p in bpy.utils.blend_paths(absolute=True,packed=False) if p and not Path(p).exists()]
 assert not missing,missing
 info=dict(version=bpy.app.version_string,objects=len(s.objects),meshes=sum(o.type=='MESH' for o in s.objects),materials=len([m for m in bpy.data.materials if m.users]),cameras=[o.name for o in s.objects if o.type=='CAMERA'],collections=[o.name for o in s.collection.children],missing=missing,frames=[s.frame_start,s.frame_end],resolution=[s.render.resolution_x,s.render.resolution_y])
 if n=='TALA':
  moving=[o for o in s.objects if o.animation_data and o.animation_data.action]
  info['test']={}
  for f in [1,37,49,73,97,109,144,145]:
   s.frame_set(f)
   info['test'][f]={o.name:round(math.degrees(o.rotation_euler.z),4) for o in moving}
  assert len(moving)>=4
  for o in moving:
   d=info['test'][145][o.name]-info['test'][1][o.name]
   assert abs(d-round(d/360)*360)<.001
  for key,num in [('DRIVE.L',3),('DRIVE.R',4)]:
   for f in range(1,146):
    s.frame_set(f)
    assert abs(math.degrees(s.objects[key].rotation_euler.z)-info['test'][1][key]+(f-1)*360*num/144)<.001
 (root/'out'/(n+'_check.json')).write_text(json.dumps(info,ensure_ascii=False,indent=2),encoding='utf8')
 print(info)
