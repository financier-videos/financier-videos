# Interiors EP-03 (3 kids, one 90 sq ft room: bunk + corner loft bed + desk for three) scene build + bake (Blender 5.3, Workbench). Usage: python build_ep03.py [test f1,f2,.. | still F out.jpg | seg A B out.mp4] [scale%]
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


# ---------- shell (EP-03: 2.9 x 2.9 x 2.7 m = 90.5 sq ft) ----------
W,L,H=2.9,2.9,2.7; T=0.1
box('floor',(-T,-T,-0.12),(W+2*T,L+2*T,0.12),'floor')
for i in range(1,10): box(f'plank{i}',(0,i*L/10-0.003,0.0),(W,0.006,0.002),'plankline')
box('wallW',(-T,-T,0),(T,L+2*T,H),'wall'); box('wallN',(-T,L,0),(W+2*T,T,H),'wall')
# east wall, window y 1.05-1.75, z 0.9-2.2
box('wallE_a',(W,-T,0),(T,1.05+T,H),'wall'); box('wallE_b',(W,1.75,0),(T,L-1.75+T,H),'wall'); box('wallE_c',(W,1.05,0),(T,0.7,0.9),'wall'); box('wallE_d',(W,1.05,2.2),(T,0.7,0.5),'wall')
box('win_glass',(W+0.04,1.05,0.9),(0.02,0.7,1.3),'glass')
for n,(p,s) in {'l':((W+0.02,1.05,0.9),(0.06,0.04,1.3)),'r':((W+0.02,1.71,0.9),(0.06,0.04,1.3)),'t':((W+0.02,1.05,2.16),(0.06,0.7,0.04)),'m':((W+0.02,1.38,0.9),(0.06,0.04,1.3))}.items(): box('win_f'+n,p,s,'white')
# south wall, door x 1.95-2.75
box('wallS_a',(-T,-T,0),(1.95+T,T,H),'wall'); box('wallS_b',(2.75,-T,0),(W-2.75+T,T,H),'wall'); box('wallS_c',(1.95,-T,2.05),(0.8,T,0.65),'wall'); box('door_leaf',(1.95,-0.07,0),(0.8,0.04,2.05),'white'); box('door_knob',(2.03,-0.03,1.0),(0.05,0.05,0.05),'metal')
box('ceil',(-T,-T,H),(W+2*T,L+2*T,0.08),'wall'); OB['ceil'].display.show_shadows=False
SOUTH=['wallS_a','wallS_b','wallS_c','door_leaf','door_knob']; EAST=['wallE_a','wallE_b','wallE_c','wallE_d','win_glass','win_fl','win_fr','win_ft','win_fm']; WEST=['wallW']; NORTH=['wallN']

# ---------- AFTER furniture ----------
# 1 bunk on the west wall: x 0-0.95, y 0.9-2.9; lower deck top 0.42 (drawers under it), upper deck top 1.55
group('bunk',(0.475,1.9,0))
for i,(x,y) in enumerate([(0.0,0.9),(0.88,0.9),(0.0,2.83),(0.88,2.83)]): box(f'bk_post{i}',(x,y,0),(0.07,0.07,2.02),'birch','bunk')
box('bk_low',(0,0.9,0.38),(0.95,2.0,0.04),'birch','bunk'); box('bk_lowE',(0.9,0.9,0.05),(0.05,2.0,0.33),'white','bunk')
box('bk_up',(0,0.9,1.51),(0.95,2.0,0.04),'birch','bunk'); box('bk_upE',(0.9,0.9,1.39),(0.05,2.0,0.12),'birch','bunk'); box('bk_upS',(0,0.9,1.39),(0.95,0.05,0.12),'birch','bunk')
box('bk_endS',(0,0.9,0.42),(0.95,0.04,0.36),'birch','bunk'); box('bk_endN',(0,2.86,0.42),(0.95,0.04,0.5),'birch','bunk')
group('bed_blue',(0.47,1.9,0.42)); box('bb_mat',(0.03,0.95,0.42),(0.86,1.9,0.15),'linen','bed_blue'); box('bb_bl',(0.02,0.94,0.47),(0.88,1.25,0.12),'blue','bed_blue'); box('bb_pil',(0.15,2.45,0.57),(0.6,0.33,0.09),'white','bed_blue')
group('bed_yel',(0.47,1.9,1.55)); box('by_mat',(0.03,0.95,1.55),(0.86,1.9,0.15),'linen','bed_yel'); box('by_bl',(0.02,0.94,1.6),(0.88,1.25,0.12),'yellow','bed_yel'); box('by_pil',(0.15,2.45,1.7),(0.6,0.33,0.09),'white','bed_yel')
group('rail_w',(0.92,1.9,1.55))
box('rw_top',(0.9,1.38,1.98),(0.05,1.52,0.04),'birch','rail_w'); box('rw_mid',(0.91,1.38,1.78),(0.03,1.52,0.03),'birch','rail_w'); box('rw_p',(0.9,1.38,1.55),(0.05,0.05,0.45),'birch','rail_w')
box('rw_s',(0,0.9,1.98),(0.95,0.04,0.04),'birch','rail_w')
group('ladder1',(0.98,1.12,0))
box('l1_a',(0.95,0.92,0),(0.04,0.04,1.98),'white','ladder1'); box('l1_b',(0.95,1.3,0),(0.04,0.04,1.98),'white','ladder1')
for i in range(5): box(f'l1_r{i}',(0.955,0.92,0.32+i*0.3),(0.03,0.42,0.03),'white','ladder1')
# 2 third bed turns the corner: x 0.95-2.9, y 1.95-2.9, deck top 1.55
group('nbed',(1.92,2.42,0))
box('nb_deck',(0.95,1.95,1.51),(1.95,0.95,0.04),'birch','nbed'); box('nb_beamS',(0.95,1.95,1.39),(1.95,0.05,0.12),'birch','nbed')
box('nb_post',(2.8,1.95,0),(0.07,0.07,1.51),'birch','nbed'); box('nb_wallbar',(0.95,2.85,1.39),(1.95,0.05,0.12),'birch','nbed')
group('bed_cor',(1.92,2.42,1.55)); box('bc_mat',(1.0,2.0,1.55),(1.85,0.86,0.15),'linen','bed_cor'); box('bc_bl',(0.99,1.99,1.6),(1.2,0.88,0.12),'coral','bed_cor'); box('bc_pil',(2.45,2.12,1.7),(0.33,0.6,0.09),'white','bed_cor')
group('rail_n',(1.9,1.97,1.55))
box('rn_top',(0.95,1.94,1.98),(1.55,0.04,0.04),'birch','rail_n'); box('rn_mid',(0.95,1.945,1.78),(1.55,0.03,0.03),'birch','rail_n'); box('rn_p',(2.45,1.94,1.55),(0.05,0.04,0.45),'birch','rail_n')
group('ladder2',(2.68,1.9,0))
box('l2_a',(2.5,1.88,0),(0.04,0.04,1.98),'white','ladder2'); box('l2_b',(2.84,1.88,0),(0.04,0.04,1.98),'white','ladder2')
for i in range(5): box(f'l2_r{i}',(2.5,1.885,0.32+i*0.3),(0.38,0.03,0.03),'white','ladder2')
# 3 desk for three under the coral bed + three chairs + shelf on the north wall
group('desk',(1.77,2.62,0.72))
box('dk_top',(1.0,2.35,0.72),(1.4,0.55,0.03),'birch','desk'); box('dk_l1',(1.0,2.35,0),(0.03,0.55,0.72),'white','desk'); box('dk_l2',(2.37,2.35,0),(0.03,0.55,0.72),'white','desk')
for i,(x,c) in enumerate([(1.12,'blue'),(1.55,'yellow'),(1.98,'coral')]):
    box(f'dk_pad{i}',(x,2.45,0.75),(0.3,0.25,0.006),c,'desk')
CH=[]
for i,(x,c) in enumerate([(1.27,'blue'),(1.7,'yellow'),(2.13,'coral')]):
    group(f'ch{i}',(x,2.08,0)); cyl(f'ch{i}_leg',(x,2.08,0.2),0.03,0.4,'metal',f'ch{i}'); cyl(f'ch{i}_seat',(x,2.08,0.43),0.17,0.05,c,f'ch{i}')
group('nshelf',(1.7,2.82,1.1))
box('ns_b',(1.0,2.72,1.12),(1.4,0.18,0.025),'birch','nshelf')
group('nshelf_items',(1.7,2.82,1.15))
bk=['blue','yellow','coral','mint','linen','dark']
x=1.05
for i in range(11):
    w=0.04+0.012*((i*5)%3); h=0.15+0.025*((i*7)%3); box(f'ns_k{i}',(x,2.74,1.145),(w,0.15,h),bk[i%6],'nshelf_items'); x+=w+0.012
    if i==5: x+=0.18
ball('ns_globe',(1.52,2.81,1.22),0.07,'mint','nshelf_items')
LED=[box('led_low',(0.05,0.95,1.36),(0.8,0.03,0.025),'led'),box('led_up',(0.05,2.83,1.9),(0.4,0.03,0.025),'led'),box('led_n',(1.0,2.86,1.43),(1.35,0.03,0.025),'led'),box('led_dk',(1.0,2.38,1.47),(1.38,0.03,0.025),'led')]
# 4 drawers under the lower bunk (open east)
group('drawers',(0.46,1.9,0.2)); DRW=[]
for i,(c) in enumerate(['blue','yellow','coral']):
    y=1.40+i*0.49
    d=box(f'dr{i}',(0.05,y,0.06),(0.84,0.47,0.3),'white','drawers'); box(f'dr{i}_f',(0.885,y,0.06),(0.02,0.47,0.3),c,d); box(f'dr{i}_in',(0.08,y+0.03,0.31),(0.78,0.41,0.03),'inner',d)
    box(f'dr{i}_h',(0.905,y+0.14,0.26),(0.015,0.19,0.025),'white',d); box(f'dr{i}_s',(0.25,y+0.08,0.33),(0.3,0.3,0.05),c,d); box(f'dr{i}_s2',(0.6,y+0.1,0.33),(0.2,0.25,0.04),'linen',d); DRW.append(d)
box('dr_cube',(0.05,0.93,0.06),(0.84,0.43,0.3),'birch','drawers')
# 5 closet to the ceiling in the SW corner: x 0-0.6, y 0-0.9, doors facing east
group('ward',(0.3,0.45,0))
box('wa_back',(0,0,0),(0.03,0.9,H),'white','ward'); box('wa_s',(0,0,0),(0.6,0.02,H),'white','ward'); box('wa_n',(0,0.88,0),(0.6,0.02,H),'white','ward'); box('wa_top',(0,0,H-0.02),(0.6,0.9,0.02),'white','ward'); box('wa_bot',(0,0,0),(0.6,0.9,0.08),'white','ward')
box('wa_in',(0.03,0.02,0.08),(0.012,0.86,H-0.1),'inner','ward'); box('wa_rail',(0.28,0.02,1.7),(0.025,0.86,0.025),'metal','ward')
cl=['blue','yellow','coral','mint','linen','blue','coral','yellow']
for i in range(8): box(f'wa_c{i}',(0.08,0.06+i*0.1,0.95),(0.42,0.05,0.72),cl[i],'ward')
for i,z in enumerate([0.45,2.05,2.35]): box(f'wa_sh{i}',(0.03,0.02,z),(0.55,0.86,0.02),'white','ward')
for i,c in enumerate(['blue','yellow','coral']): box(f'wa_bx{i}',(0.08,0.05+i*0.28,2.07),(0.45,0.25,0.22),c,'ward'); box(f'wa_lb{i}',(0.08,0.05+i*0.28,0.1),(0.45,0.25,0.3),c,'ward')
WD1=box('wa_d1',(0.58,0.02,0.06),(0.02,0.43,H-0.08),'mint','ward',origin=(0.59,0.02,0.06)); box('wa_d1h',(0.6,0.38,1.0),(0.012,0.03,0.5),'white',WD1)
WD2=box('wa_d2',(0.58,0.45,0.06),(0.02,0.43,H-0.08),'mint','ward',origin=(0.59,0.88,0.06)); box('wa_d2h',(0.6,0.5,1.0),(0.012,0.03,0.5),'white',WD2)
# 6 window seat with three toy bins: x 2.45-2.9, y 0.95-1.85
group('seat',(2.67,1.4,0))
box('se_body',(2.45,0.95,0),(0.45,0.9,0.42),'white','seat'); box('se_top',(2.43,0.93,0.42),(0.47,0.94,0.03),'birch','seat')
group('cush',(2.67,1.4,0.45)); box('se_cush',(2.47,0.97,0.45),(0.41,0.86,0.08),'mint','cush'); box('se_pil1',(2.75,1.0,0.53),(0.12,0.3,0.24),'yellow','cush'); box('se_pil2',(2.75,1.5,0.53),(0.12,0.3,0.24),'coral','cush')
BIN=[]
for i,c in enumerate(['blue','yellow','coral']):
    y=0.98+i*0.29; b=box(f'bin{i}',(2.47,y,0.05),(0.4,0.27,0.3),c,'seat'); box(f'bin{i}_t',(2.5,y+0.04,0.34),(0.22,0.19,0.06),['yellow','coral','blue'][i],b); BIN.append(b)
# 7 rug, plant, teddy
group('rug',(1.65,1.2,0)); box('rug_o',(1.1,0.6,0.0),(1.15,1.2,0.012),'mint','rug'); box('rug_d',(1.3,0.8,0.012),(0.75,0.8,0.002),'linen','rug')
group('plant',(1.45,0.2,0)); cyl('pl_pot',(1.45,0.2,0.15),0.12,0.3,'white','plant'); ball('pl_a',(1.45,0.2,0.52),0.22,'plant','plant')
group('teddy',(0.45,2.55,0.6)); ball('td_b',(0.45,2.55,0.68),0.1,'card','teddy'); ball('td_h',(0.45,2.55,0.82),0.07,'card','teddy')
# ---------- BEFORE: three beds filling the floor (leave at the clear) ----------
group('m_bedA',(0.45,1.9,0)); box('mA_fr',(0,0.95,0),(0.9,1.95,0.28),'oak','m_bedA'); box('mA_mat',(0.03,0.98,0.28),(0.84,1.89,0.15),'linen','m_bedA'); box('mA_bl',(0.02,1.0,0.36),(0.86,1.1,0.09),'blue','m_bedA')
group('m_bedB',(1.9,2.45,0)); box('mB_fr',(0.95,2.0,0),(1.9,0.9,0.28),'oak','m_bedB'); box('mB_mat',(0.98,2.03,0.28),(1.84,0.84,0.15),'linen','m_bedB'); box('mB_bl',(1.0,2.02,0.36),(1.1,0.86,0.09),'coral','m_bedB')
group('m_bedC',(1.55,1.2,0)); box('mC_mat',(1.1,0.42,0),(0.88,1.52,0.16),'linen','m_bedC'); box('mC_bl',(1.12,0.6,0.16),(0.84,0.9,0.08),'yellow','m_bedC')
group('m_dress',(2.62,1.3,0)); box('mD_b',(2.4,1.0,0),(0.5,0.6,0.8),'oak','m_dress'); box('mD_t1',(2.45,1.05,0.8),(0.3,0.25,0.18),'card','m_dress'); box('mD_t2',(2.5,1.35,0.8),(0.25,0.2,0.1),'blue','m_dress')
group('m_boxes',(0.35,0.45,0)); box('mb1',(0.02,0.05,0),(0.6,0.5,0.45),'card','m_boxes'); box('mb2',(0.07,0.1,0.45),(0.5,0.4,0.38),'card','m_boxes'); box('mb3',(0.02,0.58,0),(0.5,0.32,0.3),'card','m_boxes')
group('m_toys',(1.4,0.9,0)); ball('mt1',(2.25,1.2,0.12),0.12,'coral','m_toys'); box('mt2',(1.0,0.2,0),(0.25,0.25,0.25),'yellow','m_toys'); box('mt3',(1.3,0.15,0),(0.2,0.2,0.2),'blue','m_toys'); box('mt4',(2.15,1.85,0),(0.4,0.12,0.1),'mint','m_toys')
cyl('mt5',(0.8,2.2,0.45),0.15,0.04,'yellow','m_toys'); box('mt6',(1.6,0.3,0),(0.35,0.22,0.12),'coral','m_toys')
# kids: three standing at the door (before), then each in their own place (after)
def kid(g,base,h,shirt,parent):
    x,y,z=base; s=h/1.2
    cyl(g+'_l1',(x-0.05*s,y,z+0.26*s),0.045*s,0.52*s,'pants',parent); cyl(g+'_l2',(x+0.05*s,y,z+0.26*s),0.045*s,0.52*s,'pants',parent)
    cyl(g+'_t',(x,y,z+0.73*s),0.12*s,0.42*s,shirt,parent); ball(g+'_h',(x,y,z+1.07*s),0.1*s,'skin',parent); ball(g+'_hr',(x,y+0.01,z+1.105*s),0.093*s,'dark',parent)
    cyl(g+'_a1',(x-0.16*s,y,z+0.72*s),0.035*s,0.4*s,shirt,parent); cyl(g+'_a2',(x+0.16*s,y,z+0.72*s),0.035*s,0.4*s,shirt,parent)
group('kids',(2.35,0.4,0)); kid('k1',(2.1,0.45,0),1.25,'blue','kids'); kid('k2',(2.38,0.3,0),1.08,'yellow','kids'); kid('k3',(2.62,0.48,0),0.92,'coral','kids')
def skid(g,base,shirt,face,h=1.0):
    """sitting kid; base = seat point; face = 'E','N','W'"""
    x,y,z=base; s=h
    group(g,base)
    d={'E':(1,0),'N':(0,1),'W':(-1,0)}[face]
    cyl(g+'_t',(x,y,z+0.22*s),0.11*s,0.42*s,shirt,g); ball(g+'_h',(x,y,z+0.55*s),0.095*s,'skin',g); ball(g+'_hr',(x-0.012*d[0],y-0.012*d[1],z+0.585*s),0.088*s,'dark',g)
    th=(0.3*s if d[0] else 0.2*s, 0.3*s if d[1] else 0.2*s, 0.1*s)
    box(g+'_th',(x+(0 if d[0]>=0 else -0.3*s) if d[0] else x-0.1*s, y+(0 if d[1]>=0 else -0.3*s) if d[1] else y-0.1*s, z),th,'pants',g)
    return GR[g]
skid('s1',(0.75,1.55,0.57),'blue','E'); skid('s2',(1.7,2.08,0.46),'yellow','N'); skid('s3',(2.62,1.42,0.53),'coral','W',0.92)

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
# name: (hook exit start, step enter start, kind)
ST={'m_toys':(100,None,'x'),'m_boxes':(103,None,'x'),'m_dress':(106,None,'x'),'m_bedC':(109,None,'x'),'m_bedB':(112,None,'x'),'m_bedA':(115,None,'x'),
 'kids':(118,1,'stay'),
 'bunk':(None,130,'drop'),'drawers':(None,130,'drop'),'bed_blue':(None,158,'drop'),'bed_yel':(None,186,'drop'),'rail_w':(None,214,'pop'),'ladder1':(None,236,'grow'),'teddy':(None,262,'pop'),
 'nbed':(None,312,'drop'),'bed_cor':(None,342,'drop'),'rail_n':(None,370,'pop'),'ladder2':(None,394,'grow'),
 'desk':(None,462,'slideE'),'ch0':(None,492,'pop'),'ch1':(None,502,'pop'),'ch2':(None,512,'pop'),'nshelf':(None,534,'slideE'),'nshelf_items':(None,552,'pop'),
 'ward':(None,732,'drop'),'seat':(None,882,'drop'),'cush':(None,906,'pop'),
 'rug':(None,1022,'pop'),'plant':(None,1042,'drop'),
 's1':(None,1150,'pop'),'s2':(None,1172,'pop'),'s3':(None,1194,'pop')}
LEDON=1062
ENT=17
def gstate(name,f):
    """returns (offset vec, scale vec)"""
    ex,en,kind=ST[name]; Z=Vector((0,0,0)); O=Vector((1,1,1))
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
    if kind=='drop':
        e=1-back(t,1.4); sq=1+0.10*math.sin(clamp((t-0.72)/0.28)*math.pi) if t>0.72 else 1
        return Vector((0,0,2.8*max(e,0))),Vector((sq,sq,(1/sq)**2 if sq!=1 else 1))*min(1,t*6)
    if kind=='grow': return Z,Vector((1,1,max(0.001,back(t,1.2))))*min(1,t*8)
    if kind=='pop':
        s=max(0.001,back(u(f,en,en+12),2.4)); return Z,Vector((s,s,s))
    d={'slideE':Vector((2.6,0,0)),'slideS':Vector((0,-2.6,0))}[kind]
    return d*(1-back(t,1.3)),Vector((1,1,1))*min(1,t*6)
def pulse(f,a,b,c,d): return sm(u(f,a,b))*(1-sm(u(f,c,d)))
SUB=[]
for i,d in enumerate(DRW): SUB.append((d,(lambda f,i=i: Vector((0.42*pulse(f,640+i*12,654+i*12,700+i*4,714+i*4),0,0)))))
for i,b in enumerate(BIN): SUB.append((b,(lambda f,i=i: Vector((-0.3*pulse(f,934+i*9,946+i*9,986+i*3,998+i*3),0,0)))))
ROT=[(WD1,lambda f: -math.radians(105)*pulse(f,782,800,842,858)),(WD2,lambda f: math.radians(105)*pulse(f,788,806,842,858))]

def camA(az,el,dist,tgt,lens):
    a,e=math.radians(az),math.radians(el); t=Vector(tgt); return (tuple(t+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*dist),tgt,lens)
def mix(p,q,t): return (tuple(Vector(p[0]).lerp(Vector(q[0]),t)),tuple(Vector(p[1]).lerp(Vector(q[1]),t)),p[2]+(q[2]-p[2])*t)
HKa=camA(28,60,6.6,(1.45,1.5,0.45),30); HKb=camA(36,56,6.0,(1.45,1.5,0.5),30)
S1a=camA(50,24,5.2,(0.5,1.9,1.05),28); S1b=camA(38,30,4.6,(0.5,1.9,1.1),28)
S2a=camA(-22,26,5.2,(1.9,2.4,1.25),28); S2b=camA(-8,33,4.7,(1.9,2.4,1.3),28)
S3a=((1.7,0.95,1.05),(1.7,2.75,0.8),18); S3b=((2.25,1.2,1.15),(1.45,2.75,0.85),18)
S4a=((2.1,0.75,0.85),(0.5,2.15,0.3),20); S4b=((1.85,1.15,0.75),(0.5,2.15,0.3),20)
S5a=((2.0,0.3,1.55),(0.3,0.5,1.15),18); S5b=((1.75,0.62,1.45),(0.3,0.45,1.25),18)
S6a=((1.25,0.45,1.3),(2.7,1.4,0.5),18); S6b=((1.1,0.95,1.25),(2.7,1.45,0.5),18)
S7a=camA(-30,58,6.0,(1.45,1.5,0.7),30); S7b=camA(-14,64,5.6,(1.45,1.5,0.7),30)
K1=((2.7,0.2,1.6),(0.9,2.2,1.0),16); K2=((2.35,0.55,1.45),(0.95,2.3,1.05),16)
TOP=camA(8,80,7.2,(1.45,1.45,0.3),30); TOPb=camA(2,84,7.5,(1.45,1.45,0.3),30)
def cam_at(f):
    if os.environ.get('CAMT'): return eval(os.environ['CAMT'])
    if f<=124: return mix(HKa,HKb,sm(u(f,1,124)))
    if f<=305: return mix(S1a,S1b,sm(u(f,125,305)))
    if f<=455: return mix(S2a,S2b,sm(u(f,306,455)))
    if f<=605: return mix(S3a,S3b,sm(u(f,456,605)))
    if f<=725: return mix(S4a,S4b,sm(u(f,606,725)))
    if f<=875: return mix(S5a,S5b,sm(u(f,726,875)))
    if f<=1015: return mix(S6a,S6b,sm(u(f,876,1015)))
    if f<=1135: return mix(S7a,S7b,sm(u(f,1016,1135)))
    if f<=1295: return mix(K1,K2,sm(u(f,1136,1295)))
    return mix(TOP,TOPb,sm(u(f,1296,1440)))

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
        off,s=gstate(n,f); e.location=GB[n]+off; e.scale=s
    for o,fn in SUB: o.location=BASE[o]+fn(f)
    for o,fn in ROT: o.rotation_euler=(0,0,fn(f))
    p,t,l=cam_at(f); cam.location=p; cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cd.lens=l
    h=hidden(f)
    for n in HN: OB[n].hide_render=(n in h)
def bake(a,b):
    for f in range(a,b+1):
        apply(f)
        for e in GR.values(): e.keyframe_insert('location',frame=f); e.keyframe_insert('scale',frame=f)
        for o,_ in SUB: o.keyframe_insert('location',frame=f)
        for o,_ in ROT: o.keyframe_insert('rotation_euler',frame=f)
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
        apply(f); sc.frame_set(f); apply(f); sc.render.filepath=f'/home/claude/interiors/ep03/work/t_{f:04d}.jpg'; bpy.ops.render.render(write_still=True)
elif args and args[0]=='still':
    sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=95; f=int(args[1])
    apply(f); sc.frame_set(f); apply(f); sc.render.filepath=args[2]; bpy.ops.render.render(write_still=True)
elif args and args[0]=='seg':
    a,b=int(args[1]),int(args[2]); bake(a,b); sc.frame_start=a; sc.frame_end=b
    sc.render.image_settings.media_type='VIDEO' if hasattr(sc.render.image_settings,'media_type') else None
    sc.render.image_settings.file_format='FFMPEG'; ff=sc.render.ffmpeg; ff.format='MPEG4'; ff.codec='H264'; ff.constant_rate_factor='PERC_LOSSLESS'; ff.ffmpeg_preset='GOOD'; ff.gopsize=15; ff.audio_codec='NONE'
    sc.render.filepath=args[3]; sc.render.use_file_extension=False
    bpy.ops.render.render(animation=True)
