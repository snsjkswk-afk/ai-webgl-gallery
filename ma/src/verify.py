"""Verify the released gallery scene with Blender in background mode."""
from pathlib import Path
import json
import bpy
from bpy_extras.object_utils import world_to_camera_view

out = Path(__file__).resolve().parents[1] / 'out'
bpy.ops.wm.open_mainfile(filepath=str(out / 'MA.blend'))
scene = bpy.context.scene
missing = [path for path in bpy.utils.blend_paths(absolute=True, packed=False)
           if path and not Path(path).exists()]
assert not missing, missing
assert scene.camera.name == '01 | Axial'
assert scene.render.engine == 'CYCLES'
assert scene.frame_start == scene.frame_end == 1
assert (scene.render.resolution_x, scene.render.resolution_y) == (2048, 1152)
lenses = {'01 | Axial': 32, '02 | From the steps': 49}
for name, lens in lenses.items():
    camera = scene.objects[name]
    assert camera.type == 'CAMERA' and camera.data.lens == lens
    for target in ['Equator', 'Sundisc']:
        x, y, z = world_to_camera_view(scene, camera, scene.objects[target].matrix_world.translation)
        assert 0 < x < 1 and 0 < y < 1 and z > 0, (name, target)
info = dict(version=bpy.app.version_string, objects=len(scene.objects),
            meshes=sum(o.type=='MESH' for o in scene.objects),
            materials=len([m for m in bpy.data.materials if m.users]),
            cameras=[o.name for o in scene.objects if o.type=='CAMERA'],
            collections=[o.name for o in scene.collection.children], missing=missing,
            frames=[scene.frame_start,scene.frame_end],
            resolution=[scene.render.resolution_x,scene.render.resolution_y])
(out / 'MA_check.json').write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding='utf8')
print(info)
