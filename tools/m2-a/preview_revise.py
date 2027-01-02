import bpy,sys,math,json
from pathlib import Path
from mathutils import Vector
root=Path(sys.argv[sys.argv.index('--')+1]);id=sys.argv[sys.argv.index('--')+2];region='rebenland' if id.startswith('RE') else 'tannicht';p=root/region/id
out=root/'renders'/id;out.mkdir(parents=True,exist_ok=True)
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=12;s.cycles.use_denoising=False;s.render.resolution_x=560;s.render.resolution_y=320;s.render.resolution_percentage=100;s.render.image_settings.file_format='JPEG';s.world.color=(.65,.65,.65);s.render.threads_mode='FIXED';s.render.threads=8
s.view_settings.view_transform='AgX'
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam;cam.data.lens=40;cam.data.clip_end=350
def track(o,target):o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.light_add(type='SUN',location=(10,-10,20));l=bpy.context.object;l.data.energy=2;l.data.angle=.13;track(l,(0,0,0))
bpy.ops.object.light_add(type='AREA',location=(0,-8,5));fill=bpy.context.object;fill.data.energy=950;fill.data.shape='DISK';fill.data.size=8;track(fill,(0,0,2))
bpy.ops.mesh.primitive_plane_add(size=350,location=(0,0,-.015));g=bpy.context.object;mt=bpy.data.materials.new('neutral ground');mt.diffuse_color=(.22,.25,.19,1);g.data.materials.append(mt)
for f in sorted(p.glob('*_v2_lod*.glb')):
 bpy.ops.import_scene.gltf(filepath=str(f));obs=list(bpy.context.selected_objects);lev=int(f.stem[-1]);d=[8,40,120][lev]
 # +Z in glTF = -Y Blender.
 h=max((o.dimensions.z for o in obs if o.type=='MESH'),default=1.6);d+=4.5 if id in ['RE-006','RE-007','TA-004'] else 2.5 if id=='TA-005' else 0;cam.data.lens=10 if lev==0 and h>23 else 14 if lev==0 and h>14 else 18 if lev==0 and h>6 else 32 if lev==1 and h>23 else 40;cam.data.lens=27 if id=='TA-005' and lev==0 else cam.data.lens;cam.location=(d*.22,-d*.976,1.6);track(cam,(0,0,max(1.1,h*.45)));s.render.filepath=str(out/(f.stem+'.jpg'));bpy.ops.render.render(write_still=True)
 for o in obs:bpy.data.objects.remove(o,do_unlink=True)
