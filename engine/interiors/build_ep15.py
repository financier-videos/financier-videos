# Interiors EP-15 (86 sq ft bedroom: the bed rides up to the ceiling on four posts; sofa, lift-top dinner table, desk + closet + shoe wall under it).
# 17.4 s SHORT rule (srm.md MA'LUMOT 23-dek): 5 steps by 14.2 s, then BEFORE | AFTER. Frame 0 = "86 SQ FT" + the old bed itself shoots up.
# Blender 5.3 Workbench. Hook camera: WEST side from outside (EP-14 NE, EP-13 east, EP-12 south, EP-11 SE).
# Usage: python build_ep15.py [test f1,f2,.. | still F out.jpg | frames A B dir] [scale%]   (work dir: env EP15W)
import bpy, bmesh, sys, math, os
from mathutils import Vector, Matrix
FPS=30; NF=425
args=sys.argv[1:]
WORK=os.environ.get('EP15W','/tmp/ep15')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return [x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in c]+[1]
MAT={}
def mat(name,hexc,rough=0.6,metal=0.0):
    m=bpy.data.materials.new(name); m.diffuse_color=lin(hexc); m.roughness=rough; m.metallic=metal; MAT[name]=m; return m
# palette: sage / tomato / mustard / blush, walnut; background slate blue
for n,h in dict(wall='#F2F0EA',ash='#D9BE94',ash2='#C7A877',white='#FBF9F4',ultra='#3A4FB5',mari='#F0A72E',blush='#F1B9B4',ice='#CFE6DF',char='#2F2F36',
  linen='#F6F1E6',glass='#C4DFEC',metal='#C3C7CC',grey='#8F9096',led='#FFE2A6',card='#C49A6C',oldw='#9B8468',plant='#4F8A4B',s1='#D2A688',s2='#8D5B3E',s3='#EBC4A4',
  h1='#3B2A20',h2='#1E1A18',h3='#A8703A',denim='#4F6480',flA='#B99873',flB='#AA8A66',base='#E6E2D8',edge='#8A6B48',sage='#8FB08C',sage2='#6F9270',tom='#D9523A',navy='#2F4468',wood='#B98455',wood2='#8E6140',screen='#20242E',pic='#7FB6E8').items(): mat(n,h)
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
# ---------- shell: 2.9 x 2.75 x 2.7 m = 7.98 m2 = 85.8 sq ft ----------
W,L,H=2.9,2.75,2.7; T=0.1
box('floor',(-T,-T,-0.12),(W+2*T,L+2*T,0.12),'edge')
for i in range(11): box(f'plank{i}',(0,i*L/11+0.002,0),(W,L/11-0.004,0.003),'flA' if i%2 else 'flB')
box('wallW',(-T,-T,0),(T,L+2*T,H),'wall'); box('wallE',(W,-T,0),(T,L+2*T,H),'wall')
box('wallN_a',(-T,L,0),(0.55+T,T,H),'wall'); box('wallN_b',(1.65,L,0),(W-1.65+T,T,H),'wall'); box('wallN_c',(0.53,L,0),(1.14,T,0.95),'wall'); box('wallN_d',(0.53,L,1.95),(1.14,T,H-1.95),'wall')
box('win_glass',(0.55,L+0.04,0.95),(1.1,0.02,1.0),'glass')
for n,(p,q) in {'l':((0.55,L-0.02,0.95),(0.04,0.08,1.0)),'r':((1.61,L-0.02,0.95),(0.04,0.08,1.0)),'t':((0.55,L-0.02,1.91),(1.1,0.08,0.04)),'b':((0.55,L-0.02,0.95),(1.1,0.08,0.04)),'m':((1.085,L-0.01,0.95),(0.03,0.05,1.0))}.items(): box('win_f'+n,p,q,'white')
# door: south wall, opening x 2.05-2.80, hinge at the east end, swings in and rests along the east wall (y 0-0.75)
box('wallS_a',(-T,-T,0),(2.05+T,T,H),'wall'); box('wallS_b',(2.80,-T,0),(W-2.80+T,T,H),'wall'); box('wallS_c',(2.05,-T,2.04),(0.75,T,H-2.04),'wall')
box('ceil',(-T,-T,H),(W+2*T,L+2*T,0.08),'wall')
group('door',(2.80,0.02,0)); DOOR=box('dr_leaf',(2.05,0,0),(0.75,0.04,2.03),'sage','door',origin=(2.80,0.02,0)); DOOR.rotation_euler=(0,0,math.radians(-86))
for n,p,q in (('bsS',(0,0,0),(2.05,0.015,0.09)),('bsN',(0,L-0.015,0),(W,0.015,0.09)),('bsW',(0,0,0),(0.015,L,0.09)),('bsE',(W-0.015,0,0),(0.015,L,0.09))): box(n,p,q,'base')
SOUTH=['wallS_a','wallS_b','wallS_c','bsS']; NORTH=['wallN_a','wallN_b','wallN_c','wallN_d','win_glass','win_fl','win_fr','win_ft','win_fb','win_fm','bsN']
EAST=['wallE','bsE']; WEST=['wallW','bsW']
# ---------- AFTER ----------
# 1 lift bed on four posts: x 0.05-2.05, y 1.33-2.71; modelled UP (underside 2.05, top 2.42), down travel 1.55 -> underside 0.50
group('post',(1.05,2.0,1.3))
for k,(x,y) in enumerate(((0.0,1.30),(2.05,1.30),(0.0,2.68),(2.05,2.68))): box(f'po_{k}',(x,y,0),(0.05,0.05,2.68),'char','post')
box('po_r1',(0.0,1.30,2.65),(2.10,0.05,0.04),'char','post'); box('po_r2',(0.0,2.68,2.65),(2.10,0.05,0.04),'char','post')
BED=group('bed',(1.05,2.02,2.2))
box('bd_b',(0.06,1.35,2.05),(1.98,1.33,0.12),'wood','bed'); box('bd_u',(0.10,1.39,2.046),(1.90,1.25,0.005),'wood2','bed'); box('bd_led',(0.06,1.342,2.052),(1.98,0.01,0.016),'led','bed')
box('bd_m',(0.09,1.37,2.17),(1.92,1.29,0.17),'linen','bed'); box('bd_d',(0.08,1.36,2.34),(1.36,1.31,0.045),'tom','bed'); box('bd_e',(1.30,1.36,2.342),(0.16,1.31,0.05),'blush','bed')
for k,y in enumerate((1.42,2.05)): box(f'bd_p{k}',(1.60,y,2.34),(0.36,0.56,0.11),'white','bed')
# 2 sofa under it (seat 0.40) + cushions
group('sofa',(1.05,2.3,0.2)); box('so_b',(0.10,1.95,0.05),(1.90,0.76,0.20),'sage2','sofa'); box('so_s1',(0.24,1.93,0.25),(0.80,0.60,0.15),'sage','sofa'); box('so_s2',(1.06,1.93,0.25),(0.80,0.60,0.15),'sage','sofa')
box('so_a1',(0.10,1.93,0.05),(0.13,0.78,0.43),'sage2','sofa'); box('so_a2',(1.87,1.93,0.05),(0.13,0.78,0.43),'sage2','sofa')
group('cush',(1.05,2.6,0.6)); box('cu_0',(0.25,2.52,0.40),(0.78,0.17,0.36),'sage','cush'); box('cu_1',(1.07,2.52,0.40),(0.78,0.17,0.36),'sage','cush'); box('cu_2',(0.30,2.38,0.41),(0.34,0.13,0.32),'mari','cush'); box('cu_3',(1.46,2.38,0.41),(0.34,0.13,0.32),'blush','cush')
# 3 lift-top table: top 0.40 -> 0.74
group('tbase',(1.05,1.4,0.1)); box('tb_b',(0.72,1.18,0.0),(0.66,0.44,0.14),'wood2','tbase'); LEG=group('tleg',(1.05,1.4,0.14)); box('tb_l1',(0.80,1.24,0.14),(0.06,0.32,0.22),'char','tleg'); box('tb_l2',(1.24,1.24,0.14),(0.06,0.32,0.22),'char','tleg')
TOP=group('ttop',(1.05,1.4,0.38)); box('tt_t',(0.60,1.10,0.36),(0.90,0.60,0.04),'wood','ttop')
group('food',(1.05,1.4,0.74))
for k,x in enumerate((0.80,1.30)): cyl(f'fo_p{k}',(x,1.55,0.75),0.11,0.02,'white','food'); ball(f'fo_f{k}',(x,1.55,0.765),0.055,('tom','mari')[k],'food'); cyl(f'fo_g{k}',(x+0.17,1.60,0.79),0.03,0.10,'glass','food')
cyl('fo_b',(1.05,1.26,0.78),0.10,0.08,'sage','food',r2=0.13); ball('fo_s',(1.05,1.26,0.82),0.09,'plant','food')
# 4 east wall: closet to the ceiling + desk with shelf; 7-inch-deep shoe wall on the south side
group('clo',(2.6,2.1,1.3)); box('cl_c',(2.30,1.52,0),(0.60,1.21,2.66),'white','clo')
for k in range(2): box(f'cl_d{k}',(2.275,1.535+0.60*k,0.06),(0.025,0.58,2.54),('sage','white')[k],'clo'); box(f'cl_h{k}',(2.262,1.535+(0.52 if k==0 else 0.64),1.0),(0.013,0.025,0.45),'char','clo')
group('desk',(2.6,1.1,0.8)); box('dk_t',(2.34,0.80,0.72),(0.56,0.70,0.04),'wood','desk'); box('dk_l',(2.36,0.81,0),(0.50,0.03,0.72),'wood2','desk'); box('dk_s',(2.78,0.87,0.82),(0.02,0.54,0.33),'screen','desk'); box('dk_i',(2.776,0.89,0.84),(0.004,0.50,0.29),'pic','desk'); box('dk_f',(2.70,1.08,0.76),(0.13,0.13,0.06),'char','desk'); box('dk_k',(2.42,0.96,0.76),(0.13,0.36,0.015),'grey','desk')
for j,z in enumerate((1.45,1.85,2.25)):
    box(f'dk_h{j}',(2.68,0.80,z),(0.22,0.70,0.03),'wood','desk')
    for k in range(7): box(f'dk_b{j}{k}',(2.70,0.84+0.062*k,z+0.03),(0.16,0.05,0.18+0.03*((k*3+j)%4)),('tom','mari','white','sage','blush','navy')[(k+j)%6],'desk')
    ball(f'dk_g{j}',(2.78,1.40,z+0.11),0.08,'plant','desk')
group('chair',(2.12,1.12,0.4)); cyl('ch_s',(2.12,1.12,0.44),0.18,0.05,'mari','chair',seg=28); cyl('ch_p',(2.12,1.12,0.22),0.025,0.42,'char','chair',seg=10); cyl('ch_f',(2.12,1.12,0.02),0.16,0.03,'char','chair',seg=24); box('ch_b',(1.93,0.97,0.52),(0.035,0.30,0.28),'mari','chair')
group('shoe',(1.0,0.09,1.0)); box('sh_c',(0.05,0.0,0.10),(1.85,0.17,1.95),'white','shoe')
for i in range(3):
    for j in range(4): box(f'sh_d{i}{j}',(0.07+0.613*i,0.17,0.13+0.48*j),(0.595,0.015,0.46),('sage','white','blush')[(i+j)%3],'shoe'); box(f'sh_k{i}{j}',(0.30+0.613*i,0.185,0.53+0.48*j),(0.13,0.01,0.02),'char','shoe')
group('rug',(1.05,1.2,0)); box('rg',(0.15,0.55,0.003),(1.80,1.40,0.008),'blush','rug'); box('rg2',(0.23,0.63,0.011),(1.64,1.24,0.003),'linen','rug')
# people: two at dinner on the sofa (facing south); sleeper on the lowered bed (z = bed DOWN)
PPL=group('ppl',(1.05,2.24,0)); sitter('p1',(1.05,1.80,0.40),'mari','s2','h2','ppl'); sitter('p2',(1.05,2.68,0.40),'navy','s1','h3','ppl'); PPL.rotation_euler=(0,0,math.radians(-90))
group('slp',(1.2,1.9,0.8)); ball('sl_h',(1.70,1.72,0.97),0.10,'s1','slp'); ball('sl_r',(1.74,1.72,1.0),0.095,'h3','slp'); b=ball('sl_b',(0.85,1.72,0.86),0.16,'tom','slp',3); b.scale=(3.5,1.3,0.75)
# ---------- BEFORE ----------
OLD=group('m_bed',(1.4,1.65,0.2)); box('mb_f',(0.40,0.95,0),(2.0,1.40,0.28),'oldw','m_bed'); box('mb_m',(0.42,0.97,0.28),(1.96,1.36,0.17),'linen','m_bed'); box('mb_d',(0.41,0.94,0.45),(1.35,1.42,0.06),'navy','m_bed'); box('mb_h',(2.36,0.95,0),(0.05,1.40,0.85),'oldw','m_bed')
PIL=[]
for k,(x,y) in enumerate(((1.95,1.05),(1.95,1.68))): e=group(f'mp{k}',(x+0.18,y+0.28,0.51)); PIL.append(e); box(f'mp{k}_b',(x,y,0.45),(0.36,0.56,0.12),'white',f'mp{k}')
BOXG=group('mbx',(0.8,1.4,0.7)); box('mx_a',(0.58,1.15,0.51),(0.46,0.46,0.34),'card','mbx'); box('mx_t',(0.58,1.35,0.852),(0.46,0.06,0.004),'linen','mbx')
group('m_drs',(0.3,2.5,0.4)); box('mr_b',(0.15,2.40,0),(1.05,0.33,0.95),'oldw','m_drs')
for j in range(3): box(f'mr_d{j}',(0.18,2.385,0.06+0.30*j),(0.99,0.018,0.27),'grey','m_drs'); box(f'mr_k{j}',(0.60,2.372,0.18+0.30*j),(0.15,0.014,0.025),'char','m_drs')
ball('mr_g',(0.45,2.55,1.07),0.14,'plant','m_drs')
group('m_dsk',(2.6,0.9,0.4)); box('md_t',(2.42,0.88,0.72),(0.46,1.0,0.04),'oldw','m_dsk')
for k,(x,y) in enumerate(((2.44,0.90),(2.82,0.90),(2.44,1.82),(2.82,1.82))): box(f'md_l{k}',(x,y,0),(0.045,0.045,0.72),'oldw','m_dsk')
box('md_s',(2.80,1.15,0.80),(0.03,0.5,0.32),'char','m_dsk')
group('m_rack',(0.9,0.3,0.8)); box('mk_a',(0.30,0.28,0),(0.04,0.04,1.55),'char','m_rack'); box('mk_b',(1.26,0.28,0),(0.04,0.04,1.55),'char','m_rack'); box('mk_c',(0.30,0.28,1.55),(1.0,0.04,0.04),'char','m_rack')
for k in range(9): box(f'mk_g{k}',(0.38+0.095*k,0.10,0.62+0.08*(k%3)),(0.05,0.40,0.92-0.08*(k%3)),('tom','grey','navy','white','mari','sage','blush','char','denim')[k],'m_rack')
group('m_fl',(1.5,0.6,0)); ball('mf_a',(1.55,0.60,0.06),0.13,'tom','m_fl'); ball('mf_b',(1.80,0.42,0.06),0.11,'denim','m_fl'); ball('mf_c',(0.20,1.4,0.06),0.12,'mari','m_fl'); box('mf_d',(0.06,0.72,0),(0.24,0.32,0.12),'blush','m_fl'); box('mf_e',(1.60,2.42,0),(0.55,0.30,0.45),'card','m_fl')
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
ST={'m_drs':(16,None,0),'m_rack':(20,None,0),'m_fl':(18,None,0),'m_dsk':(14,None,0),
 'post':(None,20,'drop'),'sofa':(None,102,'drop'),'cush':(None,122,'pop'),'rug':(None,96,'pop'),'tbase':(None,172,'pop'),'food':(None,206,'win',240),'ppl':(None,212,'win',240),
 'clo':(None,248,'drop'),'desk':(None,266,'drop'),'chair':(None,282,'pop'),'shoe':(None,296,'drop'),'slp':(None,392,'pop')}
SKIP=('door','tleg')
UP,DN=0.0,-1.55
def bedz(f):   # drops in low at 26, rides up 40-72, comes down 344-384
    return DN*(1-sm(u(f,38,72))) if f<200 else DN*sm(u(f,344,384))
def tabk(f): return pulse(f,186,202,242,250)
def gstate(n,f):
    v=ST[n]; ex,en,kind=v[:3]; Z=Vector((0,0,0)); O=Vector((1,1,1))
    if en is None:
        if f<ex: return Z,O
        t=u(f,ex,ex+9); e=t*t
        return (Z,Z) if t>=1 else (Vector((0,0,2.5*e)),O*(1-0.85*e))
    if f<en: return Z,Z
    if kind=='win':
        s=max(0.001,back(u(f,en,en+10),2.0))*(1-sm(u(f,v[3],v[3]+6))); return Z,(O*s if s>0.002 else Z)
    if kind=='drop':
        t=u(f,en,en+15); e=1-back(t,1.4); q=1+0.08*math.sin(clamp((t-0.72)/0.28)*math.pi) if t>0.72 else 1
        return Vector((0,0,2.8*max(e,0))),Vector((q,q,1/q/q))*min(1,t*6)
    return Z,O*max(0.001,back(u(f,en,en+10),2.4))
def camA(az,el,dist,tgt,lens):
    a,e=math.radians(az),math.radians(el); t=Vector(tgt); return (tuple(t+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*dist),tgt,lens)
def mix(p,q,t): return (tuple(Vector(p[0]).lerp(Vector(q[0]),t)),tuple(Vector(p[1]).lerp(Vector(q[1]),t)),p[2]+(q[2]-p[2])*t)
SH=[(1,29,camA(-64,30,5.3,(1.45,1.35,0.95),28),camA(-70,25,4.9,(1.4,1.4,1.0),28)),
 (30,99,camA(-64,14,5.5,(1.1,1.65,1.2),28),camA(-52,11,5.2,(1.1,1.7,1.25),28)),
 (100,170,camA(-34,15,4.4,(1.05,1.95,0.95),26),camA(-24,12,4.1,(1.05,1.95,0.95),26)),
 (171,245,camA(-22,24,3.9,(1.05,1.75,0.75),26),camA(-10,20,3.6,(1.05,1.75,0.75),26)),
 (246,294,camA(-72,16,5.0,(2.0,1.25,1.2),27),camA(-77,14,4.8,(2.0,1.15,1.2),27)),(295,333,camA(-117,17,4.9,(2.25,1.0,1.1),27),camA(-123,16,4.7,(2.35,0.95,1.1),27)),
 (334,425,camA(-48,19,4.9,(1.2,1.6,1.05),28),camA(-36,27,4.7,(1.2,1.65,0.95),28))]
def cam_at(f):
    if os.environ.get('CAMT'): return eval(os.environ['CAMT'])
    for a,b,p,q in SH:
        if f<=b: return mix(p,q,u(f,a,b) if a==1 else sm(u(f,a,b)))
    return SH[-1][3]
def hidden(f):
    h={'ceil'}; p=cam_at(f)[0]
    if p[1]<0.35: h|=set(SOUTH)|{o.name for o in KIDS['shoe']}|{'dr_leaf'}
    if p[0]>W-0.05: h|=set(EAST)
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
ONE=Vector((1,1,1)); ZERO=Vector((0,0,0))
def apply(f):
    for n,e in GR.items():
        if n not in ST: continue
        off,s=gstate(n,f); e.location=GB[n]+off; e.scale=s
    # hook: the old bed itself shoots up to the ceiling, tipping the box and pillows off
    q=u(f,1,19); lift=2.6*q*q*(3-2*q)*0.9; OLD.location=GB['m_bed']+Vector((0,0,lift)); OLD.rotation_euler=(math.radians(10)*math.sin(q*9),math.radians(-9)*math.sin(q*3.1),0); OLD.scale=ONE*(1-sm(u(f,17,24))) if f<24 else ZERO
    BOXG.location=GB['mbx']+Vector((-0.75*q,-0.35*q,lift*0.55*(1-q)*2-0.5*q*q)); BOXG.rotation_euler=(math.radians(80)*q,math.radians(-150)*q,0); BOXG.scale=ONE*(1-sm(u(f,20,28))) if f<28 else ZERO
    for k,e in enumerate(PIL):
        e.location=GB[f'mp{k}']+Vector(((-0.5,-0.9)[k]*q,(-0.8,-0.35)[k]*q,1.7*4*q*(1-q)*0.5+0.25*q)); e.rotation_euler=(math.radians(220)*q,math.radians((90,-130)[k])*q,0); e.scale=ONE*(1-sm(u(f,20,28))) if f<28 else ZERO
    t=u(f,24,38); BED.location=GB['bed']+Vector((0,0,bedz(f)+(2.6*(1-back(t,1.2)) if f<38 else 0))); BED.scale=ONE if f>=24 else ZERO
    k=tabk(f); s=GR['tbase'].scale.x; TOP.location=GB['ttop']+Vector((0,0,0.34*k)); TOP.scale=ONE*s; LEG.scale=Vector((s,s,s*(1+k*1.55)))
    if f>=330: GR['cush'].scale=GR['cush'].scale*(1-sm(u(f,336,346)))
    for n in KIDS:
        z=GR[n].scale.length<1e-3
        for ob in KIDS[n]: ob.hide_render=z
    for n in ('tb_l1','tb_l2'): OB[n].hide_render=s<1e-3
    p,t,l=cam_at(f); cam.location=p; cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cd.lens=l
    h=hidden(f)
    for n in HN: OB[n].hide_render=(n in h)
    OB['dr_leaf'].hide_render='dr_leaf' in h
    if 'wallS_a' in h:
        for ob in KIDS['shoe']: ob.hide_render=True
# ---------- render settings ----------
sc.render.engine='BLENDER_WORKBENCH'; sc.render.fps=FPS; sc.frame_start=1; sc.frame_end=NF
sh=sc.display.shading; sh.light='FLAT'; sh.color_type='VERTEX'; sh.show_shadows=bool(os.environ.get('SHADOWS'))
sh.shadow_intensity=0.33; sh.show_cavity=True; sh.cavity_type='BOTH'; sh.cavity_ridge_factor=0.6; sh.cavity_valley_factor=1.0; sh.curvature_ridge_factor=0.8; sh.curvature_valley_factor=1.0
sh.show_object_outline=False; sh.show_specular_highlight=True
sc.display.light_direction=(-0.35,0.45,0.82); sc.display.shadow_focus=0.25; sc.display.render_aa='8'
w=bpy.data.worlds.new('w'); w.color=lin('#6E8FA6')[:3]; sc.world=w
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
