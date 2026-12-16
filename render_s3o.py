"""blender -b --python render_s3o.py -- job.json : Cycles renders of s3o files with the game's texture rules."""
import bpy,sys,json,math,os
from mathutils import Matrix,Vector
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
import s3o, numpy as np
job=json.load(open(sys.argv[sys.argv.index('--')+1]))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='CYCLES'
pr=bpy.context.preferences.addons['cycles'].preferences
pr.compute_device_type='OPTIX'; pr.get_devices()
for d in pr.devices: d.use=d.type=='OPTIX'
sc.cycles.device='GPU'; sc.cycles.samples=job.get('samples',96); sc.cycles.use_denoising=True
sc.view_settings.view_transform='Filmic'; sc.view_settings.look='Medium High Contrast'
sc.view_settings.exposure=job.get('exposure',0)
def P(p): return os.path.join(here,p)
def lin(c): return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
def img(p,cs):
    i=bpy.data.images.load(P(p),check_existing=False); i.colorspace_settings.name=cs; i.alpha_mode='CHANNEL_PACKED'; return i
def material(m):
    mt=bpy.data.materials.new('u'); mt.use_nodes=True; n=mt.node_tree.nodes; l=mt.node_tree.links
    bs=n['Principled BSDF']; N=n.new
    t1=N('ShaderNodeTexImage'); t1.image=img(m['tex1'],'sRGB')
    if m.get('tex1a'): ta=N('ShaderNodeTexImage'); ta.image=img(m['tex1a'],'Non-Color'); A=ta.outputs['Color']
    else: A=t1.outputs['Alpha']
    t2=N('ShaderNodeTexImage'); t2.image=img(m['tex2'],'Non-Color')
    mix=N('ShaderNodeMixRGB'); mr=N('ShaderNodeMapRange'); mr.inputs[1].default_value=.2; mr.inputs[2].default_value=.9; l.new(A,mr.inputs[0]); l.new(mr.outputs[0],mix.inputs[0]);   # faint mask on fixed-colour glows would tint them
    l.new(t1.outputs['Color'],mix.inputs[1]); mix.inputs[2].default_value=lin(m['team'])
    l.new(mix.outputs[0],bs.inputs['Base Color'])
    sp=N('ShaderNodeSeparateRGB'); l.new(t2.outputs['Color'],sp.inputs[0])
    def ma(op,a,b,clamp=False):
        x=N('ShaderNodeMath'); x.operation=op; x.use_clamp=clamp
        for i,v in enumerate((a,b)):
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: l.new(v,x.inputs[i])
        return x.outputs[0]
    g=sp.outputs['G']
    l.new(ma('MULTIPLY',g,.4),bs.inputs['Metallic'])
    l.new(ma('MAXIMUM',ma('SUBTRACT',.95,ma('MULTIPLY',g,1.1)),.3),bs.inputs['Roughness'])
    # the game: glow = red * (0.3 + 1.2 * team mask)
    e=ma('MULTIPLY',sp.outputs['R'],ma('ADD',.3,ma('MULTIPLY',A,1.2)),True)
    l.new(mix.outputs[0],bs.inputs['Emission']); l.new(ma('MULTIPLY',e,job.get('glow',1.5)),bs.inputs['Emission Strength'])
    if m.get('normal'):
        nt=N('ShaderNodeTexImage'); nt.image=img(m['normal'],'Non-Color'); nm=N('ShaderNodeNormalMap')
        l.new(nt.outputs['Color'],nm.inputs['Color']); l.new(nm.outputs[0],bs.inputs['Normal'])
    return mt
C=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)))   # spring xyz -> blender
def build(md):
    m=s3o.load(P(md['s3o'])); mat=material(md); pose=md.get('pose',{})
    base=Matrix.Translation(md.get('at',(0,0,0)))@Matrix.Rotation(math.radians(md.get('yaw',0)),4,'Y')
    def rec(p,M):
        M=M@Matrix.Translation(p['off'])
        r=pose.get(p['name'])
        if r: M=M@Matrix.Rotation(math.radians(r[1]),4,'Y')@Matrix.Rotation(math.radians(r[0]),4,'X')
        if len(p['tris']):
            me=bpy.data.meshes.new(p['name']); v=p['verts']
            t=p['tris']
            me.from_pydata(v[:,:3].tolist(),[],t.tolist())
            uv=me.uv_layers.new(name='uv'); li=np.array([l.vertex_index for l in me.loops])
            q=v[li][:,6:8].copy(); uv.data.foreach_set('uv',q.astype('f4').ravel())
            me.use_auto_smooth=True; me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
            me.normals_split_custom_set(v[li][:,3:6].tolist())
            me.materials.append(mat)
            o=bpy.data.objects.new(p['name'],me); o.matrix_world=C@M; sc.collection.objects.link(o)
        for c in p['children']: rec(c,M)
    rec(m['root'],base)
for md in job['models']: build(md)
# ground and light
g=bpy.data.meshes.new('g'); s=3000; g.from_pydata([(-s,-s,0),(s,-s,0),(s,s,0),(-s,s,0)],[],[(0,1,2,3)])
go=bpy.data.objects.new('g',g); sc.collection.objects.link(go)
gm=bpy.data.materials.new('g'); gm.use_nodes=True; b=gm.node_tree.nodes['Principled BSDF']
b.inputs['Base Color'].default_value=lin(job.get('ground',(.42,.38,.33))); b.inputs['Roughness'].default_value=.95
if job.get('dirt',True):
    n=gm.node_tree.nodes; l=gm.node_tree.links
    tc=n.new('ShaderNodeTexCoord'); nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=.03; nz.inputs['Detail'].default_value=14; nz.inputs['Roughness'].default_value=.65
    l.new(tc.outputs['Object'],nz.inputs['Vector']); r=n.new('ShaderNodeValToRGB'); c=job.get('ground',(.42,.38,.33))
    r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.72
    r.color_ramp.elements[0].color=lin([x*.62 for x in c]); r.color_ramp.elements[1].color=lin([min(1,x*1.25) for x in c])
    l.new(nz.outputs['Fac'],r.inputs[0]); l.new(r.outputs[0],b.inputs['Base Color'])
    bm=n.new('ShaderNodeBump'); bm.inputs['Strength'].default_value=.5; bm.inputs['Distance'].default_value=2; l.new(nz.outputs['Fac'],bm.inputs['Height']); l.new(bm.outputs[0],b.inputs['Normal'])
g.materials.append(gm)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True
sk=w.node_tree.nodes.new('ShaderNodeTexSky'); sk.sky_type='NISHITA'; sk.sun_disc=False; sk.sun_elevation=math.radians(40); sk.sun_rotation=math.radians(job.get('skyrot',140))
w.node_tree.links.new(sk.outputs[0],w.node_tree.nodes['Background'].inputs[0]); w.node_tree.nodes['Background'].inputs[1].default_value=job.get('sky',.16)
L=bpy.data.lights.new('sun','SUN'); L.energy=job.get('sun',3.6); L.angle=math.radians(1.2); L.color=(1,.95,.87)
lo=bpy.data.objects.new('sun',L); sc.collection.objects.link(lo)
d=Vector(job.get('sundir',(-.55,.6,-1))).normalized(); lo.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
cam.clip_end=20000
for sh in job['shots']:
    # yaw 0 looks at the unit's front, pitch = degrees above horizon
    y,p=math.radians(sh['yaw']),math.radians(sh['pitch']); t=Vector(sh.get('target',(0,26,0)))
    dirn=Vector((math.sin(y)*math.cos(p),math.sin(p),math.cos(y)*math.cos(p)))
    pos=t+dirn*sh['dist']
    co.location=(C@pos.to_4d()).to_3d()
    f=(C.to_3x3()@(-dirn))
    up=sh.get('up')
    if sh['pitch']>=89.9:
        # straight down, unit front pointing up the image
        co.rotation_euler=(0,0,math.pi+math.radians(sh['yaw']))
    else: co.rotation_euler=f.to_track_quat('-Z','Y').to_euler()
    if 'ortho' in sh: cam.type='ORTHO'; cam.ortho_scale=sh['ortho']
    else: cam.type='PERSP'; cam.lens=sh.get('lens',50)
    sc.render.resolution_x,sc.render.resolution_y=sh.get('res',(1600,1000))
    sc.render.filepath=P(sh['out']); bpy.ops.render.render(write_still=True)
