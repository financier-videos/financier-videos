# Interiors EP-09 (72 sq ft room that became a home gym; the college son comes home for Christmas: platform with a gym mat on top and a
# trundle bed that rolls out from under it, weights on a pegboard, fold-down desk, rower that stands up in the corner).
# Blender 5.3 Workbench. Opening motion: an exercise ball bounces, a dumbbell rolls off the bench, his duffel bag drops in the doorway.
# Usage: python build_ep09.py [test f1,f2,.. | still F out.jpg | frames A B dir] [scale%]   (work dir: env EP9W)
import bpy, bmesh, sys, math, os
from mathutils import Vector, Matrix
FPS=30; NF=780
args=sys.argv[1:]
WORK=os.environ.get('EP9W','/tmp/ep09')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return [x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in c]+[1]
MAT={}
def mat(name,hexc,rough=0.6,metal=0.0):
    m=bpy.data.materials.new(name); m.diffuse_color=lin(hexc); m.roughness=rough; m.metallic=metal; MAT[name]=m; return m
# EP-09 palette: forest green / mustard / brick red / cream, birch wood, steel blue-grey; background deep pine
mat('wall','#F3EEE4',0.9); mat('birch','#E3CFA8',0.55); mat('white','#FAFAF7',0.45)
mat('forest','#2E5E4E',0.8); mat('mustard','#D9A13B',0.8); mat('brick','#B5473A',0.8); mat('cream','#F2E8D5',0.9); mat('steel','#5C6B7A',0.5)
mat('char','#2A2D31',0.4); mat('linen','#F5F1E8',0.95); mat('glass','#BFDDE6',0.15); mat('metal','#B4B8BE',0.3,0.8); mat('rubber','#3A3F45',0.7)
mat('card','#C49A6C',0.9); mat('oldwood','#7E6450',0.55); mat('plant','#3F7F4A',0.9); mat('pants','#3E4656',0.8); mat('skin','#D2A688',0.8)
mat('hairb','#4A3426',0.8); mat('hairm','#6B4A35',0.8); mat('denim','#4F6E92',0.8); mat('ballc','#5FA8C8',0.6); mat('led','#FFE7B0',1.0)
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
def person(g,base,h,shirt,parent,hair='hairb',bun=False,arms_up=False):
    x,y,z=base; s=h/1.2
    cyl(g+'_l1',(x-0.05*s,y,z+0.26*s),0.045*s,0.52*s,'pants' if not bun else 'char',parent); cyl(g+'_l2',(x+0.05*s,y,z+0.26*s),0.045*s,0.52*s,'pants' if not bun else 'char',parent)
    cyl(g+'_t',(x,y,z+0.73*s),0.12*s,0.42*s,shirt,parent); ball(g+'_h',(x,y,z+1.07*s),0.1*s,'skin',parent); ball(g+'_hr',(x,y-0.012,z+1.105*s),0.093*s,hair,parent)
    if bun: ball(g+'_bun',(x,y+0.06*s,z+1.15*s),0.045*s,hair,parent)
    for k,dx in enumerate((-0.16,0.16)):
        a=cyl(f'{g}_a{k+1}',(x+dx*s,y,z+(0.98 if arms_up else 0.74)*s),0.035*s,0.36*s,shirt,parent)
        a.rotation_euler=(0,math.radians(-18 if dx<0 else 18),0) if arms_up else (math.radians(10),0,0)
def sitter(g,base,shirt,face,h=1.0,hair='hairb'):
    x,y,z=base; s=h
    group(g,base)
    d={'E':(1,0),'N':(0,1),'W':(-1,0),'S':(0,-1)}[face]
    cyl(g+'_t',(x,y,z+0.22*s),0.11*s,0.42*s,shirt,g); ball(g+'_h',(x,y,z+0.55*s),0.095*s,'skin',g); ball(g+'_hr',(x-0.012*d[0],y-0.012*d[1],z+0.585*s),0.088*s,hair,g)
    for k,dy in enumerate((-0.06,0.06)):   # legs over the edge, feet on the floor
        box(f'{g}_th{k}',(x,y+dy-0.04,z-0.02),(0.28*d[0] if d[0] else 0.08,0.08,0.09),'denim',g)
        box(f'{g}_sh{k}',(x+0.24*d[0],y+dy-0.04,0.0),(0.08,0.08,z+0.02),'denim',g)
def dumbbell(name,c,axis,m,parent,L=0.30,r=0.055):   # bar + 2 hex-ish weights; axis 'x' or 'y'
    x,y,z=c; rot=(0,math.radians(90),0) if axis=='x' else (math.radians(90),0,0)
    b=cyl(name+'_bar',c,0.014,L,'metal',parent); b.rotation_euler=rot
    for k,s in enumerate((-1,1)):
        p=(x+s*L*0.38,y,z) if axis=='x' else (x,y+s*L*0.38,z)
        w=cyl(f'{name}_w{k}',p,r,0.07,m,parent,seg=8); w.rotation_euler=rot
# ---------- shell (EP-09: 2.4 x 2.8 x 2.5 m = 6.72 m2 = 72.3 sq ft) ----------
W,L,H=2.4,2.8,2.5; T=0.1
box('floor',(-T,-T,-0.12),(W+2*T,L+2*T,0.12),'birch')
mat('flA','#D9C6A2',0.5); mat('flB','#C8B38D',0.5); mat('wains','#DCE3DC',0.85)
for i in range(10): box(f'plank{i}',(0,i*L/10+0.002,0.0),(W,L/10-0.004,0.003),'flA' if i%2 else 'flB')   # planks run east-west (EP-08: north-south)
box('wallW',(-T,-T,0),(T,L+2*T,H),'wall'); box('wallE',(W,-T,0),(T,L+2*T,H),'wall')
# north wall, window x 1.1-1.9, z 0.9-2.1
box('wallN_a',(-T,L,0),(1.1+T,T,H),'wall'); box('wallN_b',(1.9,L,0),(W-1.9+T,T,H),'wall'); box('wallN_c',(1.08,L,0),(0.84,T,0.9),'wall'); box('wallN_d',(1.08,L,2.1),(0.84,T,0.4),'wall')
box('win_glass',(1.1,L+0.04,0.9),(0.8,0.02,1.2),'glass')
for n,(p,s) in {'l':((1.1,L+0.02,0.9),(0.04,0.06,1.2)),'r':((1.86,L+0.02,0.9),(0.04,0.06,1.2)),'t':((1.1,L+0.02,2.06),(0.8,0.06,0.04)),'b':((1.1,L+0.02,0.9),(0.8,0.06,0.04))}.items(): box('win_f'+n,p,s,'white')
# south wall, door opening x 0.1-0.9 (h 2.04); the door leaf stands open against the west wall
box('wallS_a',(-T,-T,0),(0.1+T,T,H),'wall'); box('wallS_b',(0.9,-T,0),(W-0.9+T,T,H),'wall'); box('wallS_c',(0.08,-T,2.04),(0.84,T,0.46),'wall')
box('ceil',(-T,-T,H),(W+2*T,L+2*T,0.08),'wall'); OB['ceil'].display.show_shadows=False
box('hall',(-0.4,-1.6,-0.005),(1.8,1.5,0.005),'cream'); box('hallW',(-0.4,-1.4,0),(1.8,0.08,2.4),'mustard')
group('door',(0.1,0.0,0)); DOOR=box('dr_leaf',(0.1,-0.04,0.0),(0.8,0.04,2.03),'white','door',origin=(0.1,-0.02,0)); box('dr_knob',(0.82,0.0,0.95),(0.05,0.05,0.05),'metal',DOOR)
DOOR.rotation_euler=(0,0,math.radians(82))
WS={'S':[((0.9,0,0),(1.5,0.012,1.0))],'N':[((0,L-0.012,0),(W,0.012,0.9))],'W':[((0,0.9,0),(0.012,L-0.9,1.0))],'E':[((W-0.012,0,0),(0.012,L,1.0))]}
WSN={k:[] for k in WS}
for k,lst in WS.items():
    for i,(p0,sz) in enumerate(lst):
        box(f'ws_{k}{i}',p0,sz,'wains'); WSN[k].append(f'ws_{k}{i}')
        cp=(p0[0]-(0.005 if k=='E' else 0),p0[1]-(0.005 if k=='N' else 0),sz[2]); cs=(sz[0] if k in 'SN' else 0.017,sz[1] if k in 'WE' else 0.017,0.03)
        box(f'wc_{k}{i}',cp,cs,'forest'); WSN[k].append(f'wc_{k}{i}')
SOUTH=['wallS_a','wallS_b','wallS_c','hallW']+WSN['S']; EAST=['wallE']+WSN['E']; NORTH=['wallN_a','wallN_b','wallN_c','wallN_d','win_glass','win_fl','win_fr','win_ft','win_fb']+WSN['N']; WEST=['wallW']+WSN['W']

# ---------- AFTER ----------
# 1 platform on the west wall: x 0-1.0, y 0.85-2.8, top 0.45 m; gym mat on top; open east side = the trundle's front
group('plat',(0.5,1.82,0))
box('pl_top',(0.0,0.85,0.41),(1.0,1.95,0.04),'birch','plat'); box('pl_s',(0.0,0.85,0.0),(1.0,0.04,0.41),'birch','plat'); box('pl_n',(0.0,2.76,0.0),(1.0,0.04,0.41),'birch','plat')
box('pl_kick',(0.0,0.89,0.0),(0.03,1.87,0.41),'birch','plat'); box('pl_edge',(0.97,0.85,0.43),(0.05,1.95,0.025),'forest','plat')
group('mat',(0.5,1.82,0.46)); box('mt_m',(0.05,0.95,0.45),(0.9,1.75,0.03),'forest','mat'); box('mt_s',(0.05,1.35,0.481),(0.9,0.03,0.002),'cream','mat')
box('mt_blk',(0.7,2.45,0.48),(0.22,0.14,0.10),'mustard','mat'); box('mt_tw',(0.1,2.45,0.48),(0.4,0.22,0.05),'brick','mat')
# 2 trundle bed under the platform: frame x 0.03-0.98, slides out 0.93 m east (x 0.96-1.91); mattress top 0.36 < platform underside 0.41
group('trun',(0.5,1.82,0))
box('tr_fr',(0.03,0.90,0.04),(0.92,1.86,0.14),'birch','trun'); box('tr_front',(0.95,0.88,0.02),(0.04,1.90,0.37),'forest','trun')
box('tr_pull',(0.99,1.65,0.22),(0.03,0.3,0.04),'metal','trun')
for k,y in enumerate((0.95,2.68)): cyl(f'tr_cw{k}',(0.9,y,0.03),0.03,0.03,'rubber','trun'); OB[f'tr_cw{k}'].rotation_euler=(0,math.radians(90),0)
box('tr_mat',(0.05,0.92,0.18),(0.89,1.82,0.17),'linen','trun'); box('tr_bl',(0.05,0.92,0.345),(0.89,1.15,0.02),'brick','trun'); box('tr_bl2',(0.05,2.02,0.35),(0.89,0.1,0.02),'cream','trun')
box('tr_pil',(0.15,2.35,0.35),(0.68,0.32,0.06),'white','trun')
# 3 pegboard on the south wall (east of the door): x 1.05-2.35, z 0.5-1.9; dumbbells on hooks, kettlebell shelf, bands
group('peg',(1.7,0.02,1.2))
box('pg_b',(1.05,0.0,0.5),(1.3,0.025,1.4),'cream','peg')
for k in range(10):
    for j in range(10): box(f'pg_h{k}_{j}',(1.12+k*0.125,0.024,0.57+j*0.135),(0.012,0.003,0.012),'birch','peg')
for n,(p,s) in {'t':((1.03,0.0,1.88),(1.34,0.04,0.04)),'b':((1.03,0.0,0.48),(1.34,0.04,0.04)),'l':((1.03,0.0,0.48),(0.04,0.04,1.44)),'r':((2.33,0.0,0.48),(0.04,0.04,1.44))}.items(): box('pg_f'+n,p,s,'forest','peg')
box('pg_sh',(1.95,0.02,0.72),(0.36,0.2,0.03),'birch','peg')
group('dbs',(1.6,0.1,1.2))
for k,(z,m) in enumerate(((1.55,'brick'),(1.25,'mustard'),(0.95,'steel'))):
    box(f'db_hk{k}a',(1.18,0.02,z-0.07),(0.03,0.16,0.03),'metal','dbs'); box(f'db_hk{k}b',(1.62,0.02,z-0.07),(0.03,0.16,0.03),'metal','dbs')
    dumbbell(f'dbA{k}',(1.32,0.12,z),'x',m,'dbs',0.26,0.05+0.008*k); dumbbell(f'dbB{k}',(1.76,0.12,z),'x',m,'dbs',0.26,0.05+0.008*k)
group('kb',(2.13,0.12,0.75)); ball('kb_b',(2.13,0.12,0.84),0.085,'char','kb'); cyl('kb_h',(2.13,0.12,0.95),0.05,0.03,'char','kb')
box('kb_rope',(2.0,0.03,1.15),(0.04,0.04,0.55),'brick','kb'); box('kb_rope2',(2.08,0.03,1.2),(0.04,0.04,0.5),'mustard','kb')
# 4 fold-down desk on the east wall: wall cabinet y 1.2-2.2; leaf 0.5 x 1.0 hinged at x 2.32, z 0.74; folded = upright against the cabinet
group('desk',(2.36,1.7,1.0))
box('dk_cab',(2.32,1.2,0.74),(0.08,1.0,0.62),'birch','desk'); box('dk_shelf',(2.18,1.2,1.62),(0.22,1.0,0.03),'birch','desk')
for k,(y,m) in enumerate(((1.28,'forest'),(1.36,'brick'),(1.43,'mustard'),(1.50,'steel'))): box(f'dk_bk{k}',(2.22,y,1.65),(0.16,0.06,0.24-0.02*k),m,'desk')
LEAF=group('leaf',(2.32,1.7,0.74)); par(LEAF,'desk')
box('lf_top',(1.82,1.2,0.71),(0.5,1.0,0.03),'mustard','leaf'); box('lf_edge',(1.82,1.2,0.70),(0.03,1.0,0.02),'forest','leaf')
for k,y in enumerate((1.25,2.13)): box(f'lf_leg{k}',(1.84,y,0.0),(0.025,0.025,0.70),'metal','leaf')
group('lap',(2.05,1.7,0.75)); box('lp_b',(1.9,1.55,0.74),(0.3,0.36,0.02),'steel','lap'); box('lp_s',(2.17,1.55,0.76),(0.02,0.36,0.24),'char','lap')
cyl('lp_mug',(1.95,2.05,0.79),0.04,0.1,'brick','lap')
group('tree',(2.28,1.95,1.65)); cyl('tre_c',(2.28,1.95,1.83),0.11,0.32,'forest','tree',seg=10,r2=0.0); cyl('tre_p',(2.28,1.95,1.69),0.05,0.06,'brick','tree')
ball('tre_s',(2.28,1.95,2.0),0.025,'mustard','tree',sub=1)
# 5 rower: drops lying along the east wall (x 2.05-2.3, y 0.5-2.65), then stands up on its north end (pivot y 2.6, z 0.06)
group('rower',(2.18,2.6,0.06))
ROT=group('rrot',(2.18,2.6,0.06)); par(ROT,'rower')
box('rw_rail',(2.12,0.55,0.06),(0.12,2.05,0.07),'metal','rrot'); box('rw_seat',(2.08,1.0,0.13),(0.2,0.32,0.07),'char','rrot')
cyl('rw_fly',(2.18,2.5,0.25),0.2,0.12,'forest','rrot'); OB['rw_fly'].rotation_euler=(0,math.radians(90),0)
box('rw_ft',(2.05,2.15,0.08),(0.26,0.12,0.12),'char','rrot'); box('rw_hb',(2.06,2.25,0.33),(0.24,0.03,0.03),'rubber','rrot')
box('rw_base',(2.06,0.55,0.0),(0.24,0.08,0.06),'rubber','rrot')
group('plant',(1.85,2.65,0)); cyl('pl_pot',(1.85,2.67,0.13),0.09,0.26,'cream','plant'); ball('pl_l',(1.85,2.67,0.4),0.15,'plant','plant')
# wall art (after only): pennant + poster over the platform, clock on the north wall
group('art',(0.02,1.8,1.6))
box('ar_f0',(0.012,1.2,1.35),(0.025,0.55,0.7),'birch','art'); box('ar_p0',(0.037,1.25,1.40),(0.006,0.45,0.6),'forest','art'); box('ar_q0',(0.043,1.33,1.55),(0.004,0.29,0.3),'mustard','art')
box('ar_pen',(0.02,1.95,1.55),(0.012,0.6,0.22),'brick','art'); box('ar_pen2',(0.03,2.0,1.63),(0.004,0.4,0.06),'cream','art')
group('clock',(0.6,L-0.03,1.85)); cyl('ck_b',(0.6,L-0.03,1.85),0.15,0.03,'char','clock'); cyl('ck_f',(0.6,L-0.05,1.85),0.125,0.012,'white','clock')
for o in ('ck_b','ck_f'): OB[o].rotation_euler=(math.radians(90),0,0)
box('ck_h',(0.595,L-0.06,1.85),(0.01,0.004,0.09),'char','clock'); box('ck_m',(0.6,L-0.06,1.845),(0.08,0.004,0.01),'brick','clock')
box('wreath_g',(0.38,0.0,1.5),(0.3,0.03,0.3),'forest','door') if False else None
# people: son with a duffel in the doorway (hook), mom stretching on the mat (DAY), son sitting on the rolled-out bed (NIGHT)
group('son',(0.5,-0.38,0)); person('sn',(0.5,-0.38,0),1.74,'brick','son')
DUF=group('duf',(0.72,-0.30,0.75)); par(DUF,'son'); box('df_b',(0.62,-0.42,0.62),(0.22,0.5,0.24),'forest','duf'); box('df_s',(0.62,-0.2,0.86),(0.22,0.03,0.02),'char','duf')
group('mom',(0.5,1.75,0.48)); person('mm',(0.5,1.75,0.48),1.6,'mustard','mom',hair='hairm',bun=True,arms_up=True)
sitter('sbed',(1.72,1.55,0.36),'brick','E',1.05)
group('duf2',(1.55,0.55,0)); box('df2_b',(1.3,0.42,0.0),(0.5,0.25,0.24),'forest','duf2')
# ---------- BEFORE: the room became a gym (treadmill, rower, weight bench, dumbbell rack, exercise ball) + his boxes ----------
group('m_tread',(0.5,1.6,0)); box('mT_deck',(0.1,0.95,0.0),(0.8,1.3,0.2),'char','m_tread'); box('mT_belt',(0.2,1.0,0.2),(0.6,1.2,0.01),'rubber','m_tread')
for k,x in enumerate((0.12,0.84)): box(f'mT_up{k}',(x,2.15,0.2),(0.04,0.06,1.05),'steel','m_tread')
box('mT_con',(0.1,2.1,1.2),(0.8,0.16,0.12),'steel','m_tread'); box('mT_scr',(0.35,2.12,1.25),(0.3,0.02,0.07),'ballc','m_tread')
group('m_rower',(1.1,2.55,0)); box('mR_rail',(0.15,2.48,0.06),(2.0,0.12,0.07),'metal','m_rower'); box('mR_seat',(0.9,2.42,0.13),(0.32,0.24,0.07),'char','m_rower')
cyl('mR_fly',(2.05,2.54,0.25),0.2,0.12,'brick','m_rower'); OB['mR_fly'].rotation_euler=(math.radians(90),0,0)
group('m_bench',(1.45,1.55,0)); box('mB_pad',(1.2,1.0,0.36),(0.3,1.1,0.09),'brick','m_bench')
for k,y in enumerate((1.05,1.95)): box(f'mB_leg{k}',(1.22,y,0.0),(0.26,0.06,0.36),'char','m_bench')
group('m_rack',(2.2,1.25,0)); box('mK_b',(2.02,0.82,0.0),(0.36,0.86,0.06),'char','m_rack')
for k,z in enumerate((0.3,0.6)): box(f'mK_t{k}',(2.04+0.06*k,0.82,z),(0.3-0.06*k,0.86,0.03),'steel','m_rack')
for k,x in enumerate((0.18,0.36,0.54,0.72)):
    dumbbell(f'mKa{k}',(2.17,0.82+x,0.38),'x',['brick','mustard','steel','forest'][k],'m_rack',0.24,0.045)
    dumbbell(f'mKb{k}',(2.2,0.82+x,0.68),'x',['steel','forest','brick','mustard'][k],'m_rack',0.2,0.04)
group('m_boxes',(2.05,0.3,0))
for k,(z,c) in enumerate([(0.0,'card'),(0.36,'card'),(0.66,'cream')]): box(f'mX{k}',(1.8+k*0.02,0.06,z),(0.52-k*0.05,0.48-k*0.06,0.34 if k<2 else 0.24),c,'m_boxes')
box('mX_tape',(1.8,0.28,0.34),(0.52,0.04,0.003),'white','m_boxes'); box('mX_lbl',(1.86,0.055,0.12),(0.18,0.004,0.1),'white','m_boxes')
group('m_ball',(1.6,1.1,0.3)); BALL=ball('mBall',(1.6,1.1,0.3),0.3,'ballc','m_ball',sub=3)
group('m_db',(1.35,1.45,0.48)); DBH=group('dbh',(1.35,1.45,0.48)); par(DBH,'m_db'); dumbbell('mDB',(1.35,1.45,0.48),'y','brick','dbh',0.3,0.06)
group('m_mats',(0.98,0.3,0)); cyl('mM_r1',(0.98,0.35,0.08),0.08,0.6,'forest','m_mats'); cyl('mM_r2',(1.15,0.35,0.08),0.08,0.6,'mustard','m_mats')
for o in ('mM_r1','mM_r2'): OB[o].rotation_euler=(0,math.radians(90),math.radians(90))
# ---------- baked shading (Workbench FLAT + vertex colours) ----------
LIGHTS=[((-0.4,-0.5,0.77),0.50),((0.5,-0.7,0.5),0.30),((-0.9,0.1,0.3),0.35),((0.1,0.9,0.3),0.22),((0.9,0.0,0.3),0.28)]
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

# ---------- timeline (EP-09: 26 s build + 3 s ending; motion from frame 1: ball bounces, dumbbell rolls, duffel drops) ----------
def clamp(x): return max(0.0,min(1.0,x))
def sm(x): x=clamp(x); return x*x*(3-2*x)
def back(x,s=1.9):
    x=clamp(x)-1; return 1+(s+1)*x**3+s*x*x
def u(f,a,b): return clamp((f-a)/float(b-a))
def pulse(f,a,b,c,d): return sm(u(f,a,b))*(1-sm(u(f,c,d)))
ST={}
for i,n in enumerate(['m_mats','m_ball','m_db','m_boxes','m_rack','m_bench','m_rower','m_tread']): ST[n]=(78+i*2,None,'x')
ST.update({'son':(90,1,'stay'),
 'plat':(None,100,'drop'),'trun':(None,100,'drop'),'mat':(None,128,'pop'),
 'peg':(None,258,'drop'),'dbs':(None,280,'pop'),'kb':(None,294,'pop'),'art':(None,212,'pop'),
 'desk':(None,346,'drop'),'lap':(None,384,'win',412),'tree':(None,516,'pop'),
 'rower':(None,436,'drop'),'plant':(None,470,'pop'),'clock':(None,300,'pop'),
 'mom':(None,560,'win',640),
 'sbed':(None,652,'win',704),'duf2':(None,656,'win',706)})
ENT=17
def gstate(name,f):
    ex,en,kind=ST[name][:3]; Z=Vector((0,0,0)); O=Vector((1,1,1))
    if en is None:
        if f<ex: return Z,O
        t=u(f,ex,ex+14); e=t*t
        if t>=1: return Z,Vector((0,0,0))
        return Vector((0,0,3.0*e)),O*(1-0.85*e)
    if kind=='stay':
        if f<ex: return Z,O
        s=1-sm(u(f,ex,ex+8)); return Z,O*max(0.0,s)
    if f<en: return Z,Vector((0,0,0))
    t=u(f,en,en+ENT)
    if kind=='win':
        end=ST[name][3]; s=max(0.001,back(u(f,en,en+12),2.4))*(1-sm(u(f,end,end+8)))
        return Z,(Vector((s,s,s)) if s>0.002 else Vector((0,0,0)))
    if kind=='drop':
        e=1-back(t,1.4); sq=1+0.10*math.sin(clamp((t-0.72)/0.28)*math.pi) if t>0.72 else 1
        return Vector((0,0,2.8*max(e,0))),Vector((sq,sq,(1/sq)**2 if sq!=1 else 1))*min(1,t*6)
    if kind=='pop':
        s=max(0.001,back(u(f,en,en+12),2.4)); return Z,Vector((s,s,s))
# hook: exercise ball bounces toward the doorway (3 bounces), the dumbbell rolls off the bench and drops, the duffel drops from his hand
def ballpos(f):
    t=u(f,1,46); x=1.6-0.85*sm(t); y=1.1-0.55*sm(t)
    hops=[(1,13,0.55),(13,24,0.30),(24,33,0.14),(33,40,0.05)]; z=0.0
    for a,b,h in hops:
        if a<=f<b: q=(f-a)/float(b-a); z=4*h*q*(1-q)
    return Vector((x-1.6,y-1.1,z)), -sm(t)*5.0
def dbpos(f):   # rolls +x off the bench edge (x 1.5) by frame 9, falls to the floor by frame 15, rolls a bit
    if f<=9: return Vector((0.17*u(f,1,9),0,0)), u(f,1,9)*2.2
    if f<=15: q=u(f,9,15); return Vector((0.17+0.10*q,0,-0.42*q*q)), 2.2+q*1.6
    q=sm(u(f,15,32)); return Vector((0.27+0.22*q,0,-0.42)), 3.8+q*3.0
def dufz(f): q=u(f,5,11); return -0.62*q*q if f<=11 else -0.62+0.03*math.sin(u(f,11,17)*math.pi)
def trunx(f): return 0.93*(pulse(f,198,214,232,248)+pulse(f,646,660,740,760)) if f<646 else 0.93*sm(u(f,646,660))*(1-sm(u(f,706,720)))
def leafang(f): return math.radians(90)*(1-pulse(f,364,378,414,428))
def rowang(f): return -math.radians(90)*sm(u(f,462,482))
def camA(az,el,dist,tgt,lens):
    a,e=math.radians(az),math.radians(el); t=Vector(tgt); return (tuple(t+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*dist),tgt,lens)
def mix(p,q,t): return (tuple(Vector(p[0]).lerp(Vector(q[0]),t)),tuple(Vector(p[1]).lerp(Vector(q[1]),t)),p[2]+(q[2]-p[2])*t)
HK0=((2.3,2.7,2.3),(0.75,0.35,0.7),15); HKa=((2.05,2.35,2.05),(0.75,0.35,0.65),18); HKb=((1.95,2.2,1.95),(0.8,0.4,0.6),19)
S1a=((2.25,0.35,1.75),(0.45,1.85,0.3),19); S1b=((2.2,0.55,1.65),(0.45,1.85,0.3),20)
S2a=((2.25,0.3,1.35),(0.9,1.8,0.2),21); S2b=((2.2,0.45,1.3),(0.95,1.8,0.2),21)
S3a=((1.35,2.55,1.55),(1.7,0.02,1.15),21); S3b=((1.5,2.4,1.5),(1.7,0.02,1.15),21)
S4a=((0.45,1.0,1.6),(2.3,1.7,0.9),21); S4b=((0.55,1.2,1.55),(2.3,1.7,0.9),21)
S5a=((0.55,0.6,1.7),(2.15,2.2,0.9),22); S5b=((0.6,0.8,1.65),(2.15,2.3,1.0),22)
S6a=camA(150,55,6.0,(1.2,1.4,0.5),30); S6b=camA(140,61,5.8,(1.2,1.4,0.5),30)
F1=((2.2,0.55,1.75),(0.5,1.8,0.85),20); F2=((2.1,0.75,1.7),(0.5,1.8,0.85),20)
D1=((2.25,0.35,1.75),(1.3,1.8,0.35),21); D2=((2.2,0.5,1.65),(1.3,1.75,0.35),21)
TOP=camA(8,78,6.6,(1.2,1.4,0.3),35); TOPb=camA(0,83,6.9,(1.2,1.4,0.3),35)
def cam_at(f):
    if os.environ.get('CAMT'): return eval(os.environ['CAMT'])
    if f<=30: return mix(HK0,HKa,u(f,1,30)*0.85+0.15*sm(u(f,1,30)))
    if f<=97: return mix(HKa,HKb,sm(u(f,31,97)))
    if f<=175: return mix(S1a,S1b,sm(u(f,98,175)))
    if f<=255: return mix(S2a,S2b,sm(u(f,176,255)))
    if f<=343: return mix(S3a,S3b,sm(u(f,256,343)))
    if f<=433: return mix(S4a,S4b,sm(u(f,344,433)))
    if f<=505: return mix(S5a,S5b,sm(u(f,434,505)))
    if f<=553: return mix(S6a,S6b,sm(u(f,506,553)))
    if f<=643: return mix(F1,F2,sm(u(f,554,643)))
    if f<=705: return mix(D1,D2,sm(u(f,644,705)))
    return mix(TOP,TOPb,sm(u(f,706,NF)))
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
SKIP=('leaf','rrot','dbh','duf')
KIDS={}
for ob in OB.values():
    q=ob
    while q.parent is not None and not q.parent.name.startswith('G_'): q=q.parent
    if q.parent is not None: KIDS.setdefault(q.parent.name[2:],[]).append(ob)
def apply(f):
    for n,e in GR.items():
        if n in SKIP or n not in ST: continue
        off,s=gstate(n,f); e.location=GB[n]+off; e.scale=s
    bo,br=ballpos(f); GR['m_ball'].location=GR['m_ball'].location+bo; BALL.rotation_euler=(br*0.6,br,0)
    do,dr=dbpos(f); GR['m_db'].location=GR['m_db'].location+do; DBH.rotation_euler=(0,dr,0)
    DUF.location=GB['duf']+Vector((0,0,dufz(f)))
    GR['trun'].location=GR['trun'].location+Vector((trunx(f),0,0))
    LEAF.rotation_euler=(0,leafang(f),0)
    ROT.rotation_euler=(rowang(f),0,0)
    for n,e in GR.items():   # zero-scale groups: hide their meshes
        z=e.scale.length<1e-4 or (e.parent is not None and e.parent.scale.length<1e-4)
        for ob in KIDS.get(n,()): ob.hide_render=z
    for k in (0,1): OB[f'lf_leg{k}'].hide_render=OB[f'lf_leg{k}'].hide_render or leafang(f)>math.radians(12)   # folded: legs tuck away
    p,t,l=cam_at(f); cam.location=p; cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cd.lens=l
    h=hidden(f)
    for n in HN: OB[n].hide_render=(n in h)
# ---------- render settings ----------
sc.render.engine='BLENDER_WORKBENCH'; sc.render.fps=FPS; sc.frame_start=1; sc.frame_end=NF
sh=sc.display.shading; sh.light='FLAT'; sh.color_type='VERTEX'; sh.show_shadows=bool(os.environ.get('SHADOWS'))
sh.shadow_intensity=0.33; sh.show_cavity=True; sh.cavity_type='BOTH'; sh.cavity_ridge_factor=0.6; sh.cavity_valley_factor=1.0; sh.curvature_ridge_factor=0.8; sh.curvature_valley_factor=1.0
sh.show_object_outline=False; sh.show_specular_highlight=True
sc.display.light_direction=(-0.35,0.45,0.82); sc.display.shadow_focus=0.25; sc.display.render_aa='8'
w=bpy.data.worlds.new('w'); w.color=lin('#1E2E28')[:3]; sc.world=w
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
