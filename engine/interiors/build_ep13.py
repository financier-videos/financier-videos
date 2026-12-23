# Interiors EP-13 (99 sq ft studio: wall bed that folds down over the sofa, kitchen on one wall, drop-leaf table on wheels, pull-out closet).
# NEW OPENING RULE test #3 (srm.md MA'LUMOT 19-dek): frame 0 = messy studio + big "99 SQ FT" label, the wall-bed cabinet lands inside 1 s;
# people appear only after step 5 (DINNER). Blender 5.3 Workbench. Hook camera: EAST elevation from outside the east wall.
# Usage: python build_ep13.py [test f1,f2,.. | still F out.jpg | frames A B dir] [scale%]   (work dir: env EP13W)
import bpy, bmesh, sys, math, os
from mathutils import Vector, Matrix
FPS=30; NF=690
args=sys.argv[1:]
WORK=os.environ.get('EP13W','/tmp/ep13')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return [x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in c]+[1]
MAT={}
def mat(name,hexc,rough=0.6,metal=0.0):
    m=bpy.data.materials.new(name); m.diffuse_color=lin(hexc); m.roughness=rough; m.metallic=metal; MAT[name]=m; return m
# palette: raspberry / peach / sage / butter, walnut, cream; background dark olive
for n,h in dict(wall='#F3EDE2',wal='#7A5238',wal2='#8E6446',white='#FBF8F1',rasp='#C2376B',peach='#F4A988',sage='#8FA876',butter='#F3D37A',char='#33302C',
  linen='#F7F1E4',glass='#C9E2EA',metal='#C6C8CA',grey='#92908C',led='#FFE2A6',card='#C49A6C',oldw='#A08D78',plant='#4E7F42',s1='#D2A688',s2='#8D5B3E',s3='#EBC4A4',
  h1='#3B2A20',h2='#1E1A18',h3='#A8703A',denim='#5A7390',flA='#C9A77C',flB='#B8946A',base='#5A6340',tile='#DCE5D2').items(): mat(n,h)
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
# ---------- shell: 3.4 x 2.7 x 2.6 m = 9.18 m2 = 98.8 sq ft ----------
W,L,H=3.4,2.7,2.6; T=0.1
box('floor',(-T,-T,-0.12),(W+2*T,L+2*T,0.12),'wal')
for i in range(14): box(f'plank{i}',(0,i*L/14+0.002,0),(W,L/14-0.004,0.003),'flA' if i%2 else 'flB')
box('wallW',(-T,-T,0),(T,L+2*T,H),'wall'); box('wallE',(W,-T,0),(T,L+2*T,H),'wall')
box('wallN_a',(-T,L,0),(1.3+T,T,H),'wall'); box('wallN_b',(2.1,L,0),(W-2.1+T,T,H),'wall'); box('wallN_c',(1.28,L,0),(0.84,T,0.9),'wall'); box('wallN_d',(1.28,L,2.1),(0.84,T,0.5),'wall')
box('win_glass',(1.3,L+0.04,0.9),(0.8,0.02,1.2),'glass')
for n,(p,q) in {'l':((1.3,L-0.02,0.9),(0.04,0.08,1.2)),'r':((2.06,L-0.02,0.9),(0.04,0.08,1.2)),'t':((1.3,L-0.02,2.06),(0.8,0.08,0.04)),'b':((1.3,L-0.02,0.9),(0.8,0.08,0.04)),'m':((1.68,L-0.01,0.9),(0.03,0.05,1.2))}.items(): box('win_f'+n,p,q,'white')
box('wallS_a',(-T,-T,0),(2.45+T,T,H),'wall'); box('wallS_b',(3.25,-T,0),(W-3.25+T,T,H),'wall'); box('wallS_c',(2.43,-T,2.04),(0.84,T,0.56),'wall')
box('ceil',(-T,-T,H),(W+2*T,L+2*T,0.08),'wall')
group('door',(3.25,0,0)); DOOR=box('dr_leaf',(2.45,-0.04,0),(0.8,0.04,2.03),'sage','door',origin=(3.25,-0.02,0)); DOOR.rotation_euler=(0,0,math.radians(-86))
for n,p,q in (('bsS',(0,0,0),(2.45,0.015,0.09)),('bsN',(0,L-0.015,0),(W,0.015,0.09)),('bsW',(0,0,0),(0.015,L,0.09)),('bsE',(W-0.015,0,0),(0.015,L,0.09))): box(n,p,q,'base')
box('art1',(1.3,0.0,1.3),(0.5,0.02,0.65),'rasp'); box('art1i',(1.36,0.02,1.36),(0.38,0.005,0.53),'peach'); box('art2',(1.9,0,1.45),(0.35,0.02,0.45),'butter')
SOUTH=['wallS_a','wallS_b','wallS_c','bsS','art1','art1i','art2']; NORTH=['wallN_a','wallN_b','wallN_c','wallN_d','win_glass','win_fl','win_fr','win_ft','win_fb','win_fm','bsN']
EAST=['wallE','bsE']; WEST=['wallW','bsW']
# ---------- AFTER ----------
# 1 wall-bed cabinet: x 0-0.35, y 0.62-2.13, h 2.5; bed hinges at (0.33, z 0.45), 1.95 long -> reaches x 2.28
group('cab',(0.18,1.375,1.2))
box('cb_l',(0,0.62,0),(0.35,0.03,2.5),'wal','cab'); box('cb_r',(0,2.1,0),(0.35,0.03,2.5),'wal','cab'); box('cb_t',(0,0.62,2.43),(0.35,1.51,0.07),'wal','cab'); box('cb_b',(0.0,0.65,0),(0.02,1.45,2.43),'wal2','cab')
box('cb_led',(0.02,0.7,2.40),(0.05,1.35,0.02),'led','cab')
BED=group('bed',(0.33,1.375,0.45)); par(BED,'cab')
box('bd_p',(0.30,0.66,0.45),(0.03,1.43,1.95),'wal2','bed')
for k in range(3): box(f'bd_s{k}',(0.33,0.70,0.62+0.6*k),(0.008,1.35,0.5),'wal','bed')
box('bd_m',(0.10,0.69,0.48),(0.20,1.37,1.89),'linen','bed'); box('bd_d',(0.075,0.68,0.98),(0.03,1.39,1.38),'rasp','bed'); box('bd_f',(0.06,0.68,0.98),(0.02,1.39,0.2),'peach','bed')
for k,y in enumerate((0.76,1.42)): box(f'bd_w{k}',(0.045,y,0.52),(0.06,0.57,0.34),'white','bed')
# 2 low sofa under it: x 0.36-1.0, seat 0.40 (panel underside 0.45 when the bed is down)
group('sofa',(0.68,1.375,0.2)); box('sf_b',(0.36,0.66,0.06),(0.64,1.43,0.2),'sage','sofa')
for k,y in enumerate((0.68,1.385)): box(f'sf_c{k}',(0.37,y,0.26),(0.64,0.685,0.14),'sage','sofa')
for k,y in enumerate((0.70,2.0)): box(f'sf_l{k}',(0.9,y,0),(0.05,0.05,0.06),'char','sofa')
group('pil',(0.45,1.375,0.55)); 
for k,(y,m) in enumerate(((0.72,'peach'),(1.18,'butter'),(1.62,'peach'))): box(f'pl_{k}',(0.35,y,0.40),(0.12,0.42,0.32),m,'pil')
# side towers: books (south), pull-out closet (north, step 5)
group('tower',(0.17,0.4,1.0)); box('tw_l',(0,0.2,0),(0.35,0.02,2.5),'wal','tower'); box('tw_r',(0,0.59,0),(0.35,0.02,2.5),'wal','tower'); box('tw_b',(0,0.2,0),(0.02,0.4,2.5),'wal2','tower')
for k in range(7):
    box(f'tw_s{k}',(0,0.2,0.02+0.405*k),(0.35,0.41,0.025),'wal','tower')
    if k<6:
        for j,m in enumerate(('rasp','butter','sage','peach')): box(f'tw_k{k}{j}',(0.05,0.24+0.055*j,0.045+0.405*k),(0.22,0.045,0.22+0.03*((j+k)%4)),m if k%2 else ('peach','sage','rasp','butter')[j],'tower')
# 3 kitchen on the east wall: x 2.8-3.4, y 0.95-2.7 : fridge, stove, sink
group('kit',(3.1,1.82,0.45))
box('kt_b',(2.82,0.95,0.08),(0.58,1.75,0.78),'sage','kit'); box('kt_k',(2.88,0.95,0),(0.5,1.75,0.08),'char','kit'); box('kt_t',(2.8,0.95,0.86),(0.6,1.75,0.04),'linen','kit')
box('kt_f',(2.80,0.97,0.10),(0.02,0.54,0.74),'metal','kit'); box('kt_fh',(2.78,1.45,0.45),(0.02,0.025,0.3),'char','kit')
for k,y in enumerate((1.54,2.12)): box(f'kt_d{k}',(2.805,y,0.10),(0.015,0.555,0.74),'peach','kit'); box(f'kt_h{k}',(2.785,y+0.2,0.76),(0.02,0.16,0.02),'char','kit')
box('kt_hob',(2.86,1.6,0.9),(0.46,0.36,0.012),'char','kit')
for k,x in enumerate((2.98,3.2)): cyl(f'kt_r{k}',(x,1.78,0.917),0.08,0.01,'rasp','kit')
box('kt_s',(2.9,2.15,0.895),(0.38,0.42,0.01),'metal','kit'); box('kt_tp',(3.3,2.34,0.9),(0.03,0.03,0.26),'metal','kit'); box('kt_tp2',(3.12,2.34,1.14),(0.2,0.03,0.03),'metal','kit')
group('kpot',(3.2,1.78,1.0)); cyl('kp_p',(3.2,1.78,0.99),0.085,0.13,'rasp','kpot'); cyl('kp_l',(3.2,1.78,1.06),0.09,0.02,'peach','kpot')
group('kwall',(3.3,1.8,1.5)); box('kw_t',(3.385,0.95,0.9),(0.015,1.75,0.55),'tile','kwall')
for z in (1.5,1.85): box(f'kw_s{int(z*100)}',(3.18,0.95,z),(0.22,1.75,0.03),'wal','kwall')
for k in range(7):
    cyl(f'kw_c{k}',(3.29,1.1+0.23*k,1.53+0.06),0.05,0.12,('rasp','butter','white','peach')[k%4],'kwall'); box(f'kw_j{k}',(3.24,1.04+0.23*k,1.88),(0.1,0.12,0.12+0.03*(k%3)),('sage','white','butter')[k%3],'kwall')
# 4 drop-leaf table on wheels: folded 0.8 x 0.26 under the window, open 0.8 x 0.9 by the sofa; 2 stacking stools
TAB=group('tab',(1.7,2.55,0))
box('tb_t',(1.3,2.45,0.72),(0.8,0.2,0.03),'butter','tab')
for k,x in enumerate((1.34,2.0)): box(f'tb_l{k}',(x,2.47,0.05),(0.06,0.16,0.67),'wal','tab')
box('tb_c',(1.38,2.53,0.3),(0.64,0.04,0.1),'wal','tab')
for k,(x,y) in enumerate(((1.37,2.48),(1.37,2.62),(2.03,2.48),(2.03,2.62))): ball(f'tb_w{k}',(x,y,0.03),0.03,'char','tab')
LF1=group('leaf1',(1.7,2.45,0.745)); par(LF1,'tab'); box('tb_f1',(1.3,2.435,0.375),(0.8,0.02,0.37),'butter','leaf1')
LF2=group('leaf2',(1.7,2.65,0.745)); par(LF2,'tab'); box('tb_f2',(1.3,2.645,0.375),(0.8,0.02,0.37),'butter','leaf2')
STO=[]
for k in range(2):
    e=group(f'st{k}',(2.38,2.5,0)); STO.append(e); m=('rasp','peach')[k]; cyl(f'st{k}_s',(2.38,2.5,0.45),0.16,0.035,m,f'st{k}',seg=24)
    for j in range(4):
        a=math.radians(45+90*j); cyl(f'st{k}_l{j}',(2.38+0.12*math.cos(a),2.5+0.12*math.sin(a),0.22),0.014,0.44,'wal',f'st{k}',seg=8)
# 5 pull-out closet y 2.17-2.67, x 0-0.6, h 2.5: carcass + sliding unit
group('clo',(0.3,2.42,1.2)); box('cl_l',(0,2.16,0),(0.6,0.02,2.5),'wal','clo'); box('cl_r',(0,2.66,0),(0.6,0.02,2.5),'wal','clo'); box('cl_t',(0,2.16,2.48),(0.6,0.52,0.02),'wal','clo')
PULL=group('pull',(0.3,2.42,1.2)); par(PULL,'clo')
box('pu_f',(0.58,2.17,0.03),(0.03,0.49,2.44),'rasp','pull'); box('pu_h',(0.61,2.25,1.0),(0.02,0.025,0.35),'metal','pull'); box('pu_b',(0.03,2.2,0.05),(0.55,0.43,0.03),'wal2','pull'); box('pu_k',(0.02,2.2,0.05),(0.02,0.43,2.3),'wal2','pull'); box('pu_m',(0.03,2.2,1.72),(0.55,0.43,0.02),'wal2','pull')
r=cyl('pu_r',(0.3,2.42,1.62),0.012,0.55,'metal','pull'); r.rotation_euler=(0,math.radians(90),0)
for j,m in enumerate(('peach','denim','butter','white','sage','rasp','char')): box(f'pu_g{j}',(0.07+0.07*j,2.25,0.72),(0.035,0.34,0.88),m,'pull')
for j in range(3): box(f'pu_s{j}',(0.06+0.17*j,2.26,0.08),(0.12,0.28,0.1),('white','rasp','butter')[j],'pull')
for j in range(2): box(f'pu_x{j}',(0.05+0.27*j,2.24,1.74),(0.24,0.34,0.3),'card','pull')
group('rug',(1.6,1.35,0)); box('rg',(1.05,0.6,0.003),(1.3,1.5,0.009),'peach','rug'); box('rg2',(1.13,0.68,0.012),(1.14,1.34,0.003),'linen','rug')
# people: dinner for four
group('ppl',(1.5,1.4,0)); sitter('p1',(0.72,1.13,0.41),'rasp','s1','h1','ppl'); sitter('p2',(0.72,1.67,0.41),'butter','s2','h2','ppl')
sitter('p3',(2.22,1.13,0.47),'sage','s3','h3','ppl',-1); sitter('p4',(2.22,1.67,0.47),'peach','s2','h2','ppl',-1)
group('food',(1.55,1.4,0.75)); cyl('fd_b',(1.55,1.4,0.80),0.13,0.09,'rasp','food',r2=0.17); ball('fd_g',(1.55,1.4,0.84),0.12,'plant','food')
for k,(x,y) in enumerate(((1.28,1.13),(1.28,1.67),(1.82,1.13),(1.82,1.67))): cyl(f'fd_p{k}',(x,y,0.757),0.1,0.012,'white','food'); cyl(f'fd_c{k}',(x+(0.03 if x<1.5 else -0.03),y+0.15,0.79),0.028,0.08,'sage','food')
# NIGHT sleeper on the lowered bed (bed frame: head at x 0.33+, mattress top z 0.68)
group('slp',(1.2,1.375,0.75)); ball('sl_h',(0.62,1.05,0.80),0.1,'s1','slp'); ball('sl_r',(0.60,1.05,0.83),0.095,'h1','slp'); b=ball('sl_b',(1.3,1.05,0.72),0.17,'rasp','slp',3); b.scale=(3.2,1.2,0.8)
# ---------- BEFORE ----------
group('m_bed',(0.98,1.75,0.2)); box('mb_f',(0,1.05,0),(1.97,1.42,0.28),'oldw','m_bed'); box('mb_m',(0.02,1.07,0.28),(1.93,1.38,0.17),'linen','m_bed'); box('mb_d',(0.55,1.04,0.45),(1.4,1.44,0.06),'grey','m_bed')
for k,y in enumerate((1.12,1.8)): box(f'mb_p{k}',(0.06,y,0.45),(0.38,0.58,0.11),'white','m_bed')
group('m_tab',(2.6,1.2,0.4)); box('mt_t',(2.27,0.85,0.70),(0.65,1.1,0.04),'oldw','m_tab')
for k,(x,y) in enumerate(((2.3,0.88),(2.84,0.88),(2.3,1.87),(2.84,1.87))): box(f'mt_l{k}',(x,y,0),(0.05,0.05,0.7),'oldw','m_tab')
MPZ=group('mpz',(2.5,1.1,0.76)); par(MPZ,'m_tab'); box('mp_b',(2.3,0.92,0.74),(0.38,0.38,0.05),'card','mpz'); box('mp_r',(2.36,0.98,0.79),(0.26,0.26,0.005),'rasp','mpz')
box('mt_x',(2.4,1.45,0.74),(0.28,0.32,0.02),'char','m_tab')
MPAN=group('mpan',(2.65,1.75,0.85)); par(MPAN,'m_tab')
for k in range(4): cyl(f'mpn{k}',(2.65,1.72,0.78+0.075*k),0.13-0.015*k,0.07,('rasp','metal','peach','metal')[k],'mpan')
group('m_ch',(3.1,1.2,0.3)); box('mc_s',(3.0,1.0,0.43),(0.4,0.4,0.04),'oldw','m_ch'); box('mc_b',(3.36,1.0,0.47),(0.04,0.4,0.42),'oldw','m_ch')
for k,(x,y) in enumerate(((3.01,1.01),(3.36,1.01),(3.01,1.36),(3.36,1.36))): box(f'mc_l{k}',(x,y,0),(0.035,0.035,0.43),'oldw','m_ch')
box('mc_x',(3.03,1.04,0.47),(0.3,0.3,0.12),'denim','m_ch')
group('m_frg',(3.1,2.4,0.4)); box('mf_b',(2.83,2.13,0),(0.55,0.55,0.86),'white','m_frg'); box('mf_h',(2.81,2.2,0.4),(0.02,0.03,0.3),'grey','m_frg'); box('mf_o',(2.88,2.18,0.86),(0.42,0.36,0.24),'char','m_frg')
group('m_rack',(1.2,0.3,0.8)); r=cyl('mr_r',(1.2,0.27,1.6),0.015,1.2,'metal','m_rack'); r.rotation_euler=(0,math.radians(90),0)
for k,x in enumerate((0.6,1.8)): box(f'mr_p{k}',(x-0.015,0.255,0),(0.03,0.03,1.62),'metal','m_rack'); box(f'mr_f{k}',(x-0.02,0.05,0),(0.04,0.45,0.04),'metal','m_rack')
for j in range(11): box(f'mr_g{j}',(0.66+0.1*j,0.09,0.72+0.05*(j%3)),(0.05,0.36,0.84-0.05*(j%3)),('denim','rasp','grey','butter','char','peach')[j%6],'m_rack')
group('m_box',(0.3,0.5,0.4)); box('mx_1',(0.04,0.08,0),(0.5,0.6,0.42),'card','m_box'); box('mx_2',(0.08,0.14,0.42),(0.4,0.46,0.34),'card','m_box'); 
group('m_fl',(2.3,0.6,0)); box('ms_a',(2.0,0.12,0),(0.45,0.62,0.12),'rasp','m_fl'); box('ms_b',(2.0,0.10,0.12),(0.45,0.04,0.5),'rasp','m_fl'); ball('ms_c',(2.2,0.42,0.14),0.16,'butter','m_fl'); ball('ms_d',(2.6,0.62,0.07),0.12,'denim','m_fl'); ball('ms_e',(2.1,0.9,0.06),0.1,'sage','m_fl')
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
ST={'m_bed':(4,None,0),'m_box':(20,None,0),'m_rack':(84,None,0),'m_ch':(98,None,0),'m_tab':(100,None,0),'m_frg':(170,None,0),'m_fl':(244,None,0),
 'cab':(None,9,'drop'),'tower':(None,46,'drop'),'sofa':(None,86,'slide'),'pil':(None,100,'pop'),'kit':(None,180,'drop'),'kwall':(None,200,'pop'),'kpot':(None,214,'pop'),
 'tab':(None,252,'drop'),'st0':(None,264,'pop'),'st1':(None,270,'pop'),'clo':(None,328,'drop'),'rug':(None,398,'pop'),
 'ppl':(None,452,'win',526),'food':(None,444,'win',526),'slp':(None,560,'win',588)}
SKIP=('bed','leaf1','leaf2','pull','mpz','mpan','door')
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
def bedang(f):   # demo over the sofa in step 2; NIGHT: down until the top view
    return math.radians(90)*max(pulse(f,112,130,146,162),pulse(f,540,556,600,614))
def tabk(f): return max(pulse(f,280,296,309,321),pulse(f,430,442,524,534))   # 0 folded under the window, 1 open by the sofa
def pull(f): return 0.56*pulse(f,350,364,378,390)
def camA(az,el,dist,tgt,lens):
    a,e=math.radians(az),math.radians(el); t=Vector(tgt); return (tuple(t+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*dist),tgt,lens)
def mix(p,q,t): return (tuple(Vector(p[0]).lerp(Vector(q[0]),t)),tuple(Vector(p[1]).lerp(Vector(q[1]),t)),p[2]+(q[2]-p[2])*t)
C=(1.6,1.35,0.6)
SH=[(1,30,camA(92,36,5.8,C,28),camA(80,29,5.0,C,28)),(31,83,camA(80,29,5.0,C,28),camA(74,27,4.7,(1.4,1.35,0.7),28)),
 (84,167,camA(58,17,4.3,(0.75,1.35,0.85),26),camA(50,20,4.0,(0.8,1.35,0.8),26)),
 (168,243,((1.05,0.35,1.75),(2.95,1.75,0.95),19),((1.2,0.5,1.65),(3.0,1.78,0.98),20)),
 (244,325,camA(32,34,4.4,(1.6,1.75,0.5),26),camA(22,30,4.1,(1.6,1.75,0.5),26)),
 (326,395,camA(46,15,4.1,(0.7,2.1,1.15),26),camA(36,18,3.8,(0.75,2.1,1.1),26)),
 (396,429,camA(118,50,6.4,C,28),camA(108,54,6.2,C,28)),(430,533,camA(8,20,4.6,(1.45,1.4,0.7),26),camA(20,24,4.2,(1.45,1.4,0.7),26)),
 (534,609,camA(48,26,4.7,(1.15,1.35,0.6),26),camA(40,30,4.3,(1.15,1.35,0.6),26)),(610,690,camA(66,80,7.4,(1.7,1.35,0.3),32),camA(80,84,7.6,(1.7,1.35,0.3),32))]
def cam_at(f):
    if os.environ.get('CAMT'): return eval(os.environ['CAMT'])
    for a,b,p,q in SH:
        if f<=b: return mix(p,q,u(f,a,b) if a==1 else sm(u(f,a,b)))
    return SH[-1][3]
def hidden(f):
    h={'ceil'}; p=cam_at(f)[0]
    if p[1]<0: h|=set(SOUTH)
    if p[0]>W-0.05: h|=set(EAST)|{o.name for o in KIDS['kwall']}
    if p[0]<0.05: h|=set(WEST)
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
    k=tabk(f); TAB.location=TAB.location+Vector((-0.15*k,-1.15*k,0)); up=sm(u(k,0.75,1.0)); LF1.rotation_euler=(math.radians(-90)*up,0,0); LF2.rotation_euler=(math.radians(90)*up,0,0)
    ks=sm(u(k,0.0,1.0)); STO[0].location=STO[0].location+Vector((-0.16*ks,-1.37*ks,0)); STO[1].location=STO[1].location+Vector((-0.16*ks,-0.83*ks,0.08*(1-ks)))
    BED.rotation_euler=(0,bedang(f),0); PULL.location=GB['pull']+Vector((pull(f),0,0))
    # back pillows tuck flat onto the seat while the bed is down
    if bedang(f)>0.01: GR['pil'].scale=Vector((1,1,1))*max(0.0,1-sm(u(bedang(f),0.0,0.5)))
    q=u(f,1,16); MPAN.location=GB['mpan']+Vector((0.5*q,0.12*q,0.35*4*q*(1-q)*0.5-0.78*q*q)); MPAN.rotation_euler=(0,math.radians(150)*q,0)
    q=u(f,3,17); MPZ.location=GB['mpz']+Vector((-0.42*q,-0.1*q,-0.7*q*q)); MPZ.rotation_euler=(0,math.radians(-50)*math.sin(q*math.pi),0)
    for n in KIDS:
        z=GR[n].scale.length<1e-4
        for ob in KIDS[n]: ob.hide_render=z
    p,t,l=cam_at(f); cam.location=p; cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cd.lens=l
    h=hidden(f)
    for n in HN: OB[n].hide_render=(n in h)
    if p[0]>W-0.05:
        for ob in KIDS['kwall']: ob.hide_render=True
    OB['dr_leaf'].hide_render=p[0]>W-0.05 or p[1]<0
    if 396<=f<=429 or f>=610: OB['dr_leaf'].hide_render=False
# ---------- render settings ----------
sc.render.engine='BLENDER_WORKBENCH'; sc.render.fps=FPS; sc.frame_start=1; sc.frame_end=NF
sh=sc.display.shading; sh.light='FLAT'; sh.color_type='VERTEX'; sh.show_shadows=bool(os.environ.get('SHADOWS'))
sh.shadow_intensity=0.33; sh.show_cavity=True; sh.cavity_type='BOTH'; sh.cavity_ridge_factor=0.6; sh.cavity_valley_factor=1.0; sh.curvature_ridge_factor=0.8; sh.curvature_valley_factor=1.0
sh.show_object_outline=False; sh.show_specular_highlight=True
sc.display.light_direction=(-0.35,0.45,0.82); sc.display.shadow_focus=0.25; sc.display.render_aa='8'
w=bpy.data.worlds.new('w'); w.color=lin('#2A2E1B')[:3]; sc.world=w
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
