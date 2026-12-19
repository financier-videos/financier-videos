# Interiors EP-10 (a teen got a drum kit for Christmas; his room is 70 sq ft: daybed with drawers on the west wall, the kit on a carpeted
# riser in the window corner, foam panels on three walls, guitars hang on the south wall, the closet loses its doors and becomes a desk).
# Blender 5.3 Workbench. Opening motion: the crash cymbal wobbles, his drumsticks fly up and fall, the gift box lid pops off.
# Usage: python build_ep10.py [test f1,f2,.. | still F out.jpg | frames A B dir] [scale%]   (work dir: env EP10W)
import bpy, bmesh, sys, math, os
from mathutils import Vector, Matrix
FPS=30; NF=780
args=sys.argv[1:]
WORK=os.environ.get('EP10W','/tmp/ep10')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return [x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in c]+[1]
MAT={}
def mat(name,hexc,rough=0.6,metal=0.0):
    m=bpy.data.materials.new(name); m.diffuse_color=lin(hexc); m.roughness=rough; m.metallic=metal; MAT[name]=m; return m
# EP-10 palette: plum / teal / tangerine / sand, maple wood, charcoal; background midnight navy
mat('wall','#EEF0F3',0.9); mat('birch','#E8C99A',0.55); mat('white','#FAFAF7',0.45)
mat('plum','#5B3A6E',0.8); mat('teal','#2A9D8F',0.8); mat('tang','#F28C38',0.8); mat('sand','#F4E3C1',0.9); mat('steel','#5C6B7A',0.5)
mat('char','#2A2D31',0.4); mat('linen','#F5F1E8',0.95); mat('glass','#BFDDE6',0.15); mat('metal','#C9CCD1',0.3,0.8); mat('rubber','#3A3F45',0.7)
mat('card','#C49A6C',0.9); mat('oldwood','#8A6E58',0.55); mat('plant','#3F7F4A',0.9); mat('pants','#3E4656',0.8); mat('skin','#D2A688',0.8)
mat('hairb','#3B2A20',0.8); mat('denim','#4F6E92',0.8); mat('brass','#D8B45A',0.35,0.6); mat('led','#FFE7B0',1.0); mat('red','#C8443C',0.8); mat('forest','#2E5E4E',0.8)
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
def _unused(name,c,axis,m,parent,L=0.30,r=0.055):   # bar + 2 hex-ish weights; axis 'x' or 'y'
    x,y,z=c; rot=(0,math.radians(90),0) if axis=='x' else (math.radians(90),0,0)
    b=cyl(name+'_bar',c,0.014,L,'metal',parent); b.rotation_euler=rot
    for k,s in enumerate((-1,1)):
        p=(x+s*L*0.38,y,z) if axis=='x' else (x,y+s*L*0.38,z)
        w=cyl(f'{name}_w{k}',p,r,0.07,m,parent,seg=8); w.rotation_euler=rot
def kit(p,ox,oy,oz,g,crash_g=None,stick_g=None):
    """compact drum kit; (ox,oy) = kick drum centre, drummer sits north of it facing south (toward the door / camera)."""
    k=cyl(p+'_kick',(ox,oy,oz+0.25),0.25,0.38,'tang',g,seg=24); k.rotation_euler=(math.radians(90),0,0)
    h=cyl(p+'_kh',(ox,oy-0.195,oz+0.25),0.235,0.012,'sand',g,seg=24); h.rotation_euler=(math.radians(90),0,0)
    cyl(p+'_rt',(ox,oy+0.02,oz+0.62),0.14,0.15,'tang',g,seg=18); cyl(p+'_rts',(ox,oy+0.02,oz+0.52),0.012,0.12,'metal',g)
    cyl(p+'_sn',(ox-0.36,oy+0.12,oz+0.58),0.17,0.13,'sand',g,seg=18); cyl(p+'_snb',(ox-0.36,oy+0.12,oz+0.575),0.172,0.03,'metal',g,seg=18)
    cyl(p+'_sns',(ox-0.36,oy+0.12,oz+0.25),0.012,0.5,'metal',g)
    cyl(p+'_ft',(ox+0.38,oy+0.15,oz+0.27),0.19,0.4,'tang',g,seg=18); cyl(p+'_ftt',(ox+0.38,oy+0.15,oz+0.475),0.185,0.012,'sand',g,seg=18)
    cyl(p+'_hhs',(ox-0.6,oy+0.3,oz+0.45),0.012,0.9,'metal',g); cyl(p+'_hh1',(ox-0.6,oy+0.3,oz+0.9),0.17,0.012,'brass',g,seg=20); cyl(p+'_hh2',(ox-0.6,oy+0.3,oz+0.93),0.17,0.012,'brass',g,seg=20)
    cyl(p+'_crs',(ox+0.5,oy+0.42,oz+0.62),0.012,1.24,'metal',g)
    cg=crash_g or g
    cyl(p+'_cr',(ox+0.5,oy+0.42,oz+1.26),0.23,0.012,'brass',cg,seg=24); cyl(p+'_crb',(ox+0.5,oy+0.42,oz+1.272),0.04,0.02,'brass',cg)
    cyl(p+'_stl',(ox,oy+0.42,oz+0.48),0.16,0.06,'char',g,seg=16); cyl(p+'_stll',(ox,oy+0.42,oz+0.23),0.025,0.46,'metal',g)
    sg=stick_g or g
    for j,dx in enumerate((-0.05,0.05)):
        s=box(f'{p}_stk{j}',(ox-0.36+dx,oy-0.05,oz+0.655),(0.016,0.4,0.016),'birch',sg)
def guitar(p,cx,y,zc,m,g):
    for nm,dz,r in (('lo',0.0,0.18),('hi',0.22,0.14)):
        b=cyl(f'{p}_{nm}',(cx,y,zc+dz),r,0.08,m,g,seg=20); b.rotation_euler=(math.radians(90),0,0)
    hole=cyl(f'{p}_hole',(cx,y+0.042,zc+0.12),0.05,0.005,'char',g,seg=14); hole.rotation_euler=(math.radians(90),0,0)
    box(f'{p}_neck',(cx-0.025,y-0.01,zc+0.3),(0.05,0.025,0.5),'oldwood',g); box(f'{p}_head',(cx-0.04,y-0.012,zc+0.8),(0.08,0.03,0.14),'char',g)
    box(f'{p}_hook',(cx-0.03,y-0.06,zc+0.86),(0.06,0.06,0.03),'metal',g)
# ---------- shell (EP-10: 2.3 x 2.85 x 2.5 m = 6.555 m2 = 70.6 sq ft) ----------
W,L,H=2.3,2.85,2.5; T=0.1
box('floor',(-T,-T,-0.12),(W+2*T,L+2*T,0.12),'birch')
mat('flA','#E0C79D',0.5); mat('flB','#CDB287',0.5); mat('base','#3A3550',0.6)
for i in range(12): box(f'plank{i}',(i*W/12+0.002,0,0.0),(W/12-0.004,L,0.003),'flA' if i%2 else 'flB')   # planks run north-south, narrow
box('wallW',(-T,-T,0),(T,L+2*T,H),'wall'); box('wallE',(W,-T,0),(T,L+2*T,H),'wall')
box('wallN_a',(-T,L,0),(1.0+T,T,H),'wall'); box('wallN_b',(1.8,L,0),(W-1.8+T,T,H),'wall'); box('wallN_c',(0.98,L,0),(0.84,T,0.9),'wall'); box('wallN_d',(0.98,L,2.1),(0.84,T,0.4),'wall')
box('win_glass',(1.0,L+0.04,0.9),(0.8,0.02,1.2),'glass')
for n,(p,s) in {'l':((1.0,L+0.02,0.9),(0.04,0.06,1.2)),'r':((1.76,L+0.02,0.9),(0.04,0.06,1.2)),'t':((1.0,L+0.02,2.06),(0.8,0.06,0.04)),'b':((1.0,L+0.02,0.9),(0.8,0.06,0.04))}.items(): box('win_f'+n,p,s,'white')
box('wallS_a',(-T,-T,0),(0.1+T,T,H),'wall'); box('wallS_b',(0.9,-T,0),(W-0.9+T,T,H),'wall'); box('wallS_c',(0.08,-T,2.04),(0.84,T,0.46),'wall')
box('ceil',(-T,-T,H),(W+2*T,L+2*T,0.08),'wall'); OB['ceil'].display.show_shadows=False
box('hall',(-0.4,-1.6,-0.005),(1.8,1.5,0.005),'sand'); box('hallW',(-0.4,-1.4,0),(1.8,0.08,2.4),'teal')
group('door',(0.1,0.0,0)); DOOR=box('dr_leaf',(0.1,-0.04,0.0),(0.8,0.04,2.03),'white','door',origin=(0.1,-0.02,0)); box('dr_knob',(0.82,0.0,0.95),(0.05,0.05,0.05),'metal',DOOR)
DOOR.rotation_euler=(0,0,math.radians(82))
BS={'S':[((0.9,0,0),(1.4,0.015,0.09))],'N':[((0,L-0.015,0),(W,0.015,0.09))],'W':[((0,0.9,0),(0.015,L-0.9,0.09))],'E':[((W-0.015,0,0),(0.015,L,0.09))]}
BSN={k:[] for k in BS}
for k,lst in BS.items():
    for i,(p0,sz) in enumerate(lst): box(f'bs_{k}{i}',p0,sz,'base'); BSN[k].append(f'bs_{k}{i}')
# closet (built in, always there): east wall y 0.75-1.75, depth 0.6; side panels + top; interior back = east wall
box('cl_s1',(1.7,0.72,0),(0.6,0.03,2.2),'white'); box('cl_s2',(1.7,1.75,0),(0.6,0.03,2.2),'white'); box('cl_top',(1.7,0.72,2.17),(0.6,1.06,0.33),'white')
box('cl_back',(2.28,0.75,0),(0.02,1.0,2.17),'sand')
SOUTH=['wallS_a','wallS_b','wallS_c','hallW']+BSN['S']; EAST=['wallE','cl_back']+BSN['E']; NORTH=['wallN_a','wallN_b','wallN_c','wallN_d','win_glass','win_fl','win_fr','win_ft','win_fb']+BSN['N']; WEST=['wallW']+BSN['W']

# ---------- AFTER ----------
# 1 daybed on the west wall: x 0-0.94, y 0.9-2.85; 2 drawers slide out east (0.42 m)
group('bed',(0.47,1.87,0))
box('bd_base',(0.0,0.9,0.0),(0.94,1.95,0.31),'birch','bed'); box('bd_mat',(0.03,0.93,0.31),(0.88,1.89,0.16),'linen','bed')
box('bd_back',(0.0,0.9,0.31),(0.06,1.95,0.5),'plum','bed'); box('bd_e1',(0.0,0.9,0.31),(0.94,0.06,0.34),'plum','bed'); box('bd_e2',(0.0,2.79,0.31),(0.94,0.06,0.34),'plum','bed')
box('bd_bl',(0.06,0.96,0.47),(0.85,1.15,0.02),'teal','bed'); box('bd_bl2',(0.06,1.9,0.475),(0.85,0.08,0.02),'sand','bed')
DRW=group('drw',(0.72,1.87,0.15)); par(DRW,'bed')
for k,y in enumerate((0.97,1.9)):
    box(f'dw_b{k}',(0.52,y,0.04),(0.42,0.86,0.22),'sand','drw'); box(f'dw_f{k}',(0.94,y-0.01,0.03),(0.03,0.88,0.25),'tang','drw'); box(f'dw_h{k}',(0.97,y+0.33,0.13),(0.025,0.2,0.04),'metal','drw')
    box(f'dw_c{k}',(0.56,y+0.06,0.26),(0.34,0.74,0.04),['teal','plum'][k],'drw')
group('cush',(0.15,1.87,0.55))
for k,(y,m) in enumerate(((1.05,'tang'),(1.55,'sand'),(2.05,'teal'),(2.5,'tang'))): box(f'cu_{k}',(0.06,y,0.47),(0.16,0.4,0.36),m,'cush')
# 2 carpeted riser in the window corner: x 1.15-2.3, y 1.95-2.85, h 0.2; the kit sits on it
group('riser',(1.72,2.4,0)); box('rs_b',(1.15,1.95,0.0),(1.15,0.9,0.2),'char','riser'); box('rs_c',(1.17,1.97,0.2),(1.11,0.86,0.015),'plum','riser'); box('rs_e',(1.15,1.94,0.16),(1.15,0.02,0.04),'teal','riser')
group('kit',(1.72,2.2,0.21)); CR=group('crash',(1.72+0.5,2.15+0.42,0.215+1.26)); par(CR,'kit')
kit('k',1.66,2.14,0.215,'kit',CR)
# 3 foam panels: west wall above the daybed, north wall around the window, east wall over the riser
def panels(g,wall,cells):
    for i,(a,z,m) in enumerate(cells):
        if wall=='W': box(f'{g}_{i}',(0.0,a,z),(0.045,0.3,0.3),m,g)
        elif wall=='N': box(f'{g}_{i}',(a,L-0.045,z),(0.3,0.045,0.3),m,g)
        else: box(f'{g}_{i}',(W-0.045,a,z),(0.045,0.3,0.3),m,g)
PM=['plum','teal','tang','teal','plum','tang']
group('pnA',(0.02,1.9,1.4)); panels('pnA','W',[(1.1+0.34*i,1.05+0.34*j,PM[(i+j)%6]) for i in range(5) for j in range(2)])
group('pnB',(0.6,L-0.02,1.5)); panels('pnB','N',[(0.15+0.34*i,1.0+0.34*j,PM[(i+2*j+1)%6]) for i in range(2) for j in range(3)]+[(1.9,1.0+0.34*j,PM[(j+3)%6]) for j in range(3)])
group('pnC',(W-0.02,2.4,1.5)); panels('pnC','E',[(1.95+0.32*i,1.2+0.34*j,PM[(i+j+2)%6]) for i in range(2) for j in range(2)])
# 4 guitars on the south wall (east of the door) + small amp below
group('gtr',(1.6,0.06,1.3)); guitar('g1',1.3,0.07,1.0,'tang','gtr'); guitar('g2',1.62,0.07,1.05,'teal','gtr')
group('amp',(1.2,0.17,0.2)); box('am_b',(1.02,0.03,0.0),(0.42,0.28,0.38),'char','amp'); box('am_g',(1.05,0.305,0.05),(0.36,0.008,0.24),'sand','amp'); box('am_k',(1.08,0.305,0.31),(0.3,0.008,0.04),'brass','amp')
# 5 closet without doors = desk: top, 2 shelves, rod with 3 shirts, lamp, laptop, chair tucked in
group('desk',(2.0,1.24,0.9))
box('ds_top',(1.72,0.75,0.74),(0.56,1.0,0.035),'birch','desk'); box('ds_sh1',(1.95,0.75,1.32),(0.33,1.0,0.025),'birch','desk'); box('ds_sh2',(1.95,0.75,1.62),(0.33,1.0,0.025),'birch','desk')
for k,(y,m,h) in enumerate(((0.8,'plum',0.22),(0.86,'teal',0.2),(0.92,'tang',0.24),(0.98,'sand',0.18))): box(f'ds_bk{k}',(2.05,y,1.345),(0.2,0.05,h),m,'desk')
cyl('ds_rod',(2.0,1.25,1.98),0.012,0.96,'metal','desk'); OB['ds_rod'].rotation_euler=(math.radians(90),0,0)
for k,(y,m) in enumerate(((0.95,'teal'),(1.15,'plum'),(1.35,'denim'))): box(f'ds_sh{k}x',(1.85,y,1.7),(0.36,0.06,0.26),m,'desk')
group('lap',(1.95,1.2,0.76)); box('lp_b',(1.8,1.05,0.775),(0.3,0.36,0.02),'steel','lap'); box('lp_s',(2.08,1.05,0.795),(0.02,0.36,0.24),'char','lap')
cyl('lp_lamp',(2.15,1.6,0.92),0.06,0.3,'tang','lap',r2=0.03)
group('chair',(1.69,1.25,0)); box('ch_s',(1.5,1.05,0.42),(0.38,0.4,0.05),'teal','chair'); cyl('ch_p',(1.69,1.25,0.21),0.025,0.42,'metal','chair'); cyl('ch_f',(1.69,1.25,0.02),0.18,0.03,'char','chair',seg=5)
group('tree',(2.1,1.6,1.645)); cyl('tre_c',(2.1,1.6,1.8),0.09,0.28,'forest','tree',seg=10,r2=0.0); cyl('tre_p',(2.1,1.6,1.66),0.04,0.04,'red','tree'); ball('tre_s',(2.1,1.6,1.95),0.022,'brass','tree',sub=1)
# people: DAY = he plays on the riser; NIGHT = asleep on the daybed
group('teen',(1.66,2.56,0.0)); TS=group('tstk',(1.3,2.12,0.75)); par(TS,'teen')
sitter('tn',(1.66,2.56,0.72),'teal','S',1.0); par(GR['tn'],'teen')
for j,dx in enumerate((-0.08,0.08)): box(f'tst{j}',(1.3+dx,1.95,0.74),(0.016,0.4,0.016),'birch','tstk')
group('sleep',(0.47,1.9,0.5)); box('sl_bump',(0.08,1.05,0.47),(0.78,1.4,0.13),'teal','sleep'); ball('sl_h',(0.45,2.55,0.6),0.1,'skin','sleep'); ball('sl_hr',(0.45,2.6,0.63),0.095,'hairb','sleep'); box('sl_pil',(0.15,2.42,0.47),(0.6,0.34,0.08),'white','sleep')
# ---------- BEFORE: the new kit stands in the middle, bed under the window, dresser, closet doors, gift box, guitar case, laundry ----------
group('m_kit',(1.06,1.15,0)); MCR=group('mcrash',(1.06+0.5,1.15+0.42,1.26)); par(MCR,'m_kit'); MST=group('mstk',(0.7,1.12,0.66)); par(MST,'m_kit')
kit('mk',1.06,1.15,0.0,'m_kit',MCR,MST)
group('teen0',(1.06,1.57,0)); sitter('t0',(1.06,1.57,0.51),'teal','S',1.0); par(GR['t0'],'teen0')
group('m_bed',(1.07,2.37,0)); box('mB_f',(0.1,1.9,0.0),(1.95,0.95,0.3),'oldwood','m_bed'); box('mB_m',(0.12,1.92,0.3),(1.91,0.91,0.18),'linen','m_bed')
box('mB_bl',(0.55,1.95,0.48),(1.0,0.86,0.06),'plum','m_bed'); box('mB_p',(0.15,2.2,0.48),(0.32,0.55,0.1),'white','m_bed'); box('mB_hb',(0.08,1.9,0.0),(0.04,0.95,0.85),'oldwood','m_bed')
group('m_amp',(1.8,2.35,0.48)); box('mA_b',(1.6,2.2,0.48),(0.42,0.28,0.38),'char','m_amp'); box('mA_g',(1.63,2.195,0.53),(0.36,0.008,0.24),'sand','m_amp')
group('m_dres',(0.25,1.35,0)); box('mD_b',(0.0,0.95,0.0),(0.5,0.8,1.0),'oldwood','m_dres')
for k in range(3): box(f'mD_d{k}',(0.5,0.98,0.08+0.31*k),(0.02,0.74,0.26),'card','m_dres')
box('mD_sock',(0.45,1.2,0.62),(0.12,0.3,0.06),'tang','m_dres'); cyl('mD_lamp',(0.25,1.55,1.15),0.07,0.3,'sand','m_dres',r2=0.04)
group('m_cdoor',(1.7,1.25,1.05))
for k in range(4): box(f'mC_d{k}',(1.68,0.76+0.245*k,0.0),(0.03,0.24,2.12),'sand','m_cdoor')
box('mC_sl',(1.66,0.9,0.95),(0.03,0.12,0.5),'denim','m_cdoor'); box('mC_sl2',(1.66,1.45,0.3),(0.03,0.2,0.18),'plum','m_cdoor')
group('m_gift',(1.9,0.33,0)); box('mG_b',(1.65,0.1,0.0),(0.52,0.48,0.42),'tang','m_gift'); box('mG_r1',(1.89,0.09,0.0),(0.05,0.5,0.425),'teal','m_gift'); box('mG_r2',(1.64,0.31,0.0),(0.54,0.05,0.425),'teal','m_gift')
LID=group('mlid',(1.91,0.34,0.44)); par(LID,'m_gift'); box('mG_l',(1.62,0.07,0.42),(0.58,0.54,0.08),'tang','mlid'); box('mG_lr',(1.89,0.06,0.42),(0.05,0.56,0.085),'teal','mlid')
group('m_case',(0.85,0.32,0.06)); box('mK_b',(0.32,0.17,0.0),(1.05,0.34,0.13),'char','m_case'); box('mK_h',(0.75,0.13,0.05),(0.2,0.04,0.04),'metal','m_case')
group('m_laun',(0.7,0.75,0)); ball('mL_1',(0.65,0.72,0.06),0.12,'denim','m_laun'); ball('mL_2',(0.78,0.82,0.05),0.1,'plum','m_laun'); ball('mL_3',(0.7,0.62,0.04),0.08,'sand','m_laun')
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
# ---------- timeline (26 s build + 3 s ending; motion from frame 1: crash cymbal wobbles, sticks fly, gift lid pops) ----------
def clamp(x): return max(0.0,min(1.0,x))
def sm(x): x=clamp(x); return x*x*(3-2*x)
def back(x,s=1.9):
    x=clamp(x)-1; return 1+(s+1)*x**3+s*x*x
def u(f,a,b): return clamp((f-a)/float(b-a))
def pulse(f,a,b,c,d): return sm(u(f,a,b))*(1-sm(u(f,c,d)))
ST={}
for i,n in enumerate(['m_laun','m_case','m_gift','m_amp','m_dres','m_cdoor','m_bed','m_kit']): ST[n]=(78+i*2,None,'x')
ST.update({'teen0':(88,1,'stay'),
 'bed':(None,100,'drop'),'cush':(None,124,'pop'),
 'riser':(None,168,'drop'),'kit':(None,184,'drop'),
 'pnA':(None,262,'pop'),'pnB':(None,280,'pop'),'pnC':(None,298,'pop'),
 'gtr':(None,350,'drop'),'amp':(None,384,'pop'),
 'desk':(None,440,'drop'),'lap':(None,470,'pop'),'chair':(None,482,'pop'),'tree':(None,516,'pop'),
 'teen':(None,560,'win',640),'sleep':(None,652,'win',704)})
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
def wob(f,a,amp=16.0,dec=0.06,fq=0.55):   # cymbal wobble after a hit at frame a
    if f<a: return 0.0
    return math.radians(amp)*math.exp(-(f-a)*dec)*math.sin((f-a)*fq)
def mstick(f):   # sticks fly up off the snare, spin, land on the floor (frames 1-22)
    if f<=22: q=u(f,1,22); return Vector((0.25*q,-0.35*q,0.95*4*q*(1-q)-0.64*q)), q*11.0
    return Vector((0.25,-0.35,-0.64)), 11.0
def lidz(f):
    q=u(f,1,14); return Vector((0.1*q,-0.12*q,0.55*4*q*(1-q)-0.4*q*q)), math.radians(24)*q
def drwx(f): return 0.42*pulse(f,138,152,164,178)
def stkang(f): return math.radians(18)*math.sin(f*0.9) if 560<=f<=640 else 0.0
def camA(az,el,dist,tgt,lens):
    a,e=math.radians(az),math.radians(el); t=Vector(tgt); return (tuple(t+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*dist),tgt,lens)
def mix(p,q,t): return (tuple(Vector(p[0]).lerp(Vector(q[0]),t)),tuple(Vector(p[1]).lerp(Vector(q[1]),t)),p[2]+(q[2]-p[2])*t)
HK0=((0.22,0.14,2.25),(1.3,1.5,0.6),15); HKa=((0.35,0.28,2.0),(1.3,1.45,0.6),17); HKb=((0.45,0.4,1.9),(1.3,1.45,0.6),18)
S1a=((1.6,0.4,1.6),(0.45,1.9,0.35),18); S1b=((1.55,0.6,1.5),(0.5,1.9,0.35),19)
S2a=((0.5,0.75,1.6),(1.75,2.4,0.55),20); S2b=((0.6,0.95,1.5),(1.75,2.4,0.6),21)
S3a=((1.6,0.3,1.75),(0.6,2.3,1.35),16); S3b=((1.5,0.45,1.65),(0.6,2.3,1.35),17)
S4a=((0.95,2.0,1.55),(1.45,0.05,1.15),21); S4b=((1.05,1.85,1.5),(1.45,0.05,1.1),22)
S5a=((0.45,1.15,1.55),(2.05,1.25,1.0),21); S5b=((0.5,1.35,1.5),(2.05,1.25,1.0),22)
S6a=camA(208,56,6.0,(1.15,1.42,0.5),30); S6b=camA(218,61,5.8,(1.15,1.42,0.5),30)
F1=((1.05,0.55,1.45),(1.66,2.35,0.85),21); F2=((1.15,0.7,1.4),(1.66,2.35,0.85),22)
D1=((1.55,0.45,1.65),(0.45,2.0,0.4),20); D2=((1.5,0.6,1.55),(0.45,2.0,0.4),21)
TOP=camA(352,77,6.6,(1.15,1.42,0.3),35); TOPb=camA(4,83,6.9,(1.15,1.42,0.3),35)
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
    h={'ceil','cl_top'} if cam_at(f)[0][2]>2.2 else {'ceil'}; p=cam_at(f)[0]
    if p[1]<0: h|=set(SOUTH)
    if p[0]>W-0.05: h|=set(EAST)
    if p[0]<0.05: h|=set(WEST)
    if p[1]>L-0.05: h|=set(NORTH)
    return h
cd=bpy.data.cameras.new('cam'); cam=bpy.data.objects.new('cam',cd); sc.collection.objects.link(cam); sc.camera=cam; cd.sensor_fit='VERTICAL'; cd.sensor_height=36; cd.clip_start=0.05; cd.clip_end=100
HN=set(SOUTH)|set(EAST)|set(WEST)|set(NORTH)|{'ceil','cl_top'}
GB={n:e.location.copy() for n,e in GR.items()}
SKIP=('drw','crash','mcrash','mstk','mlid','tstk','tn','t0')
KIDS={}
for ob in OB.values():
    q=ob.parent
    while q is not None and q.name[2:] in SKIP: q=q.parent
    if q is not None: KIDS.setdefault(q.name[2:],[]).append(ob)
def apply(f):
    for n,e in GR.items():
        if n in SKIP or n not in ST: continue
        off,s=gstate(n,f); e.location=GB[n]+off; e.scale=s
    MCR.rotation_euler=(wob(f,1,14),wob(f,1,9,fq=0.8),0)
    CR.rotation_euler=(wob(f,560,6,0.03),0,0) if f>=560 else (wob(f,201,10),0,0)
    so,sr=mstick(f); MST.location=GB['mstk']+so; MST.rotation_euler=(sr,0,sr*0.4)
    lo,lr=lidz(f); LID.location=GB['mlid']+lo; LID.rotation_euler=(lr,0,lr*0.5)
    DRW.location=GB['drw']+Vector((drwx(f),0,0))
    TS.rotation_euler=(stkang(f),0,0)
    for n,e in GR.items():   # zero-scale groups: hide their meshes
        z=e.scale.length<1e-4 or (e.parent is not None and e.parent.scale.length<1e-4)
        if n in SKIP: continue
        for ob in KIDS.get(n,()): ob.hide_render=z
    p,t,l=cam_at(f); cam.location=p; cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cd.lens=l
    h=hidden(f)
    for n in HN: OB[n].hide_render=(n in h)
    for n in ('dr_leaf','dr_knob'): OB[n].hide_render=f<98   # hook camera stands in the SW corner: the open door leaf would fill the left edge
    OB['cl_s2'].hide_render=(176<=f<=255) or (554<=f<=643)  # riser shots: closet side panel cut away
# ---------- render settings ----------
sc.render.engine='BLENDER_WORKBENCH'; sc.render.fps=FPS; sc.frame_start=1; sc.frame_end=NF
sh=sc.display.shading; sh.light='FLAT'; sh.color_type='VERTEX'; sh.show_shadows=bool(os.environ.get('SHADOWS'))
sh.shadow_intensity=0.33; sh.show_cavity=True; sh.cavity_type='BOTH'; sh.cavity_ridge_factor=0.6; sh.cavity_valley_factor=1.0; sh.curvature_ridge_factor=0.8; sh.curvature_valley_factor=1.0
sh.show_object_outline=False; sh.show_specular_highlight=True
sc.display.light_direction=(-0.35,0.45,0.82); sc.display.shadow_focus=0.25; sc.display.render_aa='8'
w=bpy.data.worlds.new('w'); w.color=lin('#1B1F3A')[:3]; sc.world=w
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
