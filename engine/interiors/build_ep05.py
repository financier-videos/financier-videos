# Interiors EP-05 (95 sq ft room shared with a dog: bed on a drawer base with a dog den, fold-down wall desk, wardrobe with a toe-kick food drawer, shoe bench with leash hooks) scene build + bake (Blender 5.3, Workbench). Usage: python build_ep05.py [test f1,f2,.. | still F out.jpg | seg A B out.mp4] [scale%]
import bpy, bmesh, sys, math, os
from mathutils import Vector, Matrix
FPS=30; NF=1440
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


mat('tan','#C98A4B',0.85); mat('ear','#6B4226',0.85); mat('kibble','#8A5A2B',0.9); mat('sage','#8FA98A',0.9); mat('rust','#B5523B',0.8)
# ---------- shell (EP-05: 3.0 x 2.95 x 2.6 m = 95.3 sq ft) ----------
W,L,H=3.0,2.95,2.6; T=0.1
box('floor',(-T,-T,-0.12),(W+2*T,L+2*T,0.12),'floor')
for i in range(1,12): box(f'plank{i}',(0,i*L/12-0.003,0.0),(W,0.006,0.002),'plankline')
box('wallN',(-T,L,0),(W+2*T,T,H),'wall'); box('wallE',(W,-T,0),(T,L+2*T,H),'wall')
# west wall, window y 0.9-1.9, z 0.9-2.1
box('wallW_a',(-T,-T,0),(T,0.9+T,H),'wall'); box('wallW_b',(-T,1.9,0),(T,L-1.9+T,H),'wall'); box('wallW_c',(-T,0.9,0),(T,1.0,0.9),'wall'); box('wallW_d',(-T,0.9,2.1),(T,1.0,0.5),'wall')
box('win_glass',(-0.06,0.9,0.9),(0.02,1.0,1.2),'glass')
for n,(p,s) in {'l':((-0.08,0.9,0.9),(0.06,0.04,1.2)),'r':((-0.08,1.86,0.9),(0.06,0.04,1.2)),'t':((-0.08,0.9,2.06),(0.06,1.0,0.04)),'m':((-0.08,1.38,0.9),(0.06,0.04,1.2))}.items(): box('win_f'+n,p,s,'white')
# south wall, hinged door x 2.1-2.9 (hinge east, swings in; its arc stays empty)
box('wallS_a',(-T,-T,0),(2.1+T,T,H),'wall'); box('wallS_b',(2.9,-T,0),(W-2.9+T,T,H),'wall'); box('wallS_c',(2.1,-T,2.05),(0.8,T,0.55),'wall')
box('door_leaf',(2.1,-0.06,0),(0.8,0.04,2.04),'oak'); box('door_knob',(2.18,-0.02,0.95),(0.05,0.04,0.05),'metal')
box('ceil',(-T,-T,H),(W+2*T,L+2*T,0.08),'wall'); OB['ceil'].display.show_shadows=False
SOUTH=['wallS_a','wallS_b','wallS_c','door_leaf','door_knob']; EAST=['wallE']; NORTH=['wallN']; WEST=['wallW_a','wallW_b','wallW_c','wallW_d','win_glass','win_fl','win_fr','win_ft','win_fm']

# ---------- AFTER ----------
# 1 bed on a 0.55 m base along the north wall: x 1.0-3.0, y 1.55-2.95; full mattress 1.37 x 1.905; head at the east wall
group('pbed',(2.0,2.25,0))
box('pb_top',(1.0,1.55,0.53),(2.0,1.4,0.02),'birch','pbed'); box('pb_w',(1.0,1.55,0),(0.08,1.4,0.53),'birch','pbed')
box('pb_mid',(1.78,1.55,0),(0.08,1.4,0.53),'birch','pbed'); box('pb_back',(1.08,2.3,0),(0.7,0.65,0.53),'birch','pbed')
box('pb_blk',(1.86,1.6,0),(1.14,1.35,0.53),'white','pbed'); box('pb_kick',(1.86,1.6,0),(1.14,0.03,0.05),'dark','pbed')
box('pb_mat',(1.06,1.565,0.55),(1.905,1.37,0.2),'linen','pbed'); box('pb_bl',(1.06,1.55,0.7),(1.3,1.4,0.08),'sage','pbed')
box('pb_pil1',(2.6,1.65,0.75),(0.34,0.55,0.1),'white','pbed'); box('pb_pil2',(2.6,2.3,0.75),(0.34,0.55,0.1),'white','pbed')
box('pb_head',(2.96,1.55,0.55),(0.04,1.4,0.55),'oak','pbed')
DR1=box('pb_d1',(1.9,1.58,0.06),(0.52,1.0,0.22),'white','pbed'); box('pb_d1f',(1.9,1.555,0.06),(0.52,0.025,0.44),'oak',DR1); box('pb_d1c',(1.95,1.62,0.28),(0.42,0.5,0.12),'rust',DR1); box('pb_d1c2',(1.95,2.15,0.28),(0.42,0.38,0.08),'blue',DR1)
DR2=box('pb_d2',(2.46,1.58,0.06),(0.52,1.0,0.22),'white','pbed'); box('pb_d2f',(2.46,1.555,0.06),(0.52,0.025,0.44),'oak',DR2); box('pb_d2c',(2.5,1.62,0.28),(0.44,0.5,0.1),'linen',DR2); box('pb_d2c2',(2.5,2.15,0.28),(0.44,0.38,0.12),'mint',DR2)
# 2 dog den inside the base: x 1.08-1.78, y 1.55-2.3, h 0.53
group('den',(1.43,1.95,0)); box('dn_in',(1.08,1.6,0.0),(0.7,0.7,0.005),'inner','den'); box('dn_cush',(1.12,1.62,0.005),(0.62,0.64,0.08),'sage','den'); box('dn_name',(1.28,1.548,0.42),(0.3,0.01,0.07),'yellow','den')
# 3 fold-down desk on the south wall: cabinet x 0.35-1.35, y 0-0.18, z 0.75-1.55; flap hinged at (y 0.18, z 0.75)
group('wdesk',(0.85,0.09,1.15))
box('wd_bk',(0.35,0.0,0.75),(1.0,0.02,0.8),'inner','wdesk'); box('wd_l',(0.35,0.0,0.75),(0.02,0.18,0.8),'white','wdesk'); box('wd_r',(1.33,0.0,0.75),(0.02,0.18,0.8),'white','wdesk')
box('wd_t',(0.35,0.0,1.53),(1.0,0.18,0.02),'white','wdesk'); box('wd_b',(0.35,0.0,0.73),(1.0,0.18,0.02),'white','wdesk'); box('wd_sh',(0.37,0.02,1.15),(0.96,0.15,0.02),'white','wdesk')
for i,c in enumerate(['blue','coral','mint','yellow','dark']): box(f'wd_bk{i}',(0.45+i*0.06,0.03,1.17),(0.04,0.12,0.24),c,'wdesk')
box('wd_lap',(0.9,0.04,0.8),(0.3,0.02,0.22),'dark','wdesk')
FL=group('flap',(0.85,0.18,0.75)); par(FL,'wdesk')
box('fl_p',(0.36,0.18,0.73),(0.98,0.58,0.02),'birch','flap'); box('fl_m',(0.5,0.4,0.75),(0.08,0.08,0.008),'coral','flap'); box('fl_n',(1.05,0.3,0.75),(0.16,0.12,0.006),'yellow','flap')
box('fl_a1',(0.38,0.18,0.62),(0.02,0.4,0.02),'metal','flap'); box('fl_a2',(1.32,0.18,0.62),(0.02,0.4,0.02),'metal','flap')
group('stool',(0.85,0.95,0)); cyl('st_s',(0.85,0.95,0.45),0.17,0.05,'rust','stool'); cyl('st_l',(0.85,0.95,0.22),0.025,0.44,'metal','stool'); cyl('st_b',(0.85,0.95,0.02),0.16,0.03,'dark','stool')
# 4 wardrobe in the NW corner: x 0-1.0, y 2.35-2.95, to the ceiling, 2 hinged doors (swing south into empty floor); toe-kick drawer for dog food
group('ward',(0.5,2.65,0))
box('wa_body',(0,2.37,0.1),(1.0,0.58,H-0.1),'white','ward'); box('wa_seam',(0.495,2.355,0.12),(0.01,0.02,H-0.14),'dark','ward')
box('wa_h1',(0.43,2.34,1.0),(0.02,0.02,0.35),'metal','ward'); box('wa_h2',(0.55,2.34,1.0),(0.02,0.02,0.35),'metal','ward'); box('wa_kick',(0,2.4,0),(1.0,0.55,0.1),'dark','ward')
TK=box('tk_dr',(0.04,2.37,0.01),(0.92,0.5,0.015),'white','ward'); box('tk_f',(0.04,2.35,0.01),(0.92,0.02,0.085),'oak',TK)
box('tk_bin',(0.1,2.42,0.025),(0.35,0.4,0.07),'kibble',TK); box('tk_bowl',(0.55,2.45,0.025),(0.22,0.22,0.05),'blue',TK); box('tk_bone',(0.82,2.5,0.025),(0.1,0.25,0.04),'linen',TK)
# 5 shoe bench by the door: x 1.45-2.05, y 0-0.38, seat 0.45; leash hooks above
group('bench',(1.75,0.19,0))
box('be_body',(1.45,0.0,0.0),(0.6,0.38,0.42),'white','bench'); box('be_seat',(1.44,0.0,0.42),(0.62,0.4,0.04),'birch','bench'); box('be_sh',(1.47,0.02,0.18),(0.56,0.36,0.02),'white','bench')
group('shoes',(1.75,0.25,0.05))
for i,c in enumerate(['dark','rust','blue']): box(f'sh{i}',(1.5+i*0.17,0.1,0.02),(0.12,0.26,0.08),c,'shoes'); box(f'shu{i}',(1.5+i*0.17,0.1,0.21),(0.12,0.26,0.07),['linen','dark','coral'][i],'shoes')
group('hooks',(1.75,0.03,1.65))
for i in range(3): box(f'hk{i}',(1.55+i*0.18,0.0,1.6),(0.03,0.08,0.03),'metal','hooks')
box('leash',(1.56,0.075,1.15),(0.015,0.015,0.46),'rust','hooks'); box('cap',(1.9,0.04,1.4),(0.2,0.12,0.12),'blue','hooks')
# rug, plant, wall art
group('rug',(1.5,1.05,0)); box('rug_o',(0.8,0.7,0.0),(1.4,0.75,0.012),'rust','rug'); box('rug_d',(0.92,0.8,0.012),(1.16,0.55,0.002),'linen','rug')
group('plant',(2.72,1.0,0)); cyl('pl_pot',(2.72,1.0,0.17),0.13,0.34,'white','plant'); ball('pl_a',(2.72,1.0,0.6),0.25,'plant','plant')
# dog builder (medium dog, our own simple model)
def dog(g,base,face='E',lie=False,s=1.0):
    group(g,base); x,y,z=base; dx,dy={'E':(1,0),'W':(-1,0),'S':(0,-1),'N':(0,1)}[face]
    def P(a,b,c): return (x+a*dx-b*dy, y+a*dy+b*dx, z+c)
    def S(a,b,c): return (a if dx else b, b if dx else a, c)
    if lie:
        bz=0.02; box(g+'_b',tuple(Vector(P(0,0,bz+0.08))-Vector(S(0.23*s,0.1*s,0.08*s))),S(0.46*s,0.2*s,0.16*s),'tan',g)
        ball(g+'_h',P(0.27*s,0,0.2*s),0.085*s,'tan',g); box(g+'_sn',tuple(Vector(P(0.36*s,0,0.17*s))-Vector(S(0.04*s,0.035*s,0.03*s))),S(0.08*s,0.07*s,0.06*s),'tan',g)
        for k in (-1,1): box(f'{g}_e{k}',tuple(Vector(P(0.25*s,k*0.075*s,0.19*s))-Vector(S(0.03*s,0.01*s,0.06*s))),S(0.06*s,0.02*s,0.12*s),'ear',g)
        box(g+'_p',tuple(Vector(P(0.33*s,0,0.04*s))-Vector(S(0.06*s,0.07*s,0.03*s))),S(0.12*s,0.14*s,0.06*s),'tan',g)
        box(g+'_t',tuple(Vector(P(-0.3*s,0.06*s,0.05*s))-Vector(S(0.09*s,0.015*s,0.015*s))),S(0.18*s,0.03*s,0.03*s),'ear',g)
    else:
        for a in (-0.16,0.16):
            for b in (-0.06,0.06): cyl(f'{g}_l{a}{b}',P(a*s,b*s,0.12*s),0.03*s,0.24*s,'tan',g)
        box(g+'_b',tuple(Vector(P(0,0,0.33*s))-Vector(S(0.23*s,0.1*s,0.1*s))),S(0.46*s,0.2*s,0.2*s),'tan',g)
        ball(g+'_h',P(0.27*s,0,0.5*s),0.1*s,'tan',g); box(g+'_sn',tuple(Vector(P(0.37*s,0,0.46*s))-Vector(S(0.05*s,0.04*s,0.035*s))),S(0.1*s,0.08*s,0.07*s),'tan',g)
        ball(g+'_no',P(0.42*s,0,0.48*s),0.02*s,'dark',g)
        for k in (-1,1): box(f'{g}_e{k}',tuple(Vector(P(0.25*s,k*0.09*s,0.47*s))-Vector(S(0.03*s,0.01*s,0.07*s))),S(0.06*s,0.02*s,0.14*s),'ear',g)
        box(g+'_t',tuple(Vector(P(-0.27*s,0,0.48*s))-Vector(S(0.015*s,0.015*s,0.08*s))),S(0.03*s,0.03*s,0.16*s),'tan',g)
        box(g+'_col',tuple(Vector(P(0.2*s,0,0.42*s))-Vector(S(0.02*s,0.11*s,0.03*s))),S(0.04*s,0.22*s,0.06*s),'rust',g)
    return GR[g]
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
    box(g+'_th',(x+(0 if d[0]>=0 else -0.3*s) if d[0] else x-0.1*s, y+(0 if d[1]>=0 else -0.3*s) if d[1] else y-0.1*s, z),th,'pants',g)
    return GR[g]
group('man',(2.45,1.15,0)); kid('pm',(2.45,1.15,0),1.75,'rust','man')
dog('dog0',(1.9,0.75,0),'W')                 # before: next to the owner
dog('dog_den',(1.42,1.95,0.085),'S',lie=True,s=0.95)   # in the den
skid('work',(0.85,0.98,0.47),'rust','S',1.45)         # 8 AM at the fold-down desk
dog('dog_work',(1.42,1.62,0.0),'S',lie=True,s=0.95)  # head out of the den while he works
group('man2',(2.45,0.7,0)); kid('pm2',(2.45,0.7,0),1.75,'blue','man2')
dog('dog_walk',(1.75,0.75,0),'S')             # 6 PM: by the bench, leash time
dog('dog_bed',(2.55,2.0,0.75),'W',lie=True,s=0.95)   # night: he takes the bed
dog('dog_den2',(1.42,1.95,0.085),'S',lie=True,s=0.95)  # night: first he goes to his den
LED=[box('led_bed',(1.1,1.555,0.02),(0.66,0.02,0.02),'led'),box('led_dk',(0.4,0.02,1.5),(0.9,0.03,0.02),'led'),box('led_be',(1.47,0.38,0.4),(0.56,0.02,0.02),'led')]
# ---------- BEFORE: bed in the middle, dog crate, desk at the window, dresser, boxes, shoes (leave at the clear) ----------
group('m_bed',(1.45,1.9,0)); box('mB_fr',(0.7,0.85,0),(1.5,2.05,0.3),'oak','m_bed'); box('mB_mat',(0.74,0.89,0.3),(1.42,1.95,0.18),'linen','m_bed'); box('mB_bl',(0.73,0.85,0.42),(1.44,1.2,0.1),'blue','m_bed'); box('mB_hb',(0.7,2.82,0.3),(1.5,0.08,0.6),'oak','m_bed')
group('m_crate',(2.6,2.3,0)); box('mc_f',(2.3,1.95,0),(0.6,0.9,0.02),'dark','m_crate'); box('mc_t',(2.3,1.95,0.62),(0.6,0.9,0.02),'metal','m_crate')
for i in range(7): box(f'mc_b{i}',(2.3,1.95+i*0.148,0.02),(0.02,0.012,0.6),'metal','m_crate'); box(f'mc_c{i}',(2.88,1.95+i*0.148,0.02),(0.02,0.012,0.6),'metal','m_crate')
for i in range(5): box(f'mc_d{i}',(2.3+i*0.145,1.95,0.02),(0.012,0.02,0.6),'metal','m_crate')
group('m_desk',(0.3,1.4,0)); box('mD_t',(0.0,0.85,0.72),(0.6,1.1,0.04),'oak','m_desk'); box('mD_l1',(0.0,0.85,0),(0.6,0.04,0.72),'oak','m_desk'); box('mD_l2',(0.0,1.91,0),(0.6,0.04,0.72),'oak','m_desk'); box('mD_mon',(0.1,1.2,0.76),(0.05,0.5,0.32),'dark','m_desk')
group('m_dress',(0.45,0.3,0)); box('mDr_b',(0.0,0.08,0),(0.9,0.45,0.85),'oak','m_dress'); box('mDr_t1',(0.1,0.12,0.85),(0.3,0.25,0.2),'card','m_dress')
group('m_boxes',(1.3,0.35,0)); box('mb1',(1.0,0.05,0),(0.55,0.5,0.45),'card','m_boxes'); box('mb2',(1.05,0.1,0.45),(0.45,0.4,0.35),'card','m_boxes'); box('mb3',(1.6,0.05,0),(0.4,0.35,0.3),'card','m_boxes')
group('m_shoes',(2.4,0.95,0))
for i,(px,py,c) in enumerate([(2.2,0.9,'dark'),(2.45,0.85,'rust'),(2.3,1.08,'blue'),(2.55,1.05,'linen')]): box(f'ms{i}',(px,py,0),(0.12,0.26,0.08),c,'m_shoes')
group('m_dbed',(2.55,0.45,0)); cyl('mdb',(2.55,0.45,0.06),0.3,0.12,'sage','m_dbed')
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

# ---------- timeline ----------
def clamp(x): return max(0.0,min(1.0,x))
def sm(x): x=clamp(x); return x*x*(3-2*x)
def back(x,s=1.9):
    x=clamp(x)-1; return 1+(s+1)*x**3+s*x*x
def u(f,a,b): return clamp((f-a)/float(b-a))
def pulse(f,a,b,c,d): return sm(u(f,a,b))*(1-sm(u(f,c,d)))
# (exit, enter, kind[, leave])
ST={'m_shoes':(100,None,'x'),'m_dbed':(102,None,'x'),'m_boxes':(104,None,'x'),'m_dress':(107,None,'x'),'m_desk':(110,None,'x'),'m_crate':(113,None,'x'),'m_bed':(116,None,'x'),
 'man':(118,1,'stay'),'dog0':(118,1,'stay'),
 'pbed':(None,128,'drop'),'den':(None,300,'pop'),'dog_den':(None,330,'win',902),
 'wdesk':(None,412,'drop'),'stool':(None,505,'pop'),
 'ward':(None,572,'drop'),'bench':(None,712,'drop'),'shoes':(None,750,'pop'),'hooks':(None,772,'pop'),
 'rug':(None,852,'pop'),'plant':(None,866,'drop'),
 'work':(None,912,'win',1008),'dog_work':(None,912,'win',1008),
 'man2':(None,1020,'win',1118),'dog_walk':(None,1026,'win',1118),
 'dog_den2':(None,1130,'win',1196),'dog_bed':(None,1206,'win',1300)}
LEDON=880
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
SUB=[(DR1,lambda f: Vector((0,-0.45*pulse(f,196,214,244,262),0))),
     (DR2,lambda f: Vector((0,-0.45*pulse(f,204,222,248,264),0))),
     (TK,lambda f: Vector((0,-0.42*pulse(f,628,646,690,708),0)))]
def flapopen(f): return pulse(f,466,496,1012,1040)   # 1 = desk open
def camA(az,el,dist,tgt,lens):
    a,e=math.radians(az),math.radians(el); t=Vector(tgt); return (tuple(t+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*dist),tgt,lens)
def mix(p,q,t): return (tuple(Vector(p[0]).lerp(Vector(q[0]),t)),tuple(Vector(p[1]).lerp(Vector(q[1]),t)),p[2]+(q[2]-p[2])*t)
HKa=camA(-28,58,6.6,(1.5,1.47,0.45),30); HKb=camA(-36,54,6.0,(1.5,1.47,0.5),30)
S1a=camA(12,24,5.0,(2.0,1.9,0.55),28); S1b=camA(24,28,4.6,(2.0,1.9,0.55),28)
S2a=camA(-14,14,4.0,(1.43,1.75,0.3),28); S2b=camA(-4,18,3.6,(1.43,1.75,0.32),28)
S3a=((1.7,2.5,1.75),(0.85,0.15,0.95),20); S3b=((1.45,2.2,1.6),(0.85,0.15,0.95),20)
S4a=((0.45,0.55,1.35),(0.5,2.3,0.25),20); S4b=((0.5,0.85,1.15),(0.5,2.3,0.2),20)
S5a=((2.4,2.0,1.7),(1.75,0.2,0.6),20); S5b=((2.2,1.7,1.5),(1.75,0.2,0.6),20)
S6a=camA(38,56,6.2,(1.5,1.47,0.6),30); S6b=camA(24,62,5.8,(1.5,1.47,0.6),30)
K1=((2.7,1.25,1.45),(0.95,0.85,0.6),19); K2=((2.5,1.1,1.35),(0.95,0.85,0.6),19)
G1=((0.45,2.2,1.8),(2.0,0.45,0.75),22); G2=((0.6,2.0,1.7),(2.0,0.45,0.75),22)
N1=camA(18,50,5.2,(1.9,2.0,0.6),28); N2=camA(26,46,4.3,(2.1,2.0,0.65),30)
TOP=camA(-6,80,7.0,(1.5,1.47,0.3),30); TOPb=camA(0,84,7.3,(1.5,1.47,0.3),30)
def cam_at(f):
    if os.environ.get('CAMT'): return eval(os.environ['CAMT'])
    if f<=124: return mix(HKa,HKb,sm(u(f,1,124)))
    if f<=268: return mix(S1a,S1b,sm(u(f,125,268)))
    if f<=405: return mix(S2a,S2b,sm(u(f,269,405)))
    if f<=565: return mix(S3a,S3b,sm(u(f,406,565)))
    if f<=705: return mix(S4a,S4b,sm(u(f,566,705)))
    if f<=845: return mix(S5a,S5b,sm(u(f,706,845)))
    if f<=905: return mix(S6a,S6b,sm(u(f,846,905)))
    if f<=1014: return mix(K1,K2,sm(u(f,906,1014)))
    if f<=1124: return mix(G1,G2,sm(u(f,1015,1124)))
    if f<=1305: return mix(N1,N2,sm(u(f,1125,1305)))
    return mix(TOP,TOPb,sm(u(f,1306,NF)))
def hidden(f):
    h={'ceil'}; p=cam_at(f)[0]
    if p[1]<0: h|=set(SOUTH)
    if p[0]>W-0.05: h|=set(EAST)
    if p[0]<0.05: h|=set(WEST)
    if p[1]>L-0.05: h|=set(NORTH)
    if f<LEDON or os.environ.get('NOLED'): h|={o.name for o in LED}
    return h
cd=bpy.data.cameras.new('cam'); cam=bpy.data.objects.new('cam',cd); sc.collection.objects.link(cam); sc.camera=cam; cd.sensor_fit='VERTICAL'; cd.sensor_height=36; cd.clip_start=0.05; cd.clip_end=100
HN=set(SOUTH)|set(EAST)|set(WEST)|set(NORTH)|{'ceil'}|{o.name for o in LED}
BASE={o:o.location.copy() for o,_ in SUB}; GB={n:e.location.copy() for n,e in GR.items()}
def apply(f):
    for n,e in GR.items():
        if n=='flap': continue
        off,s=gstate(n,f); e.location=GB[n]+off; e.scale=s
    for o,fn in SUB: o.location=BASE[o]+fn(f)
    FL.rotation_euler=(math.radians(90)*(1-flapopen(f)),0,0)
    p,t,l=cam_at(f); cam.location=p; cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cd.lens=l
    h=hidden(f)
    for n in HN: OB[n].hide_render=(n in h)
def bake(a,b):
    for f in range(a,b+1):
        apply(f)
        for n,e in GR.items():
            if n=='flap': continue
            e.keyframe_insert('location',frame=f); e.keyframe_insert('scale',frame=f)
        FL.keyframe_insert('rotation_euler',frame=f)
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
w=bpy.data.worlds.new('w'); w.color=lin('#1D2D50')[:3]; sc.world=w
sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'
scale=int(args[-1]) if args and args[-1].isdigit() else 100
sc.render.resolution_x=1080; sc.render.resolution_y=1920; sc.render.resolution_percentage=scale
if args and args[0]=='test':
    sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=90
    for f in [int(x) for x in args[1].split(',')]:
        apply(f); sc.frame_set(f); apply(f); sc.render.filepath=f'/home/claude/interiors/ep05/work/t_{f:04d}.jpg'; bpy.ops.render.render(write_still=True)
elif args and args[0]=='still':
    sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=95; f=int(args[1])
    apply(f); sc.frame_set(f); apply(f); sc.render.filepath=args[2]; bpy.ops.render.render(write_still=True)
elif args and args[0]=='seg':
    a,b=int(args[1]),int(args[2]); bake(a,b); sc.frame_start=a; sc.frame_end=b
    sc.render.image_settings.media_type='VIDEO' if hasattr(sc.render.image_settings,'media_type') else None
    sc.render.image_settings.file_format='FFMPEG'; ff=sc.render.ffmpeg; ff.format='MPEG4'; ff.codec='H264'; ff.constant_rate_factor='PERC_LOSSLESS'; ff.ffmpeg_preset='GOOD'; ff.gopsize=15; ff.audio_codec='NONE'
    sc.render.filepath=args[3]; sc.render.use_file_extension=False
    bpy.ops.render.render(animation=True)
