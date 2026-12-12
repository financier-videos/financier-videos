# EP-02 scene from build_ep02.py re-lit for Cycles (night_order BUYURTMA 16 §2): Principled BSDF from the MAT dict,
# daylight through the north window (sun + window area light), LED strips as emission (they appear at "lights on", f>=631),
# soft shadows. Camera/animation unchanged: build_ep02.bake() keyframes everything.
# Usage (bpy 5.3 module): python cycles_ep02.py test f1,f2,.. outdir [scale%] [samples]
#                         python cycles_ep02.py frames A B outdir [scale%] [samples]   -> outdir/f_0001.png ...
# GPU: env DEVICE=OPTIX|CUDA (default: CPU). The pip bpy wheel fell back to CPU on a 4090 pod; use the blender.org binary:
#   DEVICE=OPTIX blender -b -P cycles_ep02.py -- frames 1 840 out 100 64
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
cli = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]   # works as bpy module or `blender -b -P cycles_ep02.py -- ...`
sys.argv = [sys.argv[0]]                       # build_ep02 with no args = build scene only, no render
G = {'__name__': 'build_ep02'}
exec(compile(open(os.path.join(HERE, 'build_ep02.py')).read(), 'build_ep02.py', 'exec'), G)
import bpy
from mathutils import Vector
sc, MAT, OB, LED, bake, apply = G['sc'], G['MAT'], G['OB'], G['LED'], G['bake'], G['apply']
lin = G['lin']

# ---------- materials ----------
for name, m in MAT.items():
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); bs = nt.nodes.new('ShaderNodeBsdfPrincipled')
    bs.inputs['Base Color'].default_value = m.diffuse_color
    bs.inputs['Roughness'].default_value = m.roughness
    bs.inputs['Metallic'].default_value = m.metallic
    if name == 'led':
        bs.inputs['Emission Color'].default_value = lin('#FFD58A')
        bs.inputs['Emission Strength'].default_value = float(os.environ.get('LEDS', '9'))
    if name == 'glass':
        bs.inputs['Transmission Weight'].default_value = 1.0; bs.inputs['Roughness'].default_value = 0.02; bs.inputs['IOR'].default_value = 1.45
    nt.links.new(bs.outputs['BSDF'], out.inputs['Surface'])
for ob in OB.values():
    me = ob.data
    for ca in list(me.color_attributes): me.color_attributes.remove(ca)
# monitor screen is not a window: dark glossy instead of clear glass
scr = MAT['dark'].copy(); scr.name = 'screen'; scr.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 0.15
if 'mon_scr' in OB: OB['mon_scr'].data.materials[0] = scr
if 'win_glass' in OB: OB['win_glass'].visible_shadow = False

# ---------- lights ----------
W, L = 2.4, 3.3   # room size from build_ep02 (its L is reused later as a loop variable)
def light(name, kind, loc, rot, energy, color, **kw):
    ld = bpy.data.lights.new(name, kind); ld.energy = energy; ld.color = color
    for k, v in kw.items(): setattr(ld, k, v)
    ob = bpy.data.objects.new(name, ld); sc.collection.objects.link(ob); ob.location = loc; ob.rotation_euler = rot; return ob
# sun from the north, low-ish, so the window throws a patch on the floor/desk
light('sun', 'SUN', (1.4, L + 3, 4), (math.radians(-52), 0, math.radians(12)), float(os.environ.get('SUN', '3.2')), (1.0, 0.95, 0.86), angle=math.radians(3))
# sky fill through the window opening
light('win', 'AREA', (1.375, L - 0.05, 1.6), (math.radians(-90), 0, 0), float(os.environ.get('WINL', '90')), (0.86, 0.92, 1.0), shape='RECTANGLE', size=0.65, size_y=1.4)
# soft key from above-front (cutaway room: the "missing" walls would bounce light back)
light('key', 'AREA', (1.2, -1.2, 3.4), (math.radians(40), 0, 0), float(os.environ.get('KEY', '260')), (1.0, 0.97, 0.92), shape='DISK', size=3.0)

# ---------- world: teal backdrop for the camera, neutral warm sky for lighting ----------
w = sc.world; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear()
o = nt.nodes.new('ShaderNodeOutputWorld'); mx = nt.nodes.new('ShaderNodeMixShader'); lp = nt.nodes.new('ShaderNodeLightPath')
bg_cam = nt.nodes.new('ShaderNodeBackground'); bg_cam.inputs['Color'].default_value = lin('#17302F'); bg_cam.inputs['Strength'].default_value = 1.0
bg_sky = nt.nodes.new('ShaderNodeBackground'); bg_sky.inputs['Color'].default_value = lin('#F4EEE2'); bg_sky.inputs['Strength'].default_value = float(os.environ.get('SKY', '0.55'))
nt.links.new(lp.outputs['Is Camera Ray'], mx.inputs['Fac']); nt.links.new(bg_sky.outputs['Background'], mx.inputs[1]); nt.links.new(bg_cam.outputs['Background'], mx.inputs[2])
nt.links.new(mx.outputs['Shader'], o.inputs['Surface'])

# ---------- Cycles ----------
scale = int(cli[-2]) if len(cli) >= 2 and cli[-2].isdigit() and cli[-1].isdigit() else 100
spp = int(cli[-1]) if cli and cli[-1].isdigit() else 96
sc.render.engine = 'CYCLES'; cy = sc.cycles
cy.samples = spp; cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.02
cy.use_denoising = True; cy.max_bounces = 6; cy.diffuse_bounces = 3; cy.glossy_bounces = 3; cy.transmission_bounces = 4
cy.caustics_reflective = False; cy.caustics_refractive = False; cy.sample_clamp_indirect = 8
dev = os.environ.get('DEVICE', 'CPU')
if dev != 'CPU':
    pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = dev; pr.get_devices()
    for d in pr.devices: d.use = (d.type == dev)
    print('GPU devices:', [(d.name, d.type, d.use) for d in pr.devices], flush=True)
    cy.device = 'GPU'; cy.denoiser = 'OPTIX' if dev == 'OPTIX' else 'OPENIMAGEDENOISE'
else:
    cy.denoiser = 'OPENIMAGEDENOISE'
sc.view_settings.view_transform = os.environ.get('VT', 'AgX'); sc.view_settings.look = os.environ.get('LOOK', 'AgX - Medium High Contrast')
sc.view_settings.exposure = float(os.environ.get('EXP', '0.0'))
sc.render.resolution_x = 1080; sc.render.resolution_y = 1920; sc.render.resolution_percentage = scale
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_depth = '8'
sc.render.use_persistent_data = True

if cli and cli[0] == 'test':
    fr = [int(x) for x in cli[1].split(',')]; od = cli[2]; os.makedirs(od, exist_ok=True)
    for f in fr:
        apply(f); sc.frame_set(f); apply(f); sc.render.filepath = f'{od}/t_{f:04d}.png'; bpy.ops.render.render(write_still=True)
elif cli and cli[0] == 'frames':
    a, b, od = int(cli[1]), int(cli[2]), cli[3]; os.makedirs(od, exist_ok=True)
    bake(a, b); sc.frame_start = a; sc.frame_end = b
    sc.render.filepath = f'{od}/f_'; sc.render.use_overwrite = False   # resumable
    bpy.ops.render.render(animation=True)
