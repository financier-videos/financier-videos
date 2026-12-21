# Interiors EP-12 (78 sq ft shared room for two teens: both beds go on one wall as a bunk where each bed is a private pod - own opening,
# curtain, light and shelf; two desks under one window, a closet split in half to the ceiling, two trunks that make one bench).
# NEW OPENING RULE test #2 (srm.md MA'LUMOT 19-dek): frame 0 = messy room (two beds, no floor) + big "78 SQ FT" label, the bunk frame
# drops inside 1 s; the teens appear only after step 5 (DAY / NIGHT beats).
# Blender 5.3 Workbench. Camera: FRONT elevation from outside the south wall (EP-11 outside SE corner, EP-10 inside SW, EP-09 NE, EP-08 NW).
# Opening motion: a pillow flies from one bed to the other, a backpack topples off the bed, a book slides off the little desk.
# Usage: python build_ep12.py [test f1,f2,.. | still F out.jpg | frames A B dir] [scale%]   (work dir: env EP12W)
import bpy, bmesh, sys, math, os
from mathutils import Vector, Matrix
FPS=30; NF=670
args=sys.argv[1:]
WORK=os.environ.get('EP12W','/tmp/ep12')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return [x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in c]+[1]
MAT={}
def mat(name,hexc,rough=0.6,metal=0.0):
    m=bpy.data.materials.new(name); m.diffuse_color=lin(hexc); m.roughness=rough; m.metallic=metal; MAT[name]=m; return m
# EP-12 palette: tomato (teen A) / sky (teen B) / lilac / kiwi, birch, charcoal; background deep petrol
mat('wall','#EFF1EE',0.9); mat('birch','#E6D3B3',0.55); mat('white','#FAFAF7',0.45)
mat('tom','#E2483D',0.8); mat('sky','#6FAEDB',0.8); mat('lilac','#B9A5D6',0.8); mat('kiwi','#A8C256',0.8); mat('char','#2B2B2B',0.4)
mat('linen','#F5F1E8',0.95); mat('glass','#C4E0EA',0.15); mat('metal','#C9CCD1',0.3,0.8); mat('grey','#8C939C',0.7); mat('led','#FFE7B0',1.0)
mat('card','#C49A6C',0.9); mat('oldwood','#8A6E58',0.55); mat('plant','#3F7F4A',0.9); mat('skin','#D2A688',0.8); mat('skin2','#8D5B3E',0.8)
mat('hairb','#3B2A20',0.8); mat('hairk','#1E1A18',0.8); mat('denim','#4F6E92',0.8); mat('sand','#EBDDC3',0.9)
OB={}
def box(name,pos,size,m,parent=None,origin=None):
    """pos = SW-bottom corner (world), size = (x,y,z). origin = world point for object origin (default box centre)."""
    c=Vector((pos[0]+size[0]/2,pos[1]+size[1]/2,pos[2]+size[2]/2)); o=Vector(origin) if origin else c
    me=bpy.data.meshes.new(name); bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=Vector((v.co.x*size[0],v.co.y*size[1],v.co.z*size[2]))+(c-o)
    bm.to_mesh(me); bm.free(); me.materials.append(MAT[m])
    ob=bpy.data.objects.new(name,me); ob.location=o; sc.collection.objects.link(ob); OB[name]=ob
    if parent: par(ob,parent)
    return ob
def cyl(name,center,r,h,m,parent=None,seg=20,r2=None):
    me=bpy.data.meshes.new(name); bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=h); bm.to_mesh(me); bm.free(); me.materials.append(MAT[m])
    ob=bpy.data.objects.new(name,me); ob.location=center; sc.collection.objects.link(ob); OB[name]=ob
    for p in me.polygons: p.use_smooth=len(p.vertices)==4
    if parent: par(ob,parent)
    return ob
def ball(name,center,r,m,parent=None,sub=2):
    me=bpy.data.meshes.new(name); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=r); bm.to_mesh(me); bm.free(); me.materials.append(MAT[m])
    for p in me.polygons: p.use_smooth=True
    ob=bpy.data.objects.new(name,me); ob.location=center; sc.collection.objects.link(ob); OB[name]=ob
    if parent: par(ob,parent)
    return ob
GR={}
def group(name,base):
    e=bpy.data.objects.new('G_'+name,None); e.location=base; sc.collection.objects.link(e); GR[name]=e; return e
def par(ob,g):
    e=GR[g] if isinstance(g,str) else g; ob.parent=e; ob.matrix_parent_inverse=Matrix.Translation(-e.location)
def sitter(g,base,shirt,skin,hair,parent):   # seated teen facing east (toward the desk), z = seat height
    x,y,z=base
    cyl(g+'_t',(x,y,z+0.22),0.11,0.42,shirt,parent); ball(g+'_h',(x,y,z+0.55),0.095,skin,parent); ball(g+'_hr',(x-0.014,y,z+0.585),0.088,hair,parent)
    for k,dy in enumerate((-0.06,0.06)):
        box(f'{g}_th{k}',(x,y+dy-0.04,z-0.02),(0.3,0.08,0.09),'denim',parent); box(f'{g}_sh{k}',(x+0.26,y+dy-0.04,0.0),(0.08,0.08,z+0.02),'denim',parent)
    for k,dy in enumerate((-0.13,0.13)):
        a=cyl(f'{g}_a{k}',(x+0.14,y+dy,z+0.36),0.035,0.32,shirt,parent); a.rotation_euler=(0,math.radians(70),0)
# ---------- shell (EP-12: 2.6 x 2.8 x 2.6 m = 7.28 m2 = 78.4 sq ft) ----------
W,L,H=2.6,2.8,2.6; T=0.1
box('floor',(-T,-T,-0.12),(W+2*T,L+2*T,0.12),'birch')
mat('flA','#E3CFAC',0.5); mat('flB','#D2BB94',0.5); mat('base','#243B42',0.6)
for i in range(13): box(f'plank{i}',(i*W/13+0.002,0,0.0),(W/13-0.004,L,0.003),'flA' if i%2 else 'flB')
box('wallW',(-T,-T,0),(T,L+2*T,H),'wall'); box('wallN',(-T,L,0),(W+2*T,T,H),'wall')
box('wallE_a',(W,-T,0),(T,1.15+T,H),'wall'); box('wallE_b',(W,1.95,0),(T,L-1.95+T,H),'wall'); box('wallE_c',(W,1.13,0),(T,0.84,0.9),'wall'); box('wallE_d',(W,1.13,2.1),(T,0.84,0.5),'wall')
box('win_glass',(W+0.04,1.15,0.9),(0.02,0.8,1.2),'glass')
for n,(p,s) in {'l':((W+0.02,1.15,0.9),(0.06,0.04,1.2)),'r':((W+0.02,1.91,0.9),(0.06,0.04,1.2)),'t':((W+0.02,1.15,2.06),(0.06,0.8,0.04)),'b':((W+0.02,1.15,0.9),(0.06,0.8,0.04))}.items(): box('win_f'+n,p,s,'white')
box('wallS_a',(-T,-T,0),(1.7+T,T,H),'wall'); box('wallS_b',(2.5,-T,0),(W-2.5+T,T,H),'wall'); box('wallS_c',(1.68,-T,2.04),(0.84,T,0.56),'wall')
box('ceil',(-T,-T,H),(W+2*T,L+2*T,0.08),'wall'); OB['ceil'].display.show_shadows=False
group('door',(2.5,0.0,0)); DOOR=box('dr_leaf',(1.7,-0.04,0.0),(0.8,0.04,2.03),'white','door',origin=(2.5,-0.02,0)); box('dr_knob',(1.75,0.0,0.95),(0.05,0.05,0.05),'metal',DOOR)
DOOR.rotation_euler=(0,0,math.radians(-84))
BS={'S':[((0,0,0),(1.7,0.015,0.09))],'N':[((0,L-0.015,0),(W,0.015,0.09))],'W':[((0,0,0),(0.015,L,0.09))],'E':[((W-0.015,0,0),(0.015,L,0.09))]}
BSN={k:[] for k in BS}
for k,lst in BS.items():
    for i,(p0,sz) in enumerate(lst): box(f'bs_{k}{i}',p0,sz,'base'); BSN[k].append(f'bs_{k}{i}')
# wall dressing
box('sw',(W-0.012,0.9,1.05),(0.012,0.08,0.12),'white'); box('sock',(0.6,L-0.012,0.3),(0.08,0.012,0.08),'white')
box('pn1',(0.15,L-0.02,1.2),(0.02,0.02,0.02),'white')
for k,(x,z,m) in enumerate(((1.45,2.32,'sky'),(1.75,2.36,'tom'),(2.05,2.3,'kiwi'))): pass
box('pst1',(0.05,0.2,1.3),(0.02,0.4,0.55),'kiwi'); box('pst1i',(0.07,0.24,1.34),(0.004,0.32,0.47),'white')
SOUTH=['wallS_a','wallS_b','wallS_c']+BSN['S']; EAST=['wallE_a','wallE_b','wallE_c','wallE_d','win_glass','win_fl','win_fr','win_ft','win_fb','sw']+BSN['E']
NORTH=['wallN','sock','pn1']+BSN['N']; WEST=['wallW','pst1','pst1i']+BSN['W']

# ---------- AFTER ----------
# 1 bunk on the west wall: x 0-1.03, y 0.85-2.8. Lower bed base z 0-0.25, mattress 0.25-0.43; upper deck 1.35-1.47, mattress 1.47-1.65
group('bunk',(0.5,1.82,0.9))
box('bk_base',(0.0,0.85,0.0),(1.0,1.95,0.25),'lilac','bunk'); box('bk_deck',(0.0,0.85,1.35),(1.03,1.95,0.12),'birch','bunk')
box('bk_ps',(0.0,0.85,0.0),(1.03,0.04,0.25),'lilac','bunk')   # open south end: low kick panel + corner posts
for k,(x,y) in enumerate(((0.0,0.85),(0.98,0.85),(0.98,2.75))): box(f'bk_po{k}',(x,y,0.0),(0.05,0.05,2.45),'birch','bunk')
box('bk_gl',(0.0,0.85,0.62),(0.05,0.04,0.06),'birch','bunk')
box('bk_gs1',(0.0,0.85,1.47),(0.3,0.04,0.48),'birch','bunk'); box('bk_gs2',(0.7,0.85,1.47),(0.33,0.04,0.48),'birch','bunk')
box('bk_led',(0.02,2.74,1.33),(0.96,0.03,0.015),'led','bunk')
group('lad',(0.5,0.8,1.0))
for k,x in enumerate((0.3,0.66)): box(f'ld_r{k}',(x,0.79,0.0),(0.04,0.05,1.98),'birch','lad')
for k in range(6): box(f'ld_s{k}',(0.32,0.785,0.3+0.3*k),(0.36,0.055,0.035),'tom' if k%2 else 'sky','lad')
group('mlo',(0.5,1.82,0.34)); box('ml_m',(0.02,0.89,0.25),(0.96,1.89,0.18),'linen','mlo'); box('ml_d',(0.03,0.9,0.43),(0.94,1.25,0.05),'tom','mlo'); box('ml_p',(0.12,2.35,0.43),(0.6,0.36,0.1),'white','mlo')
group('mup',(0.5,1.82,1.56)); box('mu_m',(0.03,0.89,1.47),(0.96,1.89,0.18),'linen','mup'); box('mu_d',(0.04,0.9,1.65),(0.94,1.25,0.05),'sky','mup'); box('mu_p',(0.12,2.35,1.65),(0.6,0.36,0.1),'white','mup')
# 2 pod front: east panel x 1.0-1.03 with two openings (lower y 1.15-2.55 z 0.5-1.2, upper y 1.15-2.55 z 1.95-2.35); curtains, lights, shelves
group('front',(1.015,1.82,1.2))
box('fr_s',(1.0,0.85,0.0),(0.03,0.3,2.45),'birch','front'); box('fr_n',(1.0,2.55,0.0),(0.03,0.25,2.45),'birch','front')
box('fr_b',(1.0,1.15,0.0),(0.03,1.4,0.5),'lilac','front'); box('fr_m',(1.0,1.15,1.2),(0.03,1.4,0.75),'birch','front'); box('fr_t',(1.0,1.15,2.35),(0.03,1.4,0.1),'birch','front')
box('fr_tr1',(1.03,1.15,0.47),(0.012,1.4,0.03),'tom','front'); box('fr_tr2',(1.03,1.15,1.92),(0.012,1.4,0.03),'sky','front')   # colour trim: whose pod is whose
box('fr_top',(0.0,0.85,2.42),(1.03,1.95,0.03),'birch','front')
def curtain(g,z0,z1,m):
    e=group(g,(1.05,2.55,(z0+z1)/2)); box(g+'_c',(1.04,1.15,z0),(0.02,1.4,z1-z0),m,g,origin=(1.05,2.55,(z0+z1)/2)); return e
CL=curtain('cl',0.5,1.2,'tom'); CU=curtain('cu',1.95,2.35,'sky')
group('lights',(0.06,2.6,1.6))
for k,z in enumerate((1.0,2.15)):
    box(f'lt_b{k}',(0.0,2.5,z),(0.06,0.14,0.1),'char','lights'); box(f'lt_l{k}',(0.06,2.52,z+0.02),(0.01,0.1,0.06),'led','lights')
group('shelves',(0.08,1.4,1.4))
for k,(z,m1,m2) in enumerate(((0.82,'tom','kiwi'),(1.98,'sky','lilac'))):
    box(f'sh_b{k}',(0.0,1.25,z),(0.16,0.5,0.02),'birch','shelves')
    for j,(dy,m,hh) in enumerate(((0.0,m1,0.2),(0.05,m2,0.18),(0.1,'sand',0.22))): box(f'sh_k{k}{j}',(0.02,1.3+dy,z+0.02),(0.12,0.04,hh),m,'shelves')
# 3 two desks under one window: east wall x 2.1-2.6, y 0.9-2.15, top z 0.74; divider at y 1.52; 2 chairs
group('desk',(2.35,1.52,0.75))
box('dk_t',(2.1,0.9,0.72),(0.5,1.25,0.03),'birch','desk'); box('dk_dv',(2.3,1.51,0.75),(0.3,0.02,0.35),'kiwi','desk')
for k,y in enumerate((0.92,1.5,2.11)): box(f'dk_l{k}',(2.12,y,0.0),(0.46,0.03,0.72),'birch','desk')
group('dkit',(2.35,1.52,0.85))
for k,(y,m) in enumerate(((1.21,'tom'),(1.83,'sky'))):
    box(f'lp_b{k}',(2.15,y-0.16,0.75),(0.24,0.32,0.018),'grey','dkit'); box(f'lp_s{k}',(2.38,y-0.16,0.768),(0.015,0.32,0.22),'char','dkit')
    cyl(f'dk_lamp{k}',(2.5,y+0.2*(1 if k==0 else -1),0.9),0.05,0.28,m,'dkit',r2=0.025)
group('ch1',(1.86,1.21,0)); group('ch2',(1.86,1.83,0))
for g,m in (('ch1','tom'),('ch2','sky')):
    y=GR[g].location.y; box(g+'_s',(1.7,y-0.2,0.42),(0.4,0.4,0.05),m,g); box(g+'_bk',(1.66,y-0.18,0.47),(0.04,0.36,0.36),m,g)
    cyl(g+'_p',(1.9,y,0.21),0.025,0.42,'metal',g); cyl(g+'_f',(1.9,y,0.02),0.18,0.03,'char',g,seg=5)
group('rug',(1.55,1.5,0.006)); box('rug_b',(1.1,0.9,0.003),(0.9,1.25,0.008),'kiwi','rug'); box('rug_s',(1.15,0.95,0.011),(0.8,0.06,0.004),'white','rug'); box('rug_s2',(1.15,2.04,0.011),(0.8,0.06,0.004),'white','rug')
# 4 closet split in half, to the ceiling: north wall x 1.4-2.6, y 2.2-2.8, h 2.6; 2 sliding doors (tomato / sky), double hanging inside
group('ward',(2.0,2.5,1.3))
box('wd_l',(1.4,2.2,0.0),(0.03,0.6,2.6),'white','ward'); box('wd_r',(2.57,2.2,0.0),(0.03,0.6,2.6),'white','ward'); box('wd_m',(1.985,2.2,0.0),(0.03,0.6,2.6),'white','ward')
box('wd_f',(1.4,2.2,0.0),(1.2,0.6,0.06),'white','ward'); box('wd_sh',(1.43,2.22,2.15),(1.14,0.56,0.025),'white','ward'); box('wd_back',(1.43,2.77,0.06),(1.14,0.02,2.5),'sand','ward')
for k,(x0,cols) in enumerate(((1.43,['tom','lilac','denim']),(2.015,['sky','kiwi','char']))):
    for z in (1.0,2.0):
        r=cyl(f'wd_rod{k}{int(z)}',(x0+0.28,2.5,z),0.012,0.55,'metal','ward'); r.rotation_euler=(0,math.radians(90),0)
        for j in range(4): box(f'wd_g{k}{int(z)}{j}',(x0+0.06+0.12*j,2.3,z-0.8),(0.03,0.4,0.78),cols[(j+int(z))%3],'ward')
    for j in range(2): box(f'wd_bx{k}{j}',(x0+0.04+0.27*j,2.3,2.18),(0.24,0.4,0.3),'card','ward')
SL=group('wdoor',(1.7,2.19,1.08)); par(SL,'ward')
box('wd_d1',(1.4,2.15,0.06),(0.6,0.025,2.08),'tom','wdoor'); box('wd_h1',(1.93,2.13,0.9),(0.03,0.02,0.3),'metal','wdoor')
box('wd_d2',(2.0,2.18,0.06),(0.6,0.02,2.08),'sky','ward'); box('wd_h2',(2.04,2.16,0.9),(0.03,0.02,0.3),'metal','ward')
box('wd_top',(1.4,2.13,2.14),(1.2,0.07,0.06),'char','ward')
# 5 two trunks = one bench on the south wall: x 0.05-0.65 / 0.65-1.25, y 0.02-0.42, h 0.45; lid of trunk A opens
group('tr1',(0.35,0.22,0.2)); box('t1_b',(0.06,0.02,0.0),(0.58,0.4,0.38),'tom','tr1'); box('t1_in',(0.09,0.05,0.3),(0.52,0.34,0.08),'sand','tr1')
LIDT=group('t1lid',(0.35,0.02,0.42)); par(LIDT,'tr1'); box('t1_l',(0.05,0.01,0.38),(0.6,0.42,0.07),'kiwi','t1lid',origin=(0.35,0.02,0.42))
group('tr2',(0.95,0.22,0.2)); box('t2_b',(0.66,0.02,0.0),(0.58,0.4,0.38),'sky','tr2'); box('t2_l',(0.65,0.01,0.38),(0.6,0.42,0.07),'lilac','tr2')
group('cush',(0.65,0.22,0.48)); box('cu_1',(0.12,0.06,0.45),(1.06,0.32,0.06),'sand','cush')
# people (only after step 5): DAY both at their desks
group('teens',(1.75,1.5,0.0)); sitter('ta',(1.75,1.21,0.47),'tom','skin','hairb','teens'); sitter('tb',(1.75,1.83,0.47),'sky','skin2','hairk','teens')
# ---------- BEFORE: two twin beds on opposite walls, no floor between; little desk, dresser, backpacks, laundry, sneakers ----------
group('m_bedA',(0.49,1.85,0.2)); box('mA_f',(0.0,0.89,0.0),(0.97,1.91,0.3),'oldwood','m_bedA'); box('mA_m',(0.02,0.91,0.3),(0.93,1.87,0.16),'linen','m_bedA'); box('mA_d',(0.03,0.95,0.46),(0.91,1.2,0.06),'tom','m_bedA')
box('mA_p',(0.15,2.3,0.46),(0.55,0.35,0.1),'white','m_bedA')
MPIL=group('mpil',(0.45,2.35,0.6)); par(MPIL,'m_bedA'); box('mA_p2',(0.2,2.2,0.52),(0.5,0.3,0.12),'kiwi','mpil')
group('m_bedB',(2.11,1.85,0.2)); box('mB_f',(1.63,0.89,0.0),(0.97,1.91,0.3),'oldwood','m_bedB'); box('mB_m',(1.65,0.91,0.3),(0.93,1.87,0.16),'linen','m_bedB'); box('mB_d',(1.66,0.95,0.46),(0.91,1.2,0.06),'sky','m_bedB')
box('mB_p',(1.85,2.3,0.46),(0.55,0.35,0.1),'white','m_bedB')
MBAG=group('mbag',(2.0,1.2,0.62)); par(MBAG,'m_bedB'); box('mB_bag',(1.75,1.08,0.46),(0.3,0.22,0.38),'lilac','mbag'); box('mB_bg2',(1.79,1.06,0.52),(0.22,0.03,0.16),'kiwi','mbag')
group('m_dres',(1.3,2.58,0.45)); box('mD_b',(0.99,2.36,0.0),(0.62,0.44,0.9),'oldwood','m_dres')   # dresser squeezed between the beds
for k in range(3): box(f'mD_d{k}',(1.03,2.34,0.06+0.28*k),(0.54,0.02,0.24),'card','m_dres')
box('mK_lp',(1.05,2.45,0.9),(0.3,0.24,0.02),'grey','m_dres'); box('mK_bk',(1.4,2.5,0.9),(0.14,0.2,0.25),'tom','m_dres')
MBK=group('mbook',(1.2,2.43,0.93)); par(MBK,'m_dres'); box('mK_b2',(1.1,2.36,0.9),(0.22,0.16,0.05),'sky','mbook')
group('m_floor',(1.3,1.4,0)); ball('mF_1',(1.2,1.1,0.07),0.12,'denim','m_floor'); ball('mF_2',(1.45,1.95,0.06),0.1,'tom','m_floor'); box('mF_bp',(1.1,1.85,0.0),(0.3,0.2,0.4),'sky','m_floor')
ball('mF_bb',(1.32,1.55,0.22),0.24,'kiwi','m_floor')   # beanbag
group('m_chest',(0.5,0.25,0.25)); box('mC_b',(0.05,0.0,0.0),(0.9,0.5,0.46),'oldwood','m_chest'); box('mC_l',(0.04,0.0,0.46),(0.92,0.52,0.05),'card','m_chest'); box('mC_x',(0.2,0.1,0.51),(0.3,0.25,0.12),'sky','m_chest')
box('mF_s1',(1.3,0.95,0.0),(0.12,0.28,0.1),'white','m_floor'); box('mF_s2',(1.45,1.0,0.0),(0.12,0.28,0.1),'kiwi','m_floor'); ball('mF_3',(1.4,2.1,0.05),0.09,'lilac','m_floor')
# ---------- baked shading (Workbench FLAT + vertex colours) ----------
LIGHTS=[((-0.3,-0.6,0.75),0.50),((0.5,-0.7,0.5),0.28),((-0.9,0.1,0.3),0.32),((0.1,0.9,0.3),0.22),((0.9,0.0,0.3),0.30)]
LIGHTS=[(Vector(d).normalized(),k) for d,k in LIGHTS]
def shade(n):
    k=0.40+sum(max(0.0,n.dot(d))*kk for d,kk in LIGHTS)
    if n.z<-0.5: k+=0.38
    return min(k,1.12)
for ob in list(OB.values()):
    me=ob.data; col=me.materials[0].diffuse_color; led=me.materials[0].name=='led'
    ca=me.color_attributes.new('Col','FLOAT_COLOR','CORNER')
    for p in me.polygons:
        k=1.25 if led else shade(p.normal)
        for li in p.loop_indices: ca.data[li].color=(col[0]*k,col[1]*k,col[2]*k,1)
    me.color_attributes.active_color=ca; me.color_attributes.render_color_index=0
# ---------- timeline (22.3 s build + 3 s ending in post; motion from frame 1) ----------
def clamp(x): return max(0.0,min(1.0,x))
def sm(x): x=clamp(x); return x*x*(3-2*x)
def back(x,s=1.9):
    x=clamp(x)-1; return 1+(s+1)*x**3+s*x*x
def u(f,a,b): return clamp((f-a)/float(b-a))
def pulse(f,a,b,c,d): return sm(u(f,a,b))*(1-sm(u(f,c,d)))
ST={'m_bedA':(4,None,'x'),'m_floor':(308,None,'x'),'m_chest':(306,None,'x'),'m_bedB':(156,None,'x'),'m_dres':(232,None,'x'),
 'bunk':(None,9,'drop'),'mlo':(None,38,'drop'),'mup':(None,50,'drop'),'lad':(None,62,'pop'),
 'front':(None,92,'slide'),'cl':(None,106,'pop'),'cu':(None,112,'pop'),'lights':(None,122,'pop'),'shelves':(None,132,'pop'),
 'desk':(None,162,'drop'),'dkit':(None,180,'pop'),'ch1':(None,192,'pop'),'ch2':(None,198,'pop'),'rug':(None,208,'pop'),
 'ward':(None,238,'drop'),
 'tr1':(None,314,'pop'),'tr2':(None,322,'pop'),'cush':(None,346,'pop'),
 'teens':(None,432,'win',506)}
ENT=17
def gstate(name,f):
    ex,en,kind=ST[name][:3]; Z=Vector((0,0,0)); O=Vector((1,1,1))
    if en is None:
        if f<ex: return Z,O
        t=u(f,ex,ex+12); e=t*t
        if t>=1: return Z,Vector((0,0,0))
        return Vector((0,0,3.0*e)),O*(1-0.85*e)
    if f<en: return Z,Vector((0,0,0))
    t=u(f,en,en+ENT)
    if kind=='win':
        end=ST[name][3]; s=max(0.001,back(u(f,en,en+12),2.4))*(1-sm(u(f,end,end+8)))
        return Z,(Vector((s,s,s)) if s>0.002 else Vector((0,0,0)))
    if kind=='drop':
        e=1-back(t,1.4); sq=1+0.10*math.sin(clamp((t-0.72)/0.28)*math.pi) if t>0.72 else 1
        return Vector((0,0,2.8*max(e,0))),Vector((sq,sq,(1/sq)**2 if sq!=1 else 1))*min(1,t*6)
    if kind=='slide':   # pod front slides in from the east with a small overshoot
        e=1-back(u(f,en,en+16),1.2); return Vector((1.6*e,0,0)),O
    if kind=='pop':
        s=max(0.001,back(u(f,en,en+12),2.4)); return Z,Vector((s,s,s))
def mpil(f):   # pillow thrown from bed A across to bed B (frames 1-18)
    q=u(f,1,18); return Vector((1.62*q,-0.6*q,0.7*4*q*(1-q)-0.06*q)), math.radians(300)*q
def mbag(f):   # backpack topples off bed B onto the floor (frames 1-14)
    q=u(f,1,14); return Vector((-0.42*q,0.0,-0.5*q*q)), math.radians(80)*sm(q)
def mbook(f):  # book slides off the little desk and drops (frames 3-16)
    q=u(f,3,16); return Vector((0.0,-0.3*q,-0.72*q*q)), math.radians(-60)*q
def curt(f): return 0.12+0.88*sm(u(f,520,534))   # bunched at the north end by day; NIGHT: both curtains slide shut
def wdoor(f): return 0.56*pulse(f,262,274,288,300)   # tomato door slides right over the sky door: shows her half
def t1lid(f): return math.radians(-80)*pulse(f,336,346,358,368)
def camA(az,el,dist,tgt,lens):
    a,e=math.radians(az),math.radians(el); t=Vector(tgt); return (tuple(t+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*dist),tgt,lens)
def mix(p,q,t): return (tuple(Vector(p[0]).lerp(Vector(q[0]),t)),tuple(Vector(p[1]).lerp(Vector(q[1]),t)),p[2]+(q[2]-p[2])*t)
# az 0 = south, 90 = east. Hook: front elevation from outside the south wall, slight high angle, slow push-in + drift
HK0=camA(4,32,5.7,(1.3,1.4,0.55),28); HKa=camA(17,25,4.6,(1.3,1.4,0.55),28); HKb=camA(22,23,4.3,(1.25,1.45,0.6),28)
S2a=camA(52,16,4.0,(0.6,1.8,1.25),26); S2b=camA(44,18,3.7,(0.6,1.8,1.25),26)
S3a=((1.15,0.3,2.0),(2.35,1.55,0.8),19); S3b=((1.2,0.42,1.9),(2.35,1.55,0.8),20)
S4a=camA(-8,14,4.0,(2.0,2.4,1.25),26); S4b=camA(2,16,3.7,(2.0,2.4,1.25),26)
S5a=camA(28,36,3.3,(0.65,0.35,0.35),24); S5b=camA(38,40,3.1,(0.65,0.35,0.35),24)
S6a=camA(-30,55,6.6,(1.3,1.4,0.6),28); S6b=camA(-40,60,6.4,(1.3,1.4,0.6),28)
D1=camA(10,10,4.2,(2.0,1.5,0.85),26); D2=camA(16,13,3.9,(2.0,1.5,0.85),26)
N1=camA(36,14,4.2,(0.55,1.85,1.25),26); N2=camA(42,16,3.9,(0.55,1.85,1.25),26)
TOP=camA(-25,80,7.4,(1.3,1.4,0.3),32); TOPb=camA(-12,84,7.6,(1.3,1.4,0.3),32)
def cam_at(f):
    if os.environ.get('CAMT'): return eval(os.environ['CAMT'])
    if f<=30: return mix(HK0,HKa,u(f,1,30)*0.85+0.15*sm(u(f,1,30)))
    if f<=87: return mix(HKa,HKb,sm(u(f,31,87)))
    if f<=155: return mix(S2a,S2b,sm(u(f,88,155)))
    if f<=231: return mix(S3a,S3b,sm(u(f,156,231)))
    if f<=305: return mix(S4a,S4b,sm(u(f,232,305)))
    if f<=375: return mix(S5a,S5b,sm(u(f,306,375)))
    if f<=427: return mix(S6a,S6b,sm(u(f,376,427)))
    if f<=513: return mix(D1,D2,sm(u(f,428,513)))
    if f<=593: return mix(N1,N2,sm(u(f,514,593)))
    return mix(TOP,TOPb,sm(u(f,594,NF)))
def hidden(f):
    h={'ceil'}; p=cam_at(f)[0]
    if p[1]<0: h|=set(SOUTH)
    if p[0]>W-0.05: h|=set(EAST)
    if p[0]<0.05: h|=set(WEST)
    if p[1]>L-0.05: h|=set(NORTH)
    return h
cd=bpy.data.cameras.new('cam'); cam=bpy.data.objects.new('cam',cd); sc.collection.objects.link(cam); sc.camera=cam; cd.sensor_fit='VERTICAL'; cd.sensor_height=36; cd.clip_start=0.05; cd.clip_end=100
HN=set(SOUTH)|set(EAST)|set(WEST)|set(NORTH)|{'ceil'}
GB={n:e.location.copy() for n,e in GR.items()}
SKIP=('mpil','mbag','mbook','t1lid','wdoor','door')
KIDS={}
for ob in OB.values():
    q=ob.parent
    while q is not None and q.name[2:] in SKIP: q=q.parent
    if q is not None: KIDS.setdefault(q.name[2:],[]).append(ob)
def apply(f):
    for n,e in GR.items():
        if n in SKIP or n not in ST: continue
        off,s=gstate(n,f); e.location=GB[n]+off; e.scale=s
    for e in (CL,CU): e.scale=Vector((e.scale.x,e.scale.y*curt(f),e.scale.z))
    so,sr=mpil(f); MPIL.location=GB['mpil']+so; MPIL.rotation_euler=(sr*0.3,sr,0)
    so,sr=mbag(f); MBAG.location=GB['mbag']+so; MBAG.rotation_euler=(0,-sr,0)
    so,sr=mbook(f); MBK.location=GB['mbook']+so; MBK.rotation_euler=(sr,0,0)
    SL.location=GB['wdoor']+Vector((wdoor(f),0,0)); LIDT.rotation_euler=(t1lid(f),0,0)
    for n,e in GR.items():
        z=e.scale.length<1e-4 or (e.parent is not None and e.parent.scale.length<1e-4)
        if n in SKIP: continue
        for ob in KIDS.get(n,()): ob.hide_render=z
    p,t,l=cam_at(f); cam.location=p; cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cd.lens=l
    h=hidden(f)
    for n in HN: OB[n].hide_render=(n in h)
    dh=p[0]>W-0.05 or p[1]<0   # open leaf lies along the east wall: hide it whenever the east or south wall is cut away
    for n in ('dr_leaf','dr_knob'): OB[n].hide_render=dh
# ---------- render settings ----------
sc.render.engine='BLENDER_WORKBENCH'; sc.render.fps=FPS; sc.frame_start=1; sc.frame_end=NF
sh=sc.display.shading; sh.light='FLAT'; sh.color_type='VERTEX'; sh.show_shadows=bool(os.environ.get('SHADOWS'))
sh.shadow_intensity=0.33; sh.show_cavity=True; sh.cavity_type='BOTH'; sh.cavity_ridge_factor=0.6; sh.cavity_valley_factor=1.0; sh.curvature_ridge_factor=0.8; sh.curvature_valley_factor=1.0
sh.show_object_outline=False; sh.show_specular_highlight=True
sc.display.light_direction=(-0.35,0.45,0.82); sc.display.shadow_focus=0.25; sc.display.render_aa='8'
w=bpy.data.worlds.new('w'); w.color=lin('#12323A')[:3]; sc.world=w
sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'
scale=int(args[-1]) if args and args[-1].isdigit() and args[0]!='frames' else 100
sc.render.resolution_x=1080; sc.render.resolution_y=1920; sc.render.resolution_percentage=scale
if args and args[0]=='test':
    os.makedirs(WORK,exist_ok=True)
    sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=90
    for f in [int(x) for x in args[1].split(',')]:
        apply(f); sc.frame_set(f); apply(f); sc.render.filepath=f'{WORK}/t_{f:04d}.jpg'; bpy.ops.render.render(write_still=True)
elif args and args[0]=='still':
    sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=95; f=int(args[1])
    apply(f); sc.frame_set(f); apply(f); sc.render.filepath=args[2]; bpy.ops.render.render(write_still=True)
elif args and args[0]=='frames':   # Blender's FFMPEG writer segfaults on lavapipe -> PNG per frame (<=10 per process), encode with ffmpeg
    a,b,d=int(args[1]),int(args[2]),args[3]; os.makedirs(d,exist_ok=True)
    sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGB'
    for f in range(a,b+1):
        out=f'{d}/f_{f:04d}.png'
        if os.path.exists(out): continue
        apply(f); sc.frame_set(f); apply(f); sc.render.filepath=out; bpy.ops.render.render(write_still=True)
