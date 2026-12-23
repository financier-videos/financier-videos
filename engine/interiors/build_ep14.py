# Interiors EP-14 (90 sq ft bedroom: raised floor 16.5 in, bed rolls out from under it, half-way = sofa, desk + closet on the platform, floor hatch).
# NEW OPENING RULE test #4 (srm.md MA'LUMOT 19-dek): frame 0 = messy room + big "90 SQ FT" label, the platform lands inside 1 s; people only after step 5.
# Blender 5.3 Workbench. Hook camera: NORTH-EAST corner from outside (EP-13 east, EP-12 south, EP-11 SE).
# Usage: python build_ep14.py [test f1,f2,.. | still F out.jpg | frames A B dir] [scale%]   (work dir: env EP14W)
import bpy, bmesh, sys, math, os
from mathutils import Vector, Matrix
FPS=30; NF=690
args=sys.argv[1:]
WORK=os.environ.get('EP14W','/tmp/ep14')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return [x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in c]+[1]
MAT={}
def mat(name,hexc,rough=0.6,metal=0.0):
    m=bpy.data.materials.new(name); m.diffuse_color=lin(hexc); m.roughness=rough; m.metallic=metal; MAT[name]=m; return m
# palette: ultramarine / marigold / blush / mint-white, pale ash wood; background aubergine
for n,h in dict(wall='#F2F0EA',ash='#D9BE94',ash2='#C7A877',white='#FBF9F4',ultra='#3A4FB5',mari='#F0A72E',blush='#F1B9B4',ice='#CFE6DF',char='#2F2F36',
  linen='#F6F1E6',glass='#C4DFEC',metal='#C3C7CC',grey='#8F9096',led='#FFE2A6',card='#C49A6C',oldw='#9B8468',plant='#4F8A4B',s1='#D2A688',s2='#8D5B3E',s3='#EBC4A4',
  h1='#3B2A20',h2='#1E1A18',h3='#A8703A',denim='#4F6480',flA='#B99873',flB='#AA8A66',base='#E6E2D8',edge='#8A6B48',screen='#20242E',pic='#7FB6E8').items(): mat(n,h)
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

def sitter(g,base,shirt,skin,hair,parent,d=1):   # seated person facing east (d=1) or west (d=-1), z = seat height
    x,y,z=base
    cyl(g+'_t',(x,y,z+0.24),0.12,0.46,shirt,parent); ball(g+'_h',(x,y,z+0.6),0.1,skin,parent); ball(g+'_hr',(x-0.016*d,y,z+0.638),0.093,hair,parent)
    for k,dy in enumerate((-0.065,0.065)):
        x0=x if d>0 else x-0.34; xs=x+0.28 if d>0 else x-0.36
        box(f'{g}_th{k}',(x0,y+dy-0.045,z-0.01),(0.34,0.09,0.1),'denim',parent); box(f'{g}_sh{k}',(xs,y+dy-0.045,0.0),(0.08,0.09,z+0.02),'denim',parent)
    for k,dy in enumerate((-0.14,0.14)):
        a=cyl(f'{g}_a{k}',(x+0.16*d,y+dy,z+0.36),0.036,0.34,shirt,parent); a.rotation_euler=(0,math.radians(72*d),0)
# ---------- shell: 3.1 x 2.7 x 2.6 m = 8.37 m2 = 90.1 sq ft ----------
W,L,H=3.1,2.7,2.6; T=0.1; PZ=0.42
box('floor',(-T,-T,-0.12),(W+2*T,L+2*T,0.12),'edge')
for i in range(12): box(f'plank{i}',(i*W/12+0.002,0,0),(W/12-0.004,L,0.003),'flA' if i%2 else 'flB')
box('wallW',(-T,-T,0),(T,L+2*T,H),'wall')
# door: east wall, opening y 0.05-0.80, hinge at the south end, swings in and rests along the south wall
box('wallE_a',(W,-T,0),(T,0.15,H),'wall'); box('wallE_b',(W,0.80,0),(T,L-0.80+T,H),'wall'); box('wallE_c',(W,0.05,2.04),(T,0.75,H-2.04),'wall')
box('wallN_a',(-T,L,0),(1.85+T,T,H),'wall'); box('wallN_b',(2.75,L,0),(W-2.75+T,T,H),'wall'); box('wallN_c',(1.83,L,0),(0.94,T,0.95),'wall'); box('wallN_d',(1.83,L,2.1),(0.94,T,0.5),'wall')
box('win_glass',(1.85,L+0.04,0.95),(0.9,0.02,1.15),'glass')
for n,(p,q) in {'l':((1.85,L-0.02,0.95),(0.04,0.08,1.15)),'r':((2.71,L-0.02,0.95),(0.04,0.08,1.15)),'t':((1.85,L-0.02,2.06),(0.9,0.08,0.04)),'b':((1.85,L-0.02,0.95),(0.9,0.08,0.04)),'m':((2.28,L-0.01,0.95),(0.03,0.05,1.15))}.items(): box('win_f'+n,p,q,'white')
box('wallS',(-T,-T,0),(W+2*T,T,H),'wall')
box('ceil',(-T,-T,H),(W+2*T,L+2*T,0.08),'wall')
group('door',(W-0.02,0.05,0)); DOOR=box('dr_leaf',(W-0.04,0.05,0),(0.04,0.75,2.03),'ice','door',origin=(W-0.02,0.05,0)); DOOR.rotation_euler=(0,0,math.radians(86))
for n,p,q in (('bsS',(0,0,0),(W,0.015,0.09)),('bsN',(0,L-0.015,0),(W,0.015,0.09)),('bsW',(0,0,0),(0.015,L,0.09)),('bsE',(W-0.015,0.8,0),(0.015,L-0.8,0.09))): box(n,p,q,'base')
SOUTH=['wallS','bsS']; NORTH=['wallN_a','wallN_b','wallN_c','wallN_d','win_glass','win_fl','win_fr','win_ft','win_fb','win_fm','bsN']
EAST=['wallE_a','wallE_b','wallE_c','bsE']; WEST=['wallW','bsW']
# ---------- AFTER ----------
# 1 raised floor: x 0-1.5, full width, top z 0.42; bed bay open to the east y 0.70-2.67; hatch cut-out x 0.72-1.40, y 0.08-0.60
group('plat',(0.75,1.35,0.2))
box('pf_t1',(0,0.64,0.38),(1.5,2.06,0.04),'ash','plat'); box('pf_t2',(0,0,0.38),(0.70,0.64,0.04),'ash','plat'); box('pf_t3',(1.42,0,0.38),(0.08,0.64,0.04),'ash','plat'); box('pf_t4',(0.70,0,0.38),(0.72,0.06,0.04),'ash','plat'); box('pf_t5',(0.70,0.62,0.38),(0.72,0.02,0.04),'ash','plat')
for k in range(7): box(f'pf_g{k}',(0,0.72+0.29*k,0.4195),(1.5,0.008,0.002),'ash2','plat')
box('pf_f1',(1.47,0,0),(0.03,0.69,0.38),'ultra','plat'); box('pf_m',(0.0,0.66,0),(1.5,0.03,0.38),'ash2','plat'); box('pf_w',(0,0.69,0),(0.03,2.0,0.38),'ash2','plat'); box('pf_n',(0,2.67,0),(1.5,0.03,0.38),'ash2','plat')
box('pf_s',(0,0.0,0),(1.5,0.02,0.38),'ash2','plat'); box('pf_led',(1.49,0.70,0.372),(0.012,1.96,0.008),'led','plat')
box('pf_st',(1.50,0.12,0),(0.30,0.50,0.21),'ash','plat'); box('pf_sr',(1.795,0.16,0.03),(0.008,0.42,0.15),'mari','plat')
# 2 bed on casters: 1.22 x 1.93, hidden x 0.24-1.46; out x 1.52-2.74
BED=group('bed',(0.85,1.69,0.1))
box('bd_b',(0.24,0.72,0.05),(1.22,1.93,0.11),'ash2','bed'); box('bd_f',(1.455,0.72,0.045),(0.02,1.93,0.325),'ultra','bed'); box('bd_h',(1.472,1.45,0.26),(0.012,0.5,0.03),'mari','bed')
box('bd_m',(0.26,0.74,0.16),(1.19,1.89,0.17),'linen','bed'); box('bd_d',(0.25,0.73,0.33),(1.20,1.36,0.035),'ultra','bed'); box('bd_e',(0.25,1.95,0.332),(1.20,0.16,0.037),'blush','bed')
for k,(x,y) in enumerate(((0.34,0.82),(1.36,0.82),(0.34,2.55),(1.36,2.55))): ball(f'bd_w{k}',(x,y,0.03),0.03,'char','bed')
group('bpil',(2.1,2.4,0.4))
for k,x in enumerate((1.60,2.18)): box(f'bp_{k}',(x,2.20,0.335),(0.5,0.38,0.12),'white','bpil')
# 3 half-way: back cushions stand on the platform edge
group('cush',(1.4,1.7,0.5))
for k,(y,m) in enumerate(((0.80,'mari'),(1.40,'blush'),(2.0,'mari'))): box(f'cu_{k}',(1.34,y,0.425),(0.14,0.57,0.36),m,'cush')
# 4 on the platform: desk under the west/north corner, chair, shelf, closet to the ceiling
group('desk',(0.28,1.95,0.8)); box('dk_t',(0,1.30,1.12),(0.56,1.38,0.04),'white','desk'); box('dk_l',(0.05,1.31,0.42),(0.46,0.03,0.70),'ash','desk'); box('dk_r',(0.05,2.63,0.42),(0.46,0.03,0.70),'ash','desk'); box('dk_d',(0.08,2.18,0.94),(0.44,0.44,0.16),'mari','desk')
box('dk_s',(0.09,1.78,1.20),(0.02,0.56,0.34),'screen','desk'); box('dk_s2',(0.112,1.80,1.22),(0.004,0.52,0.30),'pic','desk'); box('dk_sf',(0.07,2.0,1.16),(0.14,0.14,0.05),'char','desk'); box('dk_k',(0.32,1.86,1.16),(0.13,0.4,0.015),'grey','desk')
cyl('dk_c',(0.42,1.50,1.20),0.036,0.09,'blush','desk'); cyl('dk_p',(0.2,2.50,1.21),0.06,0.1,'ultra','desk'); ball('dk_pl',(0.2,2.50,1.34),0.11,'plant','desk')
group('shelf',(0.12,1.95,1.95)); box('sh_1',(0,1.30,1.78),(0.24,1.38,0.03),'ash','shelf'); box('sh_2',(0,1.30,2.14),(0.24,1.38,0.03),'ash','shelf')
for k in range(11): box(f'sh_b{k}',(0.04,1.35+0.062*k,1.81),(0.16,0.05,0.2+0.025*((k*3)%4)),('ultra','mari','white','blush','ice')[k%5],'shelf')
for k in range(3): box(f'sh_x{k}',(0.03,1.36+0.44*k,2.17),(0.19,0.38,0.24),('ice','blush','ice')[k],'shelf')
ball('sh_g',(0.12,2.45,1.89),0.09,'plant','shelf')
group('chair',(0.85,1.98,0.6)); cyl('ch_s',(0.85,1.98,0.86),0.20,0.06,'mari','chair',seg=28); cyl('ch_p',(0.85,1.98,0.64),0.025,0.42,'char','chair',seg=10); cyl('ch_f',(0.85,1.98,0.435),0.17,0.025,'char','chair',seg=24); box('ch_b',(1.02,1.82,0.95),(0.04,0.32,0.30),'mari','chair')
group('clo',(0.33,0.65,1.5)); box('cl_b',(0,0.03,0.42),(0.02,1.18,2.16),'ash2','clo'); box('cl_l',(0,0.02,0.42),(0.60,0.02,2.16),'ash','clo'); box('cl_r',(0,1.20,0.42),(0.60,0.02,2.16),'ash','clo'); box('cl_t',(0,0.02,2.56),(0.60,1.2,0.02),'ash','clo'); box('cl_f',(0,0.02,0.42),(0.60,1.2,0.04),'ash','clo'); box('cl_s',(0.02,0.04,2.12),(0.55,1.16,0.02),'ash2','clo')
r=cyl('cl_rod',(0.30,0.62,2.02),0.012,1.16,'metal','clo'); r.rotation_euler=(math.radians(90),0,0)
for j in range(12): box(f'cl_g{j}',(0.12,0.09+0.09*j,1.08+0.10*(j%3)),(0.36,0.045,0.92-0.10*(j%3)),('ultra','white','blush','char','mari','denim','ice')[j%7],'clo')
for j in range(3): box(f'cl_x{j}',(0.08,0.08+0.38*j,2.14),(0.44,0.33,0.28),('blush','ice','blush')[j],'clo')
for j in range(4): box(f'cl_h{j}',(0.14,0.10+0.28*j,0.46),(0.30,0.2,0.11),('mari','white','ultra','char')[j],'clo')
CD=[]
for k,y in enumerate((0.03,0.61)): e=group(f'cd{k}',(0.61,y+0.3,1.5)); par(e,'clo'); CD.append(e); box(f'cd{k}_p',(0.60+0.025*k,y,0.46),(0.02,0.60,2.10),('ice','ultra')[k],f'cd{k}'); box(f'cd{k}_h',(0.62+0.025*k,y+(0.52 if k==0 else 0.05),1.3),(0.012,0.025,0.4),'char',f'cd{k}')
# 5 floor hatch with luggage inside (hinge on the west edge)
group('bay',(1.06,0.34,0.1)); box('hb_f',(0.72,0.07,0.005),(0.69,0.54,0.01),'ash2','bay'); box('hb_s1',(0.76,0.12,0.02),(0.58,0.20,0.32),'blush','bay'); box('hb_s1h',(0.98,0.20,0.34),(0.14,0.03,0.025),'char','bay'); box('hb_s2',(0.76,0.36,0.02),(0.58,0.20,0.28),'mari','bay'); box('hb_s2h',(0.98,0.44,0.30),(0.14,0.03,0.025),'char','bay')
HAT=group('hatch',(0.705,0.34,0.40)); par(HAT,'plat'); box('ht_p',(0.705,0.065,0.382),(0.71,0.55,0.038),'ash','hatch'); box('ht_h',(1.30,0.28,0.4195),(0.03,0.12,0.004),'char','hatch'); box('ht_u',(0.72,0.08,0.379),(0.68,0.52,0.004),'ultra','hatch')
# east wall: roll-down projector screen high, thin ledge
group('ewall',(3.05,1.8,1.5)); box('ew_c',(3.04,1.05,2.18),(0.06,1.3,0.07),'white','ewall'); box('ew_l',(2.98,0.95,0.80),(0.12,1.6,0.03),'ash','ewall')
for k,(y,m) in enumerate(((1.0,'ultra'),(1.35,'blush'),(2.28,'mari'))): box(f'ew_p{k}',(3.06,y,0.83),(0.02,0.24,0.32),m,'ewall')
SCR=group('scr',(3.06,1.70,2.18)); box('sc_p',(3.055,1.10,1.33),(0.012,1.2,0.85),'white','scr'); box('sc_i',(3.048,1.15,1.38),(0.008,1.1,0.74),'pic','scr'); ball('sc_s',(3.05,1.45,1.92),0.07,'mari','scr'); box('sc_g',(3.044,1.15,1.38),(0.006,1.1,0.22),'plant','scr')
group('rug',(2.3,1.7,0)); box('rg',(1.62,1.02,0.003),(1.15,1.4,0.008),'blush','rug'); box('rg2',(1.70,1.10,0.011),(0.99,1.24,0.003),'linen','rug')
# people: movie on the sofa (seat top z 0.37); night: sleeper on the pulled-out bed
group('ppl',(1.85,1.7,0)); sitter('p1',(1.68,1.32,0.37),'ice','s2','h2','ppl'); sitter('p2',(1.68,1.92,0.37),'char','s1','h3','ppl'); cyl('pc',(1.86,1.62,0.42),0.09,0.12,'mari','ppl',r2=0.12); ball('pc2',(1.86,1.62,0.48),0.1,'linen','ppl')
group('wrk',(0.8,1.98,0.9)); cyl('wk_t',(0.84,1.98,1.13),0.12,0.46,'ultra','wrk'); ball('wk_h',(0.84,1.98,1.49),0.1,'s3','wrk'); ball('wk_r',(0.86,1.98,1.53),0.095,'h1','wrk')
for k,dy in enumerate((-0.14,0.14)): a=cyl(f'wk_a{k}',(0.68,1.98+dy,1.24),0.036,0.36,'ultra','wrk'); a.rotation_euler=(0,math.radians(-72),0)
for k,dy in enumerate((-0.07,0.07)): box(f'wk_l{k}',(0.50,1.98+dy-0.045,0.89),(0.36,0.09,0.1),'denim','wrk'); box(f'wk_s{k}',(0.48,1.98+dy-0.045,0.43),(0.08,0.09,0.48),'denim','wrk')
group('slp',(2.0,1.7,0.4)); ball('sl_h',(1.86,2.36,0.51),0.1,'s1','slp'); ball('sl_r',(1.86,2.39,0.54),0.095,'h3','slp'); b=ball('sl_b',(1.86,1.60,0.40),0.17,'ultra','slp',3); b.scale=(1.25,3.3,0.85)
# ---------- BEFORE ----------
group('m_bed',(1.3,1.7,0.2)); box('mb_f',(0.35,1.0,0),(1.98,1.42,0.28),'oldw','m_bed'); box('mb_m',(0.37,1.02,0.28),(1.94,1.38,0.17),'linen','m_bed'); box('mb_d',(0.95,0.99,0.45),(1.35,1.44,0.06),'grey','m_bed')
MP=group('mpl',(0.7,1.4,0.5)); par(MP,'m_bed'); box('mb_p0',(0.42,1.08,0.45),(0.38,0.58,0.11),'white','mpl'); box('mb_p1',(0.42,1.76,0.45),(0.38,0.58,0.11),'white','m_bed')
group('m_dsk',(2.8,1.6,0.4)); box('md_t',(2.50,1.05,0.72),(0.6,1.1,0.04),'oldw','m_dsk')
for k,(x,y) in enumerate(((2.53,1.08),(3.02,1.08),(2.53,2.07),(3.02,2.07))): box(f'md_l{k}',(x,y,0),(0.05,0.05,0.72),'oldw','m_dsk')
box('md_s',(2.95,1.35,0.80),(0.03,0.5,0.32),'char','m_dsk'); box('md_sf',(2.88,1.54,0.76),(0.14,0.12,0.04),'char','m_dsk')
LAMP=group('mlam',(2.62,1.95,0.76)); par(LAMP,'m_dsk'); cyl('ml_b',(2.62,1.95,0.77),0.07,0.03,'mari','mlam'); cyl('ml_p',(2.62,1.95,0.95),0.012,0.36,'mari','mlam'); cyl('ml_s',(2.62,1.95,1.14),0.10,0.12,'mari','mlam',r2=0.05)
group('m_war',(0.5,0.3,1.0)); box('mw_b',(0.05,0.02,0),(1.0,0.55,1.85),'oldw','m_war'); box('mw_d1',(0.07,0.57,0.05),(0.46,0.02,1.75),'grey','m_war'); box('mw_d2',(0.55,0.57,0.05),(0.46,0.02,1.75),'grey','m_war')
SUIT=group('msu',(0.55,0.3,1.95)); par(SUIT,'m_war'); box('ms_1',(0.2,0.08,1.85),(0.7,0.42,0.22),'blush','msu'); box('ms_1h',(0.48,0.495,1.94),(0.14,0.025,0.03),'char','msu')
group('m_box',(1.5,0.3,0.3)); box('mx_1',(1.2,0.05,0),(0.55,0.5,0.4),'card','m_box'); box('mx_2',(1.25,0.09,0.4),(0.42,0.4,0.3),'card','m_box')
group('m_fl',(2.0,2.55,0)); ball('mf_a',(1.0,2.56,0.07),0.12,'denim','m_fl'); ball('mf_b',(1.45,2.55,0.06),0.10,'mari','m_fl'); ball('mf_c',(2.05,0.55,0.06),0.13,'ultra','m_fl'); box('mf_d',(1.95,2.48,0),(0.34,0.18,0.10),'blush','m_fl'); ball('mf_e',(2.4,0.92,0.05),0.1,'blush','m_fl')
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
# ---------- timeline ----------
def clamp(x): return max(0.0,min(1.0,x))
def sm(x): x=clamp(x); return x*x*(3-2*x)
def back(x,s=1.9): x=clamp(x)-1; return 1+(s+1)*x**3+s*x*x
def u(f,a,b): return clamp((f-a)/float(b-a))
def pulse(f,a,b,c,d): return sm(u(f,a,b))*(1-sm(u(f,c,d)))
ST={'m_bed':(4,None,0),'m_box':(12,None,0),'m_war':(16,None,0),'m_dsk':(80,None,0),'m_fl':(76,None,0),
 'plat':(None,9,'drop'),'cush':(None,190,'pop'),'desk':(None,250,'drop'),'chair':(None,270,'pop'),'shelf':(None,262,'pop'),'clo':(None,284,'drop'),
 'ewall':(None,398,'pop'),'rug':(None,404,'pop'),'wrk':(None,436,'win',476),'ppl':(None,488,'win',532),'slp':(None,566,'win',606),'bpil':(None,556,'win',606)}
SKIP=('hatch','mpl','mlam','msu','door','cd0','cd1')
def gstate(n,f):
    v=ST[n]; ex,en,kind=v[:3]; Z=Vector((0,0,0)); O=Vector((1,1,1))
    if en is None:
        if f<ex: return Z,O
        t=u(f,ex,ex+12); e=t*t
        return (Z,Z) if t>=1 else (Vector((0,0,3.0*e)),O*(1-0.85*e))
    if f<en: return Z,Z
    if kind=='win':
        s=max(0.001,back(u(f,en,en+12),2.0))*(1-sm(u(f,v[3],v[3]+8))); return Z,(O*s if s>0.002 else Z)
    if kind=='drop':
        t=u(f,en,en+17); e=1-back(t,1.4); q=1+0.08*math.sin(clamp((t-0.72)/0.28)*math.pi) if t>0.72 else 1
        return Vector((0,0,2.8*max(e,0))),Vector((q,q,1/q/q))*min(1,t*6)
    if kind=='slide': return Vector((2.4*(1-back(u(f,en,en+18),1.0)),0,0)),O
    return Z,O*max(0.001,back(u(f,en,en+12),2.4))
def bedx(f):   # 0 = under the floor, 0.62 = sofa, 1.28 = bed
    a=1.22*pulse(f,96,122,146,164); b=0.62*pulse(f,182,200,236,250); c=0.62*sm(u(f,476,490)); d=0.60*sm(u(f,538,556)); e=1-sm(u(f,604,618))
    return a+b+(c+d)*e
def hatk(f): return pulse(f,344,360,378,392)
def cdk(f): return pulse(f,304,318,326,340)
def scrk(f): return pulse(f,482,496,530,540)
def camA(az,el,dist,tgt,lens):
    a,e=math.radians(az),math.radians(el); t=Vector(tgt); return (tuple(t+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*dist),tgt,lens)
def mix(p,q,t): return (tuple(Vector(p[0]).lerp(Vector(q[0]),t)),tuple(Vector(p[1]).lerp(Vector(q[1]),t)),p[2]+(q[2]-p[2])*t)
C=(1.5,1.35,0.6)
SH=[(1,30,camA(142,40,5.7,C,28),camA(130,33,5.0,C,28)),(31,86,camA(130,33,5.0,C,28),camA(122,30,4.7,(1.35,1.35,0.6),28)),
 (87,167,camA(62,30,4.7,(1.5,1.6,0.35),26),camA(52,26,4.3,(1.6,1.65,0.35),26)),
 (168,241,camA(74,22,4.2,(1.45,1.7,0.55),26),camA(64,20,3.9,(1.5,1.7,0.5),26)),
 (242,340,camA(116,20,4.7,(0.6,1.35,1.25),26),camA(104,17,4.3,(0.55,1.3,1.3),26)),
 (341,395,camA(80,56,3.0,(1.0,0.78,0.42),26),camA(71,53,2.7,(1.03,0.72,0.42),26)),
 (396,431,camA(48,48,6.2,C,28),camA(58,50,6.0,C,28)),(432,477,camA(128,24,4.3,(0.7,1.75,1.0),26),camA(118,22,4.0,(0.7,1.8,1.0),26)),
 (478,535,camA(-28,30,4.6,(2.0,1.6,0.8),25),camA(-18,28,4.4,(2.05,1.6,0.8),25)),
 (536,609,camA(60,34,4.9,(1.7,1.6,0.35),26),camA(50,37,4.6,(1.75,1.65,0.35),26)),(610,690,camA(112,80,7.2,(1.55,1.35,0.3),32),camA(96,84,7.4,(1.55,1.35,0.3),32))]
def cam_at(f):
    if os.environ.get('CAMT'): return eval(os.environ['CAMT'])
    for a,b,p,q in SH:
        if f<=b: return mix(p,q,u(f,a,b) if a==1 else sm(u(f,a,b)))
    return SH[-1][3]
def hidden(f):
    h={'ceil'}; p=cam_at(f)[0]
    if p[1]<0: h|=set(SOUTH)
    if p[0]>W-0.05: h|=set(EAST)|{o.name for o in KIDS['ewall']}|{o.name for o in KIDS['scr']}
    if p[0]<0.05: h|=set(WEST)|{o.name for o in KIDS['shelf']}
    if p[1]>L-0.05: h|=set(NORTH)
    return h
cd=bpy.data.cameras.new('cam'); cam=bpy.data.objects.new('cam',cd); sc.collection.objects.link(cam); sc.camera=cam; cd.sensor_fit='VERTICAL'; cd.sensor_height=36; cd.clip_start=0.05; cd.clip_end=100
HN=set(SOUTH)|set(EAST)|set(WEST)|set(NORTH)|{'ceil'}
GB={n:e.location.copy() for n,e in GR.items()}
KIDS={}
for ob in OB.values():
    q=ob.parent
    while q is not None and q.name[2:] in SKIP: q=q.parent
    if q is not None: KIDS.setdefault(q.name[2:],[]).append(ob)
def apply(f):
    for n,e in GR.items():
        if n not in ST: continue
        off,s=gstate(n,f); e.location=GB[n]+off; e.scale=s
    BED.location=GB['bed']+Vector((bedx(f),0,0)); BED.scale=Vector((1,1,1))*(1 if f>=27 else 0)
    GR['bay'].scale=Vector((1,1,1))*(1 if f>=27 else 0)
    HAT.rotation_euler=(0,math.radians(-88)*hatk(f),0); CD[1].location=GB['cd1']+Vector((0,-0.56*cdk(f),0))
    q=scrk(f); SCR.scale=Vector((1,1,max(q,0.001))) if q>0.01 else Vector((0,0,0))
    if f>=490: GR['cush'].scale=GR['cush'].scale*(1-pulse(f,536,546,612,620))
    q=u(f,1,16); SUIT.location=GB['msu']+Vector((0.25*q,0.62*q,0.35*4*q*(1-q)*0.5-1.35*q*q)); SUIT.rotation_euler=(math.radians(-115)*q,0,0)
    q=u(f,2,18); MP.location=GB['mpl']+Vector((0.55*q,-0.25*q,0.9*4*q*(1-q)*0.55)); MP.rotation_euler=(0,math.radians(200)*q,math.radians(60)*q)
    for n in KIDS:
        z=GR[n].scale.length<1e-4
        for ob in KIDS[n]: ob.hide_render=z
    p,t,l=cam_at(f); cam.location=p; cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cd.lens=l
    h=hidden(f)
    for n in HN: OB[n].hide_render=(n in h)
    if p[0]>W-0.05:
        for ob in KIDS['ewall']+KIDS['scr']: ob.hide_render=True
    OB['dr_leaf'].hide_render=p[1]<0 or p[0]>W-0.05 or 341<=f<=395
    if f>=610: OB['dr_leaf'].hide_render=False
# ---------- render settings ----------
sc.render.engine='BLENDER_WORKBENCH'; sc.render.fps=FPS; sc.frame_start=1; sc.frame_end=NF
sh=sc.display.shading; sh.light='FLAT'; sh.color_type='VERTEX'; sh.show_shadows=bool(os.environ.get('SHADOWS'))
sh.shadow_intensity=0.33; sh.show_cavity=True; sh.cavity_type='BOTH'; sh.cavity_ridge_factor=0.6; sh.cavity_valley_factor=1.0; sh.curvature_ridge_factor=0.8; sh.curvature_valley_factor=1.0
sh.show_object_outline=False; sh.show_specular_highlight=True
sc.display.light_direction=(-0.35,0.45,0.82); sc.display.shadow_focus=0.25; sc.display.render_aa='8'
w=bpy.data.worlds.new('w'); w.color=lin('#33203F')[:3]; sc.world=w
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
