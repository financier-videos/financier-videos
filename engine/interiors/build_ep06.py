# Interiors EP-06 (75 sq ft room for a girl: alcove bed with drawers, floor-to-ceiling bookcase as the nook wall, bridge cabinets with LED and a curtain, sliding wardrobe, toy box seat, wall-hung desk) scene build + bake (Blender 5.3, Workbench). Usage: python build_ep06.py [test f1,f2,.. | still F out.jpg | seg A B out.mp4] [scale%]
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
mat('lav','#9C8FC4',0.85); mat('cherry','#B5475B',0.8); mat('cream','#F4EBDD',0.9); mat('peg','#E8DCC6',0.9); mat('fur','#B07A4A',0.9); mat('furd','#5A3A22',0.9)
# ---------- shell (EP-06: 2.4 x 2.9 x 2.6 m = 74.9 sq ft) ----------
W,L,H=2.4,2.9,2.6; T=0.1
box('floor',(-T,-T,-0.12),(W+2*T,L+2*T,0.12),'floor')
for i in range(1,10): box(f'plank{i}',(i*W/10-0.003,0,0.0),(0.006,L,0.002),'plankline')
box('wallN',(-T,L,0),(W+2*T,T,H),'wall'); box('wallE',(W,-T,0),(T,L+2*T,H),'wall')
# west wall, window y 2.0-2.8, z 0.9-2.1 (inside the alcove)
box('wallW_a',(-T,-T,0),(T,2.0+T,H),'wall'); box('wallW_b',(-T,2.8,0),(T,L-2.8+T,H),'wall'); box('wallW_c',(-T,2.0,0),(T,0.8,0.9),'wall'); box('wallW_d',(-T,2.0,2.1),(T,0.8,0.5),'wall')
box('win_glass',(-0.06,2.0,0.9),(0.02,0.8,1.2),'glass')
for n,(p,s) in {'l':((-0.08,2.0,0.9),(0.06,0.04,1.2)),'r':((-0.08,2.76,0.9),(0.06,0.04,1.2)),'t':((-0.08,2.0,2.06),(0.06,0.8,0.04)),'m':((-0.08,2.38,0.9),(0.06,0.04,1.2))}.items(): box('win_f'+n,p,s,'white')
# south wall, hinged door x 1.5-2.3 (hinge east, swings in; arc stays empty)
box('wallS_a',(-T,-T,0),(1.5+T,T,H),'wall'); box('wallS_b',(2.3,-T,0),(W-2.3+T,T,H),'wall'); box('wallS_c',(1.5,-T,2.05),(0.8,T,0.55),'wall')
box('door_leaf',(1.5,-0.06,0),(0.8,0.04,2.04),'oak'); box('door_knob',(1.58,-0.02,0.95),(0.05,0.04,0.05),'metal')
box('ceil',(-T,-T,H),(W+2*T,L+2*T,0.08),'wall'); OB['ceil'].display.show_shadows=False
SOUTH=['wallS_a','wallS_b','wallS_c','door_leaf','door_knob']; EAST=['wallE']; NORTH=['wallN']; WEST=['wallW_a','wallW_b','wallW_c','wallW_d','win_glass','win_fl','win_fr','win_ft','win_fm']

# ---------- AFTER ----------
# 1 alcove bed along the north wall: x 0-2.0, y 1.9-2.9, base 0.42 with 2 drawers (south); twin mattress, head at the window (west)
group('alc',(1.0,2.4,0))
box('al_base',(0.0,1.93,0.0),(2.0,0.97,0.40),'white','alc'); box('al_top',(0.0,1.9,0.40),(2.0,1.0,0.02),'birch','alc'); box('al_kick',(0.0,1.93,0.0),(2.0,0.02,0.05),'dark','alc')
box('al_mat',(0.05,1.92,0.42),(1.905,0.965,0.18),'linen','alc'); box('al_bl',(0.6,1.9,0.56),(1.38,1.0,0.07),'lav','alc')
box('al_pil1',(0.08,2.0,0.6),(0.38,0.6,0.11),'white','alc'); box('al_pil2',(0.12,2.25,0.68),(0.3,0.5,0.1),'cherry','alc')
for i,c in enumerate(['cherry','yellow','mint']): box(f'al_cu{i}',(1.6,2.55-i*0.02,0.6+i*0.0),(0.3,0.3,0.1),c,'alc') if i==0 else None
DR1=box('al_d1',(0.1,1.95,0.06),(0.85,0.8,0.22),'white','alc'); box('al_d1f',(0.1,1.905,0.05),(0.85,0.03,0.32),'lav',DR1); box('al_d1h',(0.45,1.89,0.27),(0.15,0.02,0.03),'metal',DR1)
box('al_d1c',(0.15,2.0,0.28),(0.35,0.6,0.1),'cherry',DR1); box('al_d1c2',(0.55,2.0,0.28),(0.35,0.6,0.07),'mint',DR1)
DR2=box('al_d2',(1.05,1.95,0.06),(0.85,0.8,0.22),'white','alc'); box('al_d2f',(1.05,1.905,0.05),(0.85,0.03,0.32),'lav',DR2); box('al_d2h',(1.4,1.89,0.27),(0.15,0.02,0.03),'metal',DR2)
box('al_d2c',(1.1,2.0,0.28),(0.75,0.3,0.09),'cream',DR2); box('al_d2c2',(1.1,2.35,0.28),(0.75,0.3,0.12),'yellow',DR2)
# 2 floor-to-ceiling bookcase = east wall of the nook: x 2.0-2.4, y 1.9-2.9, shelves open to the west
group('bkc',(2.2,2.4,0))
box('bk_back',(2.38,1.9,0),(0.02,1.0,H),'birch','bkc'); box('bk_s1',(2.0,1.9,0),(0.4,0.02,H),'white','bkc'); box('bk_s2',(2.0,2.88,0),(0.4,0.02,H),'white','bkc')
box('bk_low',(2.0,1.92,0),(0.38,0.96,0.42),'white','bkc'); box('bk_lowd',(1.99,1.94,0.04),(0.01,0.92,0.36),'lav','bkc')
for k,z in enumerate([0.42,0.75,1.08,1.41,1.74,2.07,2.4]): box(f'bk_sh{k}',(2.0,1.92,z),(0.38,0.96,0.02),'white','bkc')
group('books',(2.2,2.4,1.0))
import random; random.seed(6)
for k,z in enumerate([0.44,0.77,1.43,1.76,2.09]):
    y=1.95
    while y<2.8:
        th=random.choice([0.03,0.04,0.05]); hh=random.choice([0.2,0.24,0.27]); c=random.choice(['blue','cherry','yellow','mint','lav','dark','coral','cream'])
        if random.random()<0.85: box(f'bks{k}_{int(y*1000)}',(2.08,y,z+0.02),(0.26,th,hh),c,'books')
        y+=th+0.006
    if k==1: y=2.6
box('bk_lamp',(2.1,2.0,1.12),(0.12,0.12,0.18),'led','books')
# 3 bridge cabinets over the bed (x 0.35-2.0 so the window stays free), LED strip under, curtain rail at the front of the nook
group('brg',(1.17,2.72,2.17))
box('br_body',(0.35,2.55,1.75),(1.65,0.35,0.85),'white','brg')
for i in range(3): box(f'br_seam{i}',(0.35+0.55*(i+1)-0.005,2.545,1.77),(0.01,0.01,0.81),'dark','brg') if i<2 else None
for i in range(3): box(f'br_h{i}',(0.35+0.55*i+0.24,2.54,1.8),(0.07,0.02,0.02),'metal','brg')
box('rail',(0.0,1.88,1.95),(2.0,0.03,0.03),'metal','brg')
CURT=group('curt',(0.0,1.9,1.94)); par(CURT,'brg')
for i in range(5): box(f'cu{i}',(0.0+i*0.05,1.87+0.012*(i%2),0.45),(0.05,0.025,1.49),'lav','curt')
# 4 floor-to-ceiling wardrobe with sliding doors, front faces west: x 1.85-2.4, y 0.9-1.9
group('ward',(2.12,1.4,0))
box('wa_body',(1.87,0.9,0.0),(0.53,1.0,H),'inner','ward'); box('wa_top',(1.85,0.9,2.45),(0.55,1.0,0.15),'white','ward'); box('wa_side',(1.85,0.88,0),(0.55,0.02,H),'white','ward')
box('wa_rail1',(2.1,0.92,1.95),(0.02,0.96,0.02),'metal','ward'); box('wa_rail2',(2.1,0.92,0.95),(0.02,0.96,0.02),'metal','ward')
for i,c in enumerate(['cherry','blue','yellow','mint','lav','cream','coral']): box(f'wa_c{i}',(1.95,0.96+i*0.13,1.3),(0.34,0.06,0.62),c,'ward'); box(f'wa_k{i}',(1.95,0.96+i*0.13,0.33),(0.34,0.06,0.58),['cream','blue','lav','cherry','yellow','mint','dark'][i],'ward')
box('wa_d2',(1.81,1.4,0.02),(0.02,0.5,2.42),'white','ward')
DOOR=box('wa_d1',(1.83,0.9,0.02),(0.02,0.5,2.42),'lav','ward'); box('wa_d1h',(1.82,1.34,0.95),(0.01,0.02,0.4),'metal',DOOR); box('wa_d2h',(1.80,1.44,0.95),(0.01,0.02,0.4),'metal','ward')
# 5 toy box = seat on the south wall: x 0-1.2, y 0-0.4, lid hinged at the wall
group('tbox',(0.6,0.2,0))
box('tb_bot',(0.0,0.02,0.0),(1.2,0.38,0.05),'white','tbox'); box('tb_bw',(0.0,0.02,0.0),(1.2,0.02,0.40),'white','tbox'); box('tb_fw',(0.0,0.38,0.0),(1.2,0.02,0.40),'white','tbox')
box('tb_sw',(0.0,0.02,0.0),(0.02,0.38,0.40),'white','tbox'); box('tb_ew',(1.18,0.02,0.0),(0.02,0.38,0.40),'white','tbox'); box('tb_front',(0.0,0.395,0.04),(1.2,0.01,0.32),'lav','tbox'); box('tb_in',(0.03,0.05,0.05),(1.14,0.32,0.01),'inner','tbox')
for i,(c,x) in enumerate([('cherry',0.15),('yellow',0.35),('blue',0.55),('mint',0.8),('coral',1.0)]): ball(f'tb_toy{i}',(x,0.2,0.22),0.1,c,'tbox')
LID=group('lid',(0.6,0.03,0.40)); par(LID,'tbox')
box('tb_lid',(0.0,0.02,0.40),(1.2,0.38,0.03),'birch','lid'); box('tb_cush',(0.05,0.05,0.43),(1.1,0.32,0.06),'cherry','lid')
# 6 wall-hung desk + pegboard on the west wall (no legs), chair
group('wdesk',(0.25,1.45,0.9))
box('wd_top',(0.0,0.95,0.72),(0.5,1.0,0.03),'birch','wdesk'); box('wd_br1',(0.0,1.0,0.55),(0.3,0.03,0.17),'metal','wdesk'); box('wd_br2',(0.0,1.87,0.55),(0.3,0.03,0.17),'metal','wdesk')
box('wd_peg',(0.0,0.95,0.95),(0.02,1.0,0.7),'peg','wdesk')
for i in range(5):
    for j in range(3): box(f'wd_pd{i}{j}',(0.02,1.05+i*0.2,1.08+j*0.2),(0.005,0.01,0.01),'dark','wdesk')
box('wd_sh',(0.02,1.1,1.3),(0.12,0.4,0.02),'birch','wdesk'); box('wd_cup',(0.04,1.2,1.32),(0.06,0.06,0.1),'cherry','wdesk'); box('wd_note',(0.025,1.6,1.15),(0.005,0.15,0.2),'yellow','wdesk')
box('wd_book',(0.15,1.2,0.75),(0.22,0.3,0.03),'blue','wdesk'); box('wd_lamp',(0.05,1.75,0.75),(0.08,0.08,0.3),'dark','wdesk'); box('wd_lamph',(0.05,1.65,1.02),(0.12,0.14,0.06),'yellow','wdesk')
group('chair',(0.78,1.45,0)); cyl('ch_s',(0.78,1.45,0.45),0.19,0.05,'lav','chair'); cyl('ch_l',(0.78,1.45,0.22),0.025,0.44,'metal','chair'); cyl('ch_b',(0.78,1.45,0.02),0.17,0.03,'dark','chair'); box('ch_bk',(0.92,1.3,0.47),(0.04,0.3,0.32),'lav','chair')
group('rug',(1.15,1.25,0)); box('rug_o',(0.6,0.6,0.0),(1.1,1.05,0.012),'cherry','rug'); box('rug_d',(0.7,0.7,0.012),(0.9,0.85,0.002),'cream','rug')
# teddy bear builder (our own simple model)
def bear(g,base,s=1.0):
    group(g,base); x,y,z=base
    ball(g+'_b',(x,y,z+0.11*s),0.11*s,'fur',g); ball(g+'_h',(x,y,z+0.27*s),0.085*s,'fur',g)
    for k in (-1,1): ball(f'{g}_e{k}',(x+k*0.065*s,y,z+0.34*s),0.03*s,'furd',g); ball(f'{g}_a{k}',(x+k*0.1*s,y-0.03*s,z+0.13*s),0.04*s,'fur',g); ball(f'{g}_f{k}',(x+k*0.06*s,y-0.06*s,z+0.03*s),0.04*s,'fur',g)
    ball(g+'_sn',(x,y-0.075*s,z+0.26*s),0.03*s,'cream',g); ball(g+'_no',(x,y-0.1*s,z+0.27*s),0.012*s,'dark',g)
    return GR[g]
group('girl',(1.25,0.7,0)); kid('pg',(1.25,0.7,0),1.3,'cherry','girl')
bear('bear0',(1.55,0.55,0.0),0.9)                     # before: on the floor next to her
skid('hw',(0.78,1.47,0.47),'cherry','W',1.05)          # 4 PM homework at the wall desk
skid('read',(1.25,2.3,0.6),'lav','S',1.05)             # 8 PM reading in the nook
box('rd_book',(1.12,2.02,0.85),(0.26,0.04,0.2),'yellow','read')
bear('bear_end',(2.2,2.42,1.10),0.85)                  # the bear gets its own shelf
GR['bear_end'].rotation_euler=(0,0,math.radians(-90))
LED=[box('led_brg',(0.4,2.53,1.73),(1.55,0.02,0.02),'led'),box('led_bk',(2.02,1.93,1.06),(0.02,0.94,0.015),'led'),box('led_al',(0.02,1.89,0.06),(1.96,0.015,0.015),'led'),box('led_bk2',(2.02,1.93,1.72),(0.02,0.94,0.015),'led')]
# ---------- BEFORE: bed in the middle, freestanding wardrobe, dresser, desk with legs, shelf, toy bin, beanbag, boxes, laundry ----------
group('m_bed',(1.2,1.9,0)); box('mB_fr',(0.7,0.9,0),(1.0,2.0,0.3),'oak','m_bed'); box('mB_mat',(0.73,0.93,0.3),(0.94,1.9,0.17),'linen','m_bed'); box('mB_bl',(0.72,0.9,0.42),(0.96,1.25,0.1),'blue','m_bed'); box('mB_hb',(0.7,2.82,0.3),(1.0,0.08,0.6),'oak','m_bed')
group('m_ward',(2.17,2.05,0)); box('mW_b',(1.95,1.6,0),(0.45,0.9,1.9),'oak','m_ward'); box('mW_s',(1.94,2.05,0.05),(0.01,0.01,1.8),'dark','m_ward')
group('m_dress',(0.45,0.28,0)); box('mDr_b',(0.0,0.05,0),(0.9,0.45,0.8),'oak','m_dress'); box('mDr_t1',(0.1,0.1,0.8),(0.3,0.25,0.2),'card','m_dress'); box('mDr_t2',(0.5,0.12,0.8),(0.25,0.2,0.12),'coral','m_dress')
group('m_desk',(0.25,1.75,0)); box('mD_t',(0.0,1.25,0.72),(0.5,1.0,0.04),'oak','m_desk'); box('mD_l1',(0.0,1.25,0),(0.5,0.04,0.72),'oak','m_desk'); box('mD_l2',(0.0,2.21,0),(0.5,0.04,0.72),'oak','m_desk')
group('m_shelf',(2.1,1.15,0)); box('mS_b',(1.9,0.9,0),(0.4,0.55,1.2),'oak','m_shelf'); box('mS_k',(1.92,0.95,0.6),(0.3,0.45,0.2),'yellow','m_shelf')
group('m_toys',(1.25,0.35,0)); cyl('mT_bin',(1.25,0.35,0.2),0.24,0.4,'blue','m_toys'); ball('mT_b1',(1.6,0.95,0.09),0.09,'coral','m_toys'); ball('mT_b2',(0.5,1.0,0.09),0.09,'mint','m_toys'); ball('mT_b3',(1.85,0.6,0.08),0.08,'yellow','m_toys')
group('m_bean',(0.4,0.85,0)); ball('mBn',(0.4,0.85,0.2),0.3,'lav','m_bean')
group('m_boxes',(1.9,0.35,0)); box('mb1',(1.75,1.55,0),(0.15,0.4,0.3),'card','m_boxes'); box('mb2',(0.0,2.35,0),(0.4,0.4,0.35),'card','m_boxes'); box('mb3',(0.05,2.4,0.35),(0.3,0.3,0.25),'card','m_boxes')
group('m_laundry',(0.55,2.6,0)); cyl('mL',(0.55,2.62,0.2),0.17,0.4,'cream','m_laundry')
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
# ---------- timeline ----------
def clamp(x): return max(0.0,min(1.0,x))
def sm(x): x=clamp(x); return x*x*(3-2*x)
def back(x,s=1.9):
    x=clamp(x)-1; return 1+(s+1)*x**3+s*x*x
def u(f,a,b): return clamp((f-a)/float(b-a))
def pulse(f,a,b,c,d): return sm(u(f,a,b))*(1-sm(u(f,c,d)))
# (exit, enter, kind[, leave])
# (exit, enter, kind[, leave])
ST={'m_toys':(100,None,'x'),'m_laundry':(101,None,'x'),'m_boxes':(103,None,'x'),'m_bean':(105,None,'x'),'m_dress':(107,None,'x'),'m_desk':(109,None,'x'),'m_shelf':(111,None,'x'),'m_ward':(113,None,'x'),'m_bed':(116,None,'x'),
 'girl':(118,1,'stay'),'bear0':(118,1,'stay'),
 'alc':(None,128,'drop'),
 'bkc':(None,272,'drop'),'books':(None,305,'pop'),
 'brg':(None,412,'drop'),
 'ward':(None,572,'drop'),
 'tbox':(None,712,'drop'),
 'rug':(None,852,'pop'),'wdesk':(None,858,'pop'),'chair':(None,866,'pop'),
 'hw':(None,912,'win',1008),
 'read':(None,1020,'win',1300),
 'bear_end':(None,1206,'pop')}
LEDON=1130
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
     (DOOR,lambda f: Vector((0,0.5*pulse(f,628,648,690,708),0)))]
def lidopen(f): return pulse(f,750,770,800,822)
def curtw(f): return 0.25+0.65*sm(u(f,1040,1090))
def camA(az,el,dist,tgt,lens):
    a,e=math.radians(az),math.radians(el); t=Vector(tgt); return (tuple(t+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*dist),tgt,lens)
def mix(p,q,t): return (tuple(Vector(p[0]).lerp(Vector(q[0]),t)),tuple(Vector(p[1]).lerp(Vector(q[1]),t)),p[2]+(q[2]-p[2])*t)
C=(1.2,1.45)
HKa=camA(-30,58,6.0,(1.2,1.45,0.45),30); HKb=camA(-38,54,5.5,(1.2,1.45,0.5),30)
S1a=camA(16,22,4.6,(1.0,2.35,0.4),28); S1b=camA(26,26,4.2,(1.0,2.35,0.4),28)
S2a=camA(-62,14,3.6,(2.1,2.4,1.05),28); S2b=camA(-52,18,3.2,(2.1,2.4,1.1),28)
S3a=camA(-4,8,3.4,(1.15,2.7,1.95),26); S3b=camA(6,12,3.0,(1.15,2.7,1.95),26)
S4a=camA(-92,10,3.2,(2.0,1.4,1.1),26); S4b=camA(-80,14,2.9,(2.0,1.4,1.05),26)
S5a=((0.85,1.6,1.45),(0.6,0.2,0.3),22); S5b=((0.8,1.35,1.3),(0.6,0.2,0.3),22)
S6a=camA(34,56,5.6,(1.2,1.45,0.6),30); S6b=camA(22,62,5.3,(1.2,1.45,0.6),30)
K1=((1.7,0.75,1.4),(0.35,1.55,0.8),20); K2=((1.65,0.95,1.3),(0.35,1.55,0.8),20)
G1=((1.7,0.45,1.55),(0.9,2.35,0.8),22); G2=((1.6,0.75,1.45),(0.95,2.35,0.8),22)
N1=((1.55,0.8,1.35),(0.95,2.35,0.85),22); N2=((1.45,1.05,1.25),(1.0,2.35,0.9),22)
B1=((0.55,1.6,1.55),(2.15,2.4,1.2),22); B2=((0.75,1.75,1.45),(2.15,2.4,1.2),22)
TOP=camA(-6,80,6.6,(1.2,1.45,0.3),30); TOPb=camA(0,84,6.9,(1.2,1.45,0.3),30)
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
    if f<=1200: return mix(N1,N2,sm(u(f,1125,1200)))
    if f<=1305: return mix(B1,B2,sm(u(f,1201,1305)))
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
        if n in ('lid','curt'): continue
        off,s=gstate(n,f); e.location=GB[n]+off; e.scale=s
    for o,fn in SUB: o.location=BASE[o]+fn(f)
    LID.rotation_euler=(math.radians(84)*lidopen(f),0,0); CURT.scale=(curtw(f)/0.25,1,1)
    p,t,l=cam_at(f); cam.location=p; cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cd.lens=l
    h=hidden(f)
    for n in HN: OB[n].hide_render=(n in h)
def bake(a,b):
    for f in range(a,b+1):
        apply(f)
        for n,e in GR.items():
            if n in ('lid','curt'): continue
            e.keyframe_insert('location',frame=f); e.keyframe_insert('scale',frame=f)
        LID.keyframe_insert('rotation_euler',frame=f); CURT.keyframe_insert('scale',frame=f)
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
        apply(f); sc.frame_set(f); apply(f); sc.render.filepath=f'/home/claude/interiors/ep06/work/t_{f:04d}.jpg'; bpy.ops.render.render(write_still=True)
elif args and args[0]=='still':
    sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=95; f=int(args[1])
    apply(f); sc.frame_set(f); apply(f); sc.render.filepath=args[2]; bpy.ops.render.render(write_still=True)
elif args and args[0]=='seg':
    a,b=int(args[1]),int(args[2]); bake(a,b); sc.frame_start=a; sc.frame_end=b
    sc.render.image_settings.media_type='VIDEO' if hasattr(sc.render.image_settings,'media_type') else None
    sc.render.image_settings.file_format='FFMPEG'; ff=sc.render.ffmpeg; ff.format='MPEG4'; ff.codec='H264'; ff.constant_rate_factor='PERC_LOSSLESS'; ff.ffmpeg_preset='GOOD'; ff.gopsize=15; ff.audio_codec='NONE'
    sc.render.filepath=args[3]; sc.render.use_file_extension=False
    bpy.ops.render.render(animation=True)
