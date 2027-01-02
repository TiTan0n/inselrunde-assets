import bpy, math, sys
from mathutils import Vector
from pathlib import Path
root=Path(sys.argv[sys.argv.index('--')+1]).resolve();out=root/'preview_parts';out.mkdir(exist_ok=True)
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
scene=bpy.context.scene
scene.render.engine='CYCLES';scene.cycles.samples=24;scene.cycles.use_denoising=False
scene.render.resolution_x=560;scene.render.resolution_y=360;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='JPEG'
scene.world.color=(.2,.2,.2)
scene.view_settings.view_transform='AgX'
bpy.ops.object.camera_add();cam=bpy.context.object;scene.camera=cam;cam.data.type='ORTHO'
def track(obj, target):obj.rotation_euler=(Vector(target)-obj.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.light_add(type='SUN',location=(1,-5,9));sun=bpy.context.object;sun.data.energy=2.3;sun.data.angle=.11;track(sun,(0,0,0))
bpy.ops.object.light_add(type='AREA',location=(-6,-7,11));l=bpy.context.object;l.data.energy=1300;l.data.shape='DISK';l.data.size=10;track(l,(0,0,0))
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.045));ground=bpy.context.object
mat=bpy.data.materials.new('preview neutral');mat.diffuse_color=(.42,.45,.48,1);ground.data.materials.append(mat)
for p in (sys.argv[sys.argv.index('--')+2:] or ['wall_a','wall_b','wall_c','foot','slope_a','slope_b']):
    bpy.ops.import_scene.gltf(filepath=str(root/'stelvio/ST-003'/f'st-003_{p}_v3_lod0.glb'))
    obs=list(bpy.context.selected_objects)
    w=max(o.dimensions.x for o in obs);h=max(o.dimensions.z for o in obs)
    cam.location=(w*.24,-w*1.35,h*.65+w*.27);track(cam,(0,0,h*.48));cam.data.ortho_scale=w*1.20
    scene.render.filepath=str(out/f'{p}.jpg');bpy.ops.render.render(write_still=True)
    for o in obs:bpy.data.objects.remove(o,do_unlink=True)
