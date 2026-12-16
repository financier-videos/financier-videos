# Interiors EP-07 (100 sq ft parents' bedroom, baby on the way: lift-up storage bed in the corner, mini crib on mom's side, dresser = changing table, shallow closet with a stroller garage, glider by the window). Blender 5.3 Workbench. Usage: python build_ep07.py [test f1,f2,.. | still F out.jpg | seg A B out.mp4] [scale%]
import bpy, bmesh, sys, math, os
from mathutils import Vector, Matrix
FPS=30; NF=780
args=sys.argv[1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return [x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in c]+[1]
MAT={}
def mat(name,hexc,rough=0.6,metal=0.0):
    m=bpy.data.materials.new(name); m.diffuse_color=lin(hexc); m.roughness=rough; m.metallic=metal; MAT[name]=m; return m
mat('wall','#EEF1EC',0.9); mat('floor','#D8CFC0',0.5); mat('plankline','#C2B6A2',0.6); mat('birch','#E2C79F',0.55); mat('white','#FBFBF8',0.45)
mat('blue','#3A6EA5',0.8); mat('yellow','#F2B33D',0.8); mat('coral','#E4664F',0.8); mat('dark','#263238',0.4); mat('mint','#7FB7A4',0.9)
mat('linen','#F3EEE4',0.95); mat('glass','#BFE3F2',0.15); mat('metal','#B9BCC2',0.3,0.8); mat('led','#FFE2A6',1.0); mat('inner','#EFE8DA',0.8)
mat('card','#C49A6C',0.9); mat('oak','#9C6B45',0.55); mat('plant','#4E8F4A',0.9); mat('pants','#55657A',0.8); mat('skin','#C99C7E',0.8)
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
def cyl(name,center,r,h,m,parent=None,seg=20):
    me=bpy.data.meshes.new(name); bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=r,depth=h); bm.to_mesh(me); bm.free(); me.materials.append(MAT[m])
    ob=bpy.data.objects.new(name,me); ob.location=center; sc.collection.objects.link(ob); OB[name]=ob
    for p in me.polygons: p.use_smooth=len(p.vertices)==4
    if parent: par(ob,parent)
    return ob
def ball(name,center,r,m,parent=None):
    me=bpy.data.meshes.new(name); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=r); bm.to_mesh(me); bm.free(); me.materials.append(MAT[m])
    ob=bpy.data.objects.new(name,me); ob.location=center; sc.collection.objects.link(ob); OB[name]=ob
    if parent: par(ob,parent)
    return ob
GR={}
def group(name,base):
    e=bpy.data.objects.new('G_'+name,None); e.location=base; sc.collection.objects.link(e); GR[name]=e; return e
def par(ob,g):
    e=GR[g] if isinstance(g,str) else g; ob.parent=e; ob.matrix_parent_inverse=Matrix.Translation(-e.location)
def kid(g,base,h,shirt,parent,hair='dark'):
    x,y,z=base; s=h/1.2
    cyl(g+'_l1',(x-0.05*s,y,z+0.26*s),0.045*s,0.52*s,'pants',parent); cyl(g+'_l2',(x+0.05*s,y,z+0.26*s),0.045*s,0.52*s,'pants',parent)
    cyl(g+'_t',(x,y,z+0.73*s),0.12*s,0.42*s,shirt,parent); ball(g+'_h',(x,y,z+1.07*s),0.1*s,'skin',parent); ball(g+'_hr',(x,y+0.01,z+1.105*s),0.093*s,hair,parent)
    cyl(g+'_a1',(x-0.16*s,y,z+0.72*s),0.035*s,0.4*s,shirt,parent); cyl(g+'_a2',(x+0.16*s,y,z+0.72*s),0.035*s,0.4*s,shirt,parent)
def skid(g,base,shirt,face,h=1.0):
    x,y,z=base; s=h
    group(g,base)
    d={'E':(1,0),'N':(0,1),'W':(-1,0),'S':(0,-1)}[face]
    cyl(g+'_t',(x,y,z+0.22*s),0.11*s,0.42*s,shirt,g); ball(g+'_h',(x,y,z+0.55*s),0.095*s,'skin',g); ball(g+'_hr',(x-0.012*d[0],y-0.012*d[1],z+0.585*s),0.088*s,'dark',g)
    th=(0.3*s if d[0] else 0.2*s, 0.3*s if d[1] else 0.2*s, 0.1*s)
mat('sky','#8EB8D8',0.85); mat('peach','#F2A88B',0.85); mat('honey','#E8B04A',0.8); mat('navy','#2F3E5C',0.7); mat('sage','#9DB89A',0.9); mat('cream','#F4EBDD',0.9); mat('walnut','#7A5236',0.55)
# ---------- shell (EP-07: 3.0 x 3.1 x 2.6 m = 100.1 sq ft) ----------
W,L,H=3.0,3.1,2.6; T=0.1
box('floor',(-T,-T,-0.12),(W+2*T,L+2*T,0.12),'floor')
for i in range(1,12): box(f'plank{i}',(i*W/12-0.003,0,0.0),(0.006,L,0.002),'plankline')
box('wallN',(-T,L,0),(W+2*T,T,H),'wall'); box('wallE',(W,-T,0),(T,L+2*T,H),'wall')
# west wall, window y 1.95-2.75, z 0.9-2.1 (the glider sits in front of it)
box('wallW_a',(-T,-T,0),(T,1.95+T,H),'wall'); box('wallW_b',(-T,2.75,0),(T,L-2.75+T,H),'wall'); box('wallW_c',(-T,1.95,0),(T,0.8,0.9),'wall'); box('wallW_d',(-T,1.95,2.1),(T,0.8,0.5),'wall')
box('win_glass',(-0.06,1.95,0.9),(0.02,0.8,1.2),'glass')
for n,(p,s) in {'l':((-0.08,1.95,0.9),(0.06,0.04,1.2)),'r':((-0.08,2.71,0.9),(0.06,0.04,1.2)),'t':((-0.08,1.95,2.06),(0.06,0.8,0.04)),'m':((-0.08,2.33,0.9),(0.06,0.04,1.2))}.items(): box('win_f'+n,p,s,'white')
# south wall, hinged door x 0.1-0.9 (hinge west, swings in; arc x 0.1-0.9, y 0-0.8 stays empty)
box('wallS_a',(-T,-T,0),(0.1+T,T,H),'wall'); box('wallS_b',(0.9,-T,0),(W-0.9+T,T,H),'wall'); box('wallS_c',(0.1,-T,2.05),(0.8,T,0.55),'wall')
box('door_leaf',(0.1,-0.06,0),(0.8,0.04,2.04),'walnut'); box('door_knob',(0.8,-0.02,0.95),(0.05,0.04,0.05),'metal')
box('ceil',(-T,-T,H),(W+2*T,L+2*T,0.08),'wall'); OB['ceil'].display.show_shadows=False
SOUTH=['wallS_a','wallS_b','wallS_c','door_leaf','door_knob']; EAST=['wallE']; NORTH=['wallN']; WEST=['wallW_a','wallW_b','wallW_c','wallW_d','win_glass','win_fl','win_fr','win_ft','win_fm']

# ---------- AFTER ----------
# 1 queen lift-up storage bed in the NE corner: x 1.48-3.0, y 1.07-3.1 (1.52 x 2.03), mattress rises on gas struts
group('bed',(2.24,2.08,0))
box('bd_w1',(1.48,1.07,0.0),(1.52,0.04,0.34),'walnut','bed'); box('bd_w2',(1.48,2.96,0.0),(1.52,0.04,0.34),'walnut','bed'); box('bd_w3',(1.48,1.07,0.0),(0.04,1.93,0.34),'walnut','bed'); box('bd_w4',(2.96,1.07,0.0),(0.04,1.93,0.34),'walnut','bed'); box('bd_in',(1.52,1.11,0.02),(1.44,1.85,0.03),'inner','bed')
for i,(c,x,y) in enumerate([('card',1.6,1.25),('sky',2.2,1.25),('card',1.6,1.95),('peach',2.25,2.0),('cream',1.9,2.55)]): box(f'bd_bx{i}',(x,y,0.05),(0.5,0.55,0.25),c,'bed')
box('bd_hb',(1.48,3.0,0.34),(1.52,0.1,0.75),'navy','bed')
LIFT=group('lift',(2.24,3.0,0.34)); par(LIFT,'bed')
box('bd_plat',(1.48,1.07,0.34),(1.52,1.93,0.04),'birch','lift'); box('bd_mat',(1.5,1.09,0.38),(1.48,1.89,0.22),'linen','lift')
box('bd_bl',(1.48,1.07,0.55),(1.52,1.3,0.08),'sky','lift'); box('bd_p1',(1.6,2.55,0.6),(0.55,0.35,0.12),'white','lift'); box('bd_p2',(2.3,2.55,0.6),(0.55,0.35,0.12),'peach','lift')
# 2 mini crib on mom's side, at the head of the bed: x 0.84-1.44, y 2.1-3.06
group('crib',(1.14,2.58,0))
for i,(x,y) in enumerate([(0.84,2.1),(1.40,2.1),(0.84,3.02),(1.40,3.02)]): box(f'cr_post{i}',(x,y,0),(0.04,0.04,0.95),'white','crib')
box('cr_base',(0.86,2.12,0.28),(0.56,0.92,0.05),'white','crib'); box('cr_mat',(0.87,2.13,0.33),(0.54,0.9,0.1),'cream','crib')
for side,x in (('w',0.84),('e',1.40)):
    box(f'cr_r{side}',(x,2.1,0.9),(0.04,0.96,0.04),'white','crib'); box(f'cr_rb{side}',(x,2.1,0.3),(0.04,0.96,0.03),'white','crib')
    for k in range(8): box(f'cr_s{side}{k}',(x+0.01,2.18+k*0.11,0.33),(0.02,0.02,0.57),'white','crib')
for end,y in (('s',2.1),('n',3.02)): box(f'cr_end{end}',(0.84,y,0.3),(0.6,0.04,0.64),'white','crib')
box('cr_bl',(0.9,2.3,0.43),(0.48,0.4,0.03),'sky','crib')
# 3 dresser = changing table on the west wall: x 0-0.5, y 0.95-1.85, changing pad on top, diaper shelves above
group('dres',(0.25,1.4,0))
box('dr_body',(0.0,0.95,0.0),(0.5,0.9,0.86),'white','dres'); box('dr_kick',(0.48,0.97,0.0),(0.02,0.86,0.06),'dark','dres')
for k,z in enumerate([0.08,0.34]): box(f'dr_fx{k}',(0.49,0.98,z),(0.02,0.84,0.24),'sage','dres'); box(f'dr_hx{k}',(0.505,1.33,z+0.11),(0.02,0.14,0.03),'metal','dres')
DRW=box('dr_top',(0.06,0.98,0.60),(0.44,0.84,0.22),'inner','dres'); box('dr_topf',(0.49,0.98,0.60),(0.02,0.84,0.24),'sage',DRW); box('dr_toph',(0.505,1.33,0.71),(0.02,0.14,0.03),'metal',DRW)
for i,c in enumerate(['white','sky','peach','honey']): box(f'dr_cl{i}',(0.12,1.02+i*0.19,0.8),(0.3,0.16,0.04),c,DRW)
group('pad',(0.25,1.4,0.86)); box('pd_tray',(0.02,0.98,0.86),(0.46,0.84,0.06),'white','pad'); box('pd_mat',(0.05,1.01,0.88),(0.40,0.72,0.06),'peach','pad'); box('pd_bin',(0.06,1.76,0.88),(0.38,0.05,0.04),'white','pad')
group('shel',(0.08,1.4,1.5))
for k,z in enumerate([1.25,1.6]): box(f'sh{k}',(0.0,1.0,z),(0.24,0.8,0.03),'birch','shel')
for i,(c,y,z) in enumerate([('white',1.05,1.28),('sky',1.3,1.28),('honey',1.55,1.28),('peach',1.1,1.63),('sage',1.45,1.63)]): box(f'sh_b{i}',(0.03,y,z),(0.18,0.2,0.18),c,'shel')
# 4 shallow closet on the south wall with a stroller garage at the bottom: x 1.05-3.0, y 0-0.42
group('clo',(2.02,0.21,0))
box('cl_body',(1.05,0.0,0.0),(1.95,0.40,H),'inner','clo'); box('cl_top',(1.05,0.0,2.3),(1.95,0.42,0.3),'white','clo')
box('cl_mid',(1.05,0.0,1.05),(1.95,0.40,0.03),'white','clo'); box('cl_rail',(1.1,0.2,2.0),(1.85,0.02,0.02),'metal','clo')
for i in range(8): box(f'cl_h{i}',(1.25+i*0.21,0.06,1.25),(0.08,0.30,0.7),['sky','navy','peach','cream','honey','sage','white','walnut'][i],'clo')
for i in range(4): box(f'cl_d{i}',(1.05+i*0.4875,0.40,1.08),(0.48,0.02,1.22),'white','clo')
for i in range(4): box(f'cl_dh{i}',(1.05+i*0.4875+(0.40 if i%2==0 else 0.04),0.42,1.55),(0.04,0.01,0.3),'metal','clo')
box('cl_low2',(2.03,0.40,0.02),(0.97,0.02,1.02),'white','clo')
GAR=box('cl_low1',(1.05,0.40,0.02),(0.97,0.02,1.02),'sky','clo',origin=(2.02,0.41,0.5)); box('cl_low1h',(1.12,0.425,0.45),(0.04,0.01,0.3),'metal',GAR)
group('strol',(1.5,0.22,0)); cyl('st_w1',(1.25,0.1,0.1),0.09,0.05,'dark','strol'); cyl('st_w2',(1.75,0.1,0.1),0.09,0.05,'dark','strol')
for o in ('st_w1','st_w2'): OB[o].rotation_euler=(0,math.radians(90),0)
box('st_fr',(1.2,0.08,0.12),(0.6,0.26,0.05),'metal','strol'); box('st_bas',(1.25,0.08,0.3),(0.5,0.26,0.32),'navy','strol'); box('st_hood',(1.25,0.08,0.62),(0.25,0.26,0.22),'navy','strol'); box('st_hd',(1.78,0.12,0.3),(0.04,0.18,0.6),'metal','strol')
# 5 glider by the window: x 0.08-0.73, y 2.0-2.7
GLD=group('glid',(0.4,2.35,0))
box('gl_base',(0.1,2.02,0.0),(0.6,0.66,0.06),'dark','glid'); box('gl_seat',(0.12,2.05,0.3),(0.56,0.6,0.16),'sage','glid')
box('gl_back',(0.08,2.05,0.42),(0.14,0.6,0.62),'sage','glid'); box('gl_a1',(0.12,2.0,0.42),(0.56,0.08,0.22),'sage','glid'); box('gl_a2',(0.12,2.62,0.42),(0.56,0.08,0.22),'sage','glid')
cyl('gl_leg',(0.4,2.35,0.18),0.05,0.24,'metal','glid'); box('gl_pil',(0.22,2.2,0.46),(0.12,0.3,0.25),'peach','glid')
group('rug',(1.0,1.5,0)); box('rug_o',(0.6,0.62,0.0),(0.82,1.3,0.012),'sky','rug'); box('rug_d',(0.68,0.7,0.012),(0.66,1.14,0.002),'cream','rug')
group('nlamp',(1.14,2.95,1.0)); box('nl_sh',(0.9,2.98,1.12),(0.5,0.05,0.02),'birch','nlamp'); ball('nl_moon',(1.14,2.99,1.28),0.09,'led','nlamp')
# people: mom + dad (our own simple figures), a baby bundle
group('cpl',(0.62,0.5,0)); kid('pm',(0.42,0.55,0),1.62,'peach','cpl'); kid('pd',(0.82,0.45,0),1.72,'navy','cpl')
ball('pm_belly',(0.42,0.45,0.8),0.13,'peach','cpl')
skid('feed',(0.42,2.35,0.42),'peach','E',1.05)                 # 3 AM: mom in the glider
box('fd_baby',(0.5,2.28,0.62),(0.16,0.12,0.12),'cream','feed'); ball('fd_bh',(0.53,2.34,0.71),0.06,'skin','feed')
group('baby',(1.14,2.6,0.43)); box('by_b',(1.06,2.48,0.43),(0.16,0.28,0.09),'cream','baby'); ball('by_h',(1.14,2.79,0.49),0.06,'skin','baby')
skid('dad',(2.35,2.45,0.6),'navy','W',1.05)                       # dad asleep... sits up on the bed, one arm from the crib
# ---------- BEFORE: queen bed in the middle, 2 nightstands, wide dresser, armchair, wardrobe, baby boxes, stroller, crib flat-pack, laundry ----------
group('m_bed',(1.5,1.9,0)); box('mB_fr',(0.74,0.95,0),(1.52,2.03,0.3),'walnut','m_bed'); box('mB_mat',(0.77,0.98,0.3),(1.46,1.97,0.2),'linen','m_bed'); box('mB_bl',(0.75,0.95,0.45),(1.5,1.3,0.08),'peach','m_bed'); box('mB_hb',(0.74,2.96,0.3),(1.52,0.08,0.7),'walnut','m_bed')
group('m_ns',(1.5,2.8,0)); box('mN1',(0.25,2.6,0),(0.45,0.4,0.55),'walnut','m_ns'); box('mN2',(2.3,2.6,0),(0.45,0.4,0.55),'walnut','m_ns')
group('m_dress',(1.95,0.25,0)); box('mDr_b',(1.35,0.02,0),(1.2,0.5,0.8),'walnut','m_dress'); box('mDr_t1',(1.45,0.1,0.8),(0.3,0.3,0.2),'card','m_dress')
group('m_ward',(2.7,1.3,0)); box('mW_b',(2.4,0.8,0),(0.6,1.0,1.95),'walnut','m_ward'); box('mW_s',(2.39,1.3,0.05),(0.01,0.01,1.85),'dark','m_ward')
group('m_arm',(0.45,1.5,0)); box('mA_s',(0.05,1.1,0),(0.8,0.8,0.42),'honey','m_arm'); box('mA_b',(0.05,1.1,0.42),(0.18,0.8,0.45),'honey','m_arm')
group('m_strol',(2.2,2.0,0)); box('mS_b',(2.75,2.3,0),(0.25,0.7,0.9),'navy','m_strol')
group('m_flat',(0.15,0.6,0)); box('mF',(0.0,0.0+0.95,0),(0.08,0.97,1.2),'card','m_flat')
group('m_laundry',(2.75,0.65,0)); cyl('mL',(2.75,0.65,0.2),0.17,0.4,'cream','m_laundry')
# boxes of baby stuff that DROP into the room from frame 1 (the hook motion)
HB=[]
for i,(x,y,z,s,c) in enumerate([(1.1,1.25,0.53,0.4,'card'),(1.6,1.3,0.53,0.36,'sky'),(2.0,1.35,0.53,0.38,'card'),(1.3,1.75,0.53,0.32,'peach'),(1.3,1.27,0.85,0.3,'honey'),(1.85,1.8,0.53,0.34,'card'),(1.95,1.38,0.83,0.26,'white')]):
    group(f'hb{i}',(x,y,z)); box(f'hb{i}_b',(x-s/2,y-s*0.85/2,z),(s,s*0.85,s*0.8),c,f'hb{i}'); box(f'hb{i}_t',(x-s/2,y-0.01,z+s*0.8),(s,0.02,0.002),'white',f'hb{i}'); HB.append(f'hb{i}')
# ---------- baked shading (Workbench FLAT + vertex colours; the built-in studio light is too one-sided) ----------
LIGHTS=[((0.4,-0.5,0.77),0.50),((-0.5,-0.7,0.5),0.30),((0.9,0.1,0.3),0.35),((0.1,0.9,0.3),0.20),((-0.9,0.0,0.3),0.30)]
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

# ---------- timeline (EP-07: 26 s build + 3 s ending; motion from frame 1: baby boxes drop into the room) ----------
def clamp(x): return max(0.0,min(1.0,x))
def sm(x): x=clamp(x); return x*x*(3-2*x)
def back(x,s=1.9):
    x=clamp(x)-1; return 1+(s+1)*x**3+s*x*x
def u(f,a,b): return clamp((f-a)/float(b-a))
def pulse(f,a,b,c,d): return sm(u(f,a,b))*(1-sm(u(f,c,d)))
ST={}
for i,n in enumerate(HB): ST[n]=(84+i,1+i*4,'fall')          # drop in at f1,8,15.. then fly out with the old room
for i,n in enumerate(['m_laundry','m_flat','m_strol','m_arm','m_ns','m_dress','m_ward','m_bed']): ST[n]=(78+i*2,None,'x')
ST.update({'cpl':(92,1,'stay'),
 'bed':(None,100,'drop'),
 'crib':(None,178,'drop'),
 'dres':(None,258,'drop'),'pad':(None,276,'pop'),'shel':(None,290,'pop'),
 'clo':(None,346,'drop'),'strol':(None,384,'pop'),
 'glid':(None,436,'drop'),'rug':(None,462,'pop'),'nlamp':(None,470,'pop'),
 'feed':(None,560,'win',642),
 'baby':(None,566,'pop'),'dad':(None,646,'win',704)})
LEDON=556
ENT=17
def gstate(name,f):
    ex,en,kind=ST[name][:3]; Z=Vector((0,0,0)); O=Vector((1,1,1))
    if kind=='fall':
        if f<en: return Z,Vector((0,0,0))
        t=u(f,en,en+12); e=1-back(t,1.2)
        if f>=ex:
            t2=u(f,ex,ex+14); e2=t2*t2
            if t2>=1: return Z,Vector((0,0,0))
            return Vector((0,0,3.0*e2)),O*(1-0.85*e2)
        sq=1+0.12*math.sin(clamp((t-0.7)/0.3)*math.pi) if t>0.7 else 1
        return Vector((0,0,2.2*max(e,0))),Vector((sq,sq,(1/sq)**2 if sq!=1 else 1))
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
SUB=[(DRW,lambda f: Vector((0.38*pulse(f,300,314,330,342),0,0))),
     (GAR,lambda f: Vector((0,0.0,0)))]
def liftang(f): return -math.radians(38)*pulse(f,124,140,160,174)
def garang(f): return -math.radians(100)*pulse(f,372,384,420,432)
def rock(f): return math.radians(6)*math.sin((f-460)/9.0)*sm(u(f,452,470)) if f>452 else 0.0
def camA(az,el,dist,tgt,lens):
    a,e=math.radians(az),math.radians(el); t=Vector(tgt); return (tuple(t+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*dist),tgt,lens)
def mix(p,q,t): return (tuple(Vector(p[0]).lerp(Vector(q[0]),t)),tuple(Vector(p[1]).lerp(Vector(q[1]),t)),p[2]+(q[2]-p[2])*t)
HK0=camA(6,36,3.9,(1.5,1.45,0.55),24); HKa=camA(-22,46,4.7,(1.5,1.4,0.5),26); HKb=camA(-32,52,5.2,(1.5,1.4,0.5),26)
S1a=camA(-40,46,3.0,(2.24,1.95,0.35),28); S1b=camA(-30,50,2.8,(2.24,2.0,0.4),28)
S2a=((0.3,1.15,1.5),(1.2,2.6,0.55),22); S2b=((0.4,1.3,1.4),(1.2,2.6,0.55),22)
S3a=camA(-78,18,3.0,(0.3,1.4,0.9),28); S3b=camA(-68,22,2.8,(0.3,1.4,0.9),28)
S4a=((0.35,1.55,1.5),(1.75,0.3,0.6),22); S4b=((0.45,1.4,1.4),(1.7,0.3,0.6),22)
S5a=((1.35,1.15,1.45),(0.35,2.35,0.65),22); S5b=((1.3,1.3,1.35),(0.35,2.35,0.65),22)
S6a=camA(-150,56,6.2,(1.5,1.55,0.5),30); S6b=camA(-162,62,5.9,(1.5,1.55,0.5),30)
F1=camA(62,14,2.4,(0.45,2.35,0.75),26); F2=camA(70,18,2.2,(0.5,2.4,0.75),26)
D1=((0.75,1.0,2.15),(1.65,2.55,0.45),24); D2=((0.85,1.15,2.05),(1.65,2.55,0.45),24)
TOP=camA(-6,80,7.0,(1.5,1.55,0.3),30); TOPb=camA(0,84,7.3,(1.5,1.55,0.3),30)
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
LED=[OB['nl_moon']]
def hidden(f):
    h={'ceil'}; p=cam_at(f)[0]
    if p[1]<0: h|=set(SOUTH)
    if p[0]>W-0.05: h|=set(EAST)
    if p[0]<0.05: h|=set(WEST)
    if p[1]>L-0.05: h|=set(NORTH)
    return h
cd=bpy.data.cameras.new('cam'); cam=bpy.data.objects.new('cam',cd); sc.collection.objects.link(cam); sc.camera=cam; cd.sensor_fit='VERTICAL'; cd.sensor_height=36; cd.clip_start=0.05; cd.clip_end=100
HN=set(SOUTH)|set(EAST)|set(WEST)|set(NORTH)|{'ceil'}
BASE={o:o.location.copy() for o,_ in SUB}; GB={n:e.location.copy() for n,e in GR.items()}
SKIP=('lift',)
def apply(f):
    for n,e in GR.items():
        if n in SKIP: continue
        off,s=gstate(n,f); e.location=GB[n]+off; e.scale=s
    for o,fn in SUB: o.location=BASE[o]+fn(f)
    GR['strol'].location=GR['strol'].location+Vector((0,0.55*pulse(f,390,404,420,431),0))
    LIFT.rotation_euler=(liftang(f),0,0); GAR.rotation_euler=(0,0,garang(f)); GLD.rotation_euler=(0,rock(f),0)
    p,t,l=cam_at(f); cam.location=p; cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cd.lens=l
    h=hidden(f)
    for n in HN: OB[n].hide_render=(n in h)
def bake(a,b):
    for f in range(a,b+1):
        apply(f)
        for n,e in GR.items():
            if n in SKIP: continue
            e.keyframe_insert('location',frame=f); e.keyframe_insert('scale',frame=f)
        LIFT.keyframe_insert('rotation_euler',frame=f); GAR.keyframe_insert('rotation_euler',frame=f); GLD.keyframe_insert('rotation_euler',frame=f)
        for o,_ in SUB: o.keyframe_insert('location',frame=f)
        cam.keyframe_insert('location',frame=f); cam.keyframe_insert('rotation_euler',frame=f); cd.keyframe_insert('lens',frame=f)
        for n in HN: OB[n].keyframe_insert('hide_render',frame=f)
# ---------- render settings ----------

sc.render.engine='BLENDER_WORKBENCH'; sc.render.fps=FPS; sc.frame_start=1; sc.frame_end=NF
sh=sc.display.shading; sh.light='FLAT'; sh.color_type='VERTEX'; sh.show_shadows=True; sh.shadow_intensity=0.33; sh.show_cavity=True; sh.cavity_type='BOTH'; sh.cavity_ridge_factor=0.6; sh.cavity_valley_factor=1.0; sh.curvature_ridge_factor=0.8; sh.curvature_valley_factor=1.0
sh.show_object_outline=False; sh.show_specular_highlight=True
import os
sc.display.light_direction=eval(os.environ.get('LD','(0.35,0.45,0.82)')); sc.display.shadow_focus=0.25; sc.display.render_aa='8'
sh.use_world_space_lighting=bool(int(os.environ.get('WS','1'))); sh.studiolight_rotate_z=math.radians(float(os.environ.get('RZ','0')))
if os.environ.get('SL'): sh.studio_light=os.environ['SL']
sysp=bpy.context.preferences.system
LCFG=eval(os.environ.get('LCFG','None')) or [((0.4,-0.5,0.77),0.62),((-0.6,-0.3,0.5),0.36),((0.2,0.8,0.4),0.30),((0.7,0.3,0.2),0.30)]
for i,(d,k) in enumerate(LCFG):
    SLx=sysp.solid_lights[i]; SLx.use=True; SLx.direction=Vector((d[0],d[2],-d[1])).normalized(); SLx.diffuse_color=(k,k*0.97,k*0.92); SLx.specular_color=(0.08,0.08,0.08); SLx.smooth=0.6
am=float(os.environ.get('AMB','0.30')); sysp.light_ambient=(am,am,am*1.03)
w=bpy.data.worlds.new('w'); w.color=lin('#3A2E2A')[:3]; sc.world=w
sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'
scale=int(args[-1]) if args and args[-1].isdigit() else 100
sc.render.resolution_x=1080; sc.render.resolution_y=1920; sc.render.resolution_percentage=scale
if args and args[0]=='test':
    sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=90
    for f in [int(x) for x in args[1].split(',')]:
        apply(f); sc.frame_set(f); apply(f); sc.render.filepath=f'/home/claude/interiors/ep07/work/t_{f:04d}.jpg'; bpy.ops.render.render(write_still=True)
elif args and args[0]=='still':
    sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=95; f=int(args[1])
    apply(f); sc.frame_set(f); apply(f); sc.render.filepath=args[2]; bpy.ops.render.render(write_still=True)
elif args and args[0]=='seg':
    a,b=int(args[1]),int(args[2]); bake(a,b); sc.frame_start=a; sc.frame_end=b
    sc.render.image_settings.media_type='VIDEO' if hasattr(sc.render.image_settings,'media_type') else None
    sc.render.image_settings.file_format='FFMPEG'; ff=sc.render.ffmpeg; ff.format='MPEG4'; ff.codec='H264'; ff.constant_rate_factor='PERC_LOSSLESS'; ff.ffmpeg_preset='GOOD'; ff.gopsize=15; ff.audio_codec='NONE'
    sc.render.filepath=args[3]; sc.render.use_file_extension=False
    bpy.ops.render.render(animation=True)
elif args and args[0]=='frames':   # 2026-12-16: Blender's FFMPEG writer segfaults on lavapipe after ~15 frames -> still per frame, encode with ffmpeg
    a,b,d=int(args[1]),int(args[2]),args[3]; os.makedirs(d,exist_ok=True)
    sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGB'
    for f in range(a,b+1):
        out=f'{d}/f_{f:04d}.png'
        if os.path.exists(out): continue
        apply(f); sc.frame_set(f); apply(f); sc.render.filepath=out; bpy.ops.render.render(write_still=True)
