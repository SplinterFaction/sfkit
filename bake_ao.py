"""blender: bake ambient occlusion of an s3o into its own texture sheet"""
import bpy,sys,os,math
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
import s3o,numpy as np
from mathutils import Matrix
a=sys.argv[sys.argv.index('--')+1:]; m=s3o.load(os.path.join(here,a[0])); S=int(a[2]); dist=float(a[3]); bake=a[4].split(',')
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'
pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='OPTIX'; pr.get_devices()
for d in pr.devices: d.use=d.type=='OPTIX'
sc.cycles.device='GPU'; sc.cycles.samples=128
w=bpy.data.worlds.new('w'); sc.world=w; w.light_settings.distance=dist
im=bpy.data.images.new('ao',S,S,float_buffer=False); im.colorspace_settings.name='Non-Color'
mt=bpy.data.materials.new('m'); mt.use_nodes=True; n=mt.node_tree.nodes.new('ShaderNodeTexImage'); n.image=im; mt.node_tree.nodes.active=n
C=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1))); seen=set(); obs=[]
for p,o,_ in s3o.walk(m['root']):
    if not len(p['tris']): continue
    me=bpy.data.meshes.new(p['name']); v=p['verts']; me.from_pydata(v[:,:3].tolist(),[],p['tris'].tolist())
    uv=me.uv_layers.new(); li=np.array([l.vertex_index for l in me.loops]); q=v[li][:,6:8].copy(); uv.data.foreach_set('uv',q.astype('f4').ravel())
    me.materials.append(mt); ob=bpy.data.objects.new(p['name'],me); ob.matrix_world=C@Matrix.Translation(o); sc.collection.objects.link(ob)
    if p['name'] in bake: obs.append(ob)
gy=float(a[5]) if len(a)>5 else 0.   # ground height: far down for aircraft
g=bpy.data.meshes.new('g'); g.from_pydata([(-400,-400,gy),(400,-400,gy),(400,400,gy),(-400,400,gy)],[],[(0,1,2,3)]); sc.collection.objects.link(bpy.data.objects.new('g',g))
sc.render.bake.margin=2; first=True
for ob in obs:
    bpy.ops.object.select_all(action='DESELECT'); ob.select_set(True); bpy.context.view_layer.objects.active=ob
    sc.render.bake.use_clear=first; bpy.ops.object.bake(type='AO'); first=False
im.filepath_raw=os.path.join(here,a[1]); im.file_format='PNG'; im.save()
