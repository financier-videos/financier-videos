# Interiors EP-08 (80 sq ft spare room, grandma with a walker moves in: sliding door instead of a swing door, twin XL bed at chair height,
# headboard niche wall = nightstand, closet with a pull-down rail, lift chair by the window, under-bed night lights).
# Blender 5.3 Workbench. Opening motion: the old swing door bangs into a dresser and only opens 0.42 m.
# Usage: python build_ep08.py [test f1,f2,.. | still F out.jpg | frames A B dir] [scale%]   (work dir: env EP8W)
import bpy, bmesh, sys, math, os
from mathutils import Vector, Matrix
FPS=30; NF=780
args=sys.argv[1:]
WORK=os.environ.get('EP8W','/tmp/ep08')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return [x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in c]+[1]
MAT={}
def mat(name,hexc,rough=0.6,metal=0.0):
    m=bpy.data.materials.new(name); m.diffuse_color=lin(hexc); m.roughness=rough; m.metallic=metal; MAT[name]=m; return m
# EP-08 palette: teal / terracotta / butter / oat, light ash wood, charcoal; background aubergine
mat('wall','#F1EEE8',0.9); mat('floor','#CFC6B6',0.5); mat('plankline','#B9AE9B',0.6); mat('ash','#DCC7A3',0.55); mat('white','#FAFAF7',0.45)
mat('teal','#2F7F86',0.8); mat('terra','#C8643F',0.8); mat('butter','#F0CF6E',0.8); mat('oat','#E8DDC8',0.9); mat('char','#2D3036',0.4)
mat('linen','#F4F0E8',0.95); mat('glass','#BFE0EA',0.15); mat('metal','#B9BCC2',0.3,0.8); mat('led','#FFE7B0',1.0); mat('inner','#EDE6D8',0.8)
mat('card','#C49A6C',0.9); mat('oldwood','#8A6A4E',0.55); mat('plant','#4E8F4A',0.9); mat('pants','#5A6070',0.8); mat('skin','#D2A688',0.8)
mat('grey','#D9D9DE',0.8); mat('rose','#D98C8C',0.85); mat('olive','#8C8F4E',0.85)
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
def person(g,base,h,shirt,parent,hair='grey'):
    x,y,z=base; s=h/1.2
    cyl(g+'_l1',(x-0.05*s,y,z+0.26*s),0.045*s,0.52*s,'pants',parent); cyl(g+'_l2',(x+0.05*s,y,z+0.26*s),0.045*s,0.52*s,'pants',parent)
    cyl(g+'_t',(x,y,z+0.73*s),0.12*s,0.42*s,shirt,parent); ball(g+'_h',(x,y,z+1.07*s),0.1*s,'skin',parent); ball(g+'_hr',(x,y-0.012,z+1.105*s),0.093*s,hair,parent)
    ball(g+'_bun',(x,y-0.08*s,z+1.12*s),0.045*s,hair,parent)
    cyl(g+'_a1',(x-0.16*s,y+0.06*s,z+0.74*s),0.035*s,0.36*s,shirt,parent); cyl(g+'_a2',(x+0.16*s,y+0.06*s,z+0.74*s),0.035*s,0.36*s,shirt,parent)
    for n in (g+'_a1',g+'_a2'): OB[n].rotation_euler=(math.radians(28),0,0)
def walker(g,base,parent):   # simple 4-leg walking frame, 0.56 wide, 0.44 deep, 0.84 high, front wheels; faces +y
    x,y,z=base
    for i,(dx,dy) in enumerate([(-0.28,0),(0.26,0),(-0.28,0.42),(0.26,0.42)]): box(f'{g}_lg{i}',(x+dx,y+dy,z),(0.02,0.02,0.84),'metal',parent)
    box(g+'_s1',(x-0.28,y,z+0.82),(0.02,0.44,0.025),'metal',parent); box(g+'_s2',(x+0.26,y,z+0.82),(0.02,0.44,0.025),'metal',parent)
    box(g+'_f',(x-0.28,y+0.42,z+0.55),(0.56,0.02,0.025),'metal',parent)
    box(g+'_g1',(x-0.29,y-0.02,z+0.80),(0.04,0.12,0.05),'char',parent); box(g+'_g2',(x+0.25,y-0.02,z+0.80),(0.04,0.12,0.05),'char',parent)
    for i,dx in enumerate((-0.27,0.27)): cyl(f'{g}_wh{i}',(x+dx,y+0.43,z+0.05),0.05,0.03,'char',parent); OB[f'{g}_wh{i}'].rotation_euler=(0,math.radians(90),0)
def sitter(g,base,shirt,face,h=1.0):
    x,y,z=base; s=h
    group(g,base)
    d={'E':(1,0),'N':(0,1),'W':(-1,0),'S':(0,-1)}[face]
    cyl(g+'_t',(x,y,z+0.22*s),0.11*s,0.42*s,shirt,g); ball(g+'_h',(x,y,z+0.55*s),0.095*s,'skin',g); ball(g+'_hr',(x-0.012*d[0],y-0.012*d[1],z+0.585*s),0.088*s,'grey',g)
    for k,dy in enumerate((-0.06,0.06)):   # legs over the edge, feet on the floor
        box(f'{g}_th{k}',(x,y+dy-0.04,z-0.02),(0.28*d[0] if d[0] else 0.08,0.08,0.09),'pants',g)
        box(f'{g}_sh{k}',(x+0.24*d[0],y+dy-0.04,0.0),(0.08,0.08,z+0.02),'pants',g)
# ---------- shell (EP-08: 2.6 x 2.85 x 2.6 m = 7.41 m2 = 79.8 sq ft) ----------
W,L,H=2.6,2.85,2.6; T=0.1
box('floor',(-T,-T,-0.12),(W+2*T,L+2*T,0.12),'floor')
mat('floorA','#D3CAB9',0.5); mat('floorB','#BCB19D',0.5); mat('wains','#D8CBB4',0.85)
for i in range(11): box(f'plank{i}',(i*W/11+0.002,0,0.0),(W/11-0.004,L,0.003),'floorA' if i%2 else 'floorB')   # alternating plank tones (no big flat floor)
box('wallW',(-T,-T,0),(T,L+2*T,H),'wall'); box('wallE',(W,-T,0),(T,L+2*T,H),'wall')
# north wall, window x 1.2-2.0, z 0.9-2.1
box('wallN_a',(-T,L,0),(1.2+T,T,H),'wall'); box('wallN_b',(2.0,L,0),(W-2.0+T,T,H),'wall'); box('wallN_c',(1.18,L,0),(0.84,T,0.9),'wall'); box('wallN_d',(1.18,L,2.1),(0.84,T,0.5),'wall')
box('win_glass',(1.2,L+0.04,0.9),(0.8,0.02,1.2),'glass')
for n,(p,s) in {'l':((1.2,L+0.02,0.9),(0.04,0.06,1.2)),'r':((1.96,L+0.02,0.9),(0.04,0.06,1.2)),'t':((1.2,L+0.02,2.06),(0.8,0.06,0.04)),'m':((1.58,L+0.02,0.9),(0.04,0.06,1.2))}.items(): box('win_f'+n,p,s,'white')
# south wall, door opening x 1.7-2.5 (h 2.04)
box('wallS_a',(-T,-T,0),(1.7+T,T,H),'wall'); box('wallS_b',(2.5,-T,0),(W-2.5+T,T,H),'wall'); box('wallS_c',(1.68,-T,2.04),(0.84,T,0.56),'wall')
box('ceil',(-T,-T,H),(W+2*T,L+2*T,0.08),'wall'); OB['ceil'].display.show_shadows=False
box('hall',(1.2,-1.6,-0.005),(1.8,1.5,0.005),'oat'); box('hallW',(1.2,-1.4,0),(1.8,0.08,2.4),'butter')
# two-tone walls: wainscot to 0.95 m + cap rail (breaks the big flat wall areas)
WS={'S':[((0,0,0),(1.7,0.012,0.95)),((2.5,0,0),(0.1,0.012,0.95))],'N':[((0,L-0.012,0),(W,0.012,0.9))],'W':[((0,0,0),(0.012,L,0.95))],'E':[((W-0.012,0,0),(0.012,L,0.95))]}
WSN={k:[] for k in WS}
for k,lst in WS.items():
    for i,(p0,sz) in enumerate(lst):
        box(f'ws_{k}{i}',p0,sz,'wains'); WSN[k].append(f'ws_{k}{i}')
        cp=(p0[0]-(0.005 if k=='E' else 0),p0[1]-(0.005 if k=='N' else 0),sz[2]); cs=(sz[0] if k in 'SN' else 0.017,sz[1] if k in 'WE' else 0.017,0.03)
        box(f'wc_{k}{i}',cp,cs,'white'); WSN[k].append(f'wc_{k}{i}')
SOUTH=['wallS_a','wallS_b','wallS_c','hallW']+WSN['S']; EAST=['wallE']+WSN['E']; NORTH=['wallN_a','wallN_b','wallN_c','wallN_d','win_glass','win_fl','win_fr','win_ft','win_fm']+WSN['N']; WEST=['wallW']+WSN['W']

# ---------- AFTER ----------
# 1 sliding door on the inside face of the south wall: leaf x 1.65-2.55 closed, parks at x 0.75-1.65 (track x 0.7-2.6)
group('slide',(1.65,0.04,1.05))
box('sd_track',(0.70,0.01,2.12),(1.90,0.05,0.05),'char','slide')
SLD=box('sd_leaf',(1.65,0.02,0.01),(0.90,0.04,2.08),'teal','slide')
for k,z in enumerate((0.35,0.95,1.55)): box(f'sd_rib{k}',(1.72,0.06,z),(0.76,0.01,0.04),'oat',SLD)
box('sd_pull',(1.72,0.06,0.85),(0.03,0.03,0.4),'metal',SLD)
for k,x in enumerate((1.75,2.40)): cyl(f'sd_rl{k}',(x,0.04,2.1),0.03,0.05,'char',SLD); OB[f'sd_rl{k}'].rotation_euler=(math.radians(90),0,0)
# 2 twin XL bed on legs, mattress top 0.55 m, west wall: x 0-1.0, y 0.54-2.6; bed handle on the open side
group('bed',(0.5,1.57,0))
for k,(x,y) in enumerate([(0.03,0.57),(0.92,0.57),(0.03,2.52),(0.92,2.52)]): box(f'bd_leg{k}',(x,y,0),(0.05,0.05,0.18),'char','bed')
box('bd_fr',(0.0,0.54,0.18),(1.0,2.06,0.15),'ash','bed'); box('bd_mat',(0.02,0.56,0.33),(0.965,2.03,0.22),'linen','bed')
box('bd_bl',(0.0,0.54,0.50),(1.0,1.35,0.07),'terra','bed'); box('bd_bl2',(0.0,1.80,0.52),(1.0,0.12,0.065),'oat','bed'); box('bd_pil',(0.15,2.2,0.55),(0.7,0.32,0.12),'white','bed')
GRB=group('grab',(1.03,2.15,0.33))
for k,y in enumerate((1.95,2.31)): box(f'gb_p{k}',(1.0,y,0.18),(0.04,0.04,0.74),'metal','grab')
box('gb_t',(1.0,1.95,0.88),(0.04,0.40,0.04),'metal','grab')
group('ledb',(0.5,1.5,0.1)); box('led_bed',(0.04,0.60,0.12),(0.92,0.02,0.02),'led','ledb'); box('led_bed2',(0.98,0.60,0.12),(0.02,1.90,0.02),'led','ledb')
# 3 headboard niche wall = nightstand: x 0-1.2, y 2.6-2.85, h 1.15, 3 open niches above the mattress
group('head',(0.6,2.72,0))
box('hd_back',(0.0,2.6,0.0),(1.2,0.25,0.58),'teal','head'); box('hd_top',(0.0,2.6,0.92),(1.2,0.25,0.23),'teal','head')
for k,x in enumerate((0.0,0.39,0.79,1.18)): box(f'hd_div{k}',(x,2.6,0.58),(0.02,0.25,0.34),'teal','head')
box('hd_in',(0.0,2.82,0.58),(1.2,0.03,0.34),'oat','head'); box('hd_cap',(-0.02,2.58,1.15),(1.24,0.29,0.03),'ash','head')
group('niche',(0.6,2.72,0.6))
box('nc_gl',(0.08,2.66,0.6),(0.16,0.10,0.03),'char','niche'); box('nc_bk',(0.47,2.64,0.6),(0.24,0.16,0.06),'terra','niche'); box('nc_bk2',(0.49,2.65,0.66),(0.2,0.14,0.05),'butter','niche')
cyl('nc_cup',(0.98,2.72,0.65),0.04,0.1,'white','niche'); box('nc_pb',(0.82,2.66,0.6),(0.1,0.12,0.12),'rose','niche')
group('nlamp',(1.0,2.72,1.18)); cyl('nl_base',(1.0,2.72,1.25),0.025,0.14,'metal','nlamp'); cyl('nl_sh',(1.0,2.72,1.37),0.1,0.12,'butter','nlamp')
box('led_hd',(0.04,2.62,0.89),(1.12,0.02,0.02),'led','niche')
# 4 closet on the east wall, 2 sliding doors, pull-down rail: x 2.0-2.6, y 0.9-1.9, h to ceiling
group('clo',(2.3,1.4,0))
box('cl_body',(2.0,0.9,0.0),(0.6,1.0,H),'inner','clo'); box('cl_top',(1.98,0.9,2.2),(0.04,1.0,0.4),'white','clo')
box('cl_kick',(1.98,0.9,0.0),(0.04,1.0,0.08),'char','clo')
for k,z in enumerate((0.08,0.36)): box(f'cl_dr{k}',(1.99,0.92,z),(0.02,0.96,0.26),'oat','clo'); box(f'cl_dh{k}',(1.975,1.3,z+0.11),(0.02,0.2,0.03),'metal','clo')
box('cl_sh',(2.02,0.92,0.64),(0.56,0.96,0.02),'white','clo')
CLD=box('cl_door1',(1.95,0.90,0.66),(0.025,0.52,1.54),'white','clo'); box('cl_door2',(1.975,1.38,0.66),(0.025,0.52,1.54),'white','clo')
for k in range(4):
    box(f'cl_s1{k}',(1.946,0.90+k*0.13,0.66),(0.004,0.065,1.54),'oat',CLD); box(f'cl_s2{k}',(1.971,1.38+k*0.13,0.66),(0.004,0.065,1.54),'oat','clo')
box('cl_dp1',(1.94,1.32,1.2),(0.01,0.04,0.35),'metal',CLD); box('cl_dp2',(1.965,1.42,1.2),(0.01,0.04,0.35),'metal','clo')
RAIL=group('rail',(2.3,1.4,1.95)); par(RAIL,'clo')
box('rl_bar',(2.28,0.95,1.95),(0.02,0.42,0.02),'metal','rail')
for k,y in enumerate((0.96,1.35)): box(f'rl_arm{k}',(2.28,y,1.95),(0.02,0.02,0.35),'metal','rail')
for i in range(3): box(f'rl_c{i}',(2.08,1.0+i*0.13,1.15),(0.42,0.07,0.78),['teal','terra','butter'][i],'rail'); box(f'rl_k{i}',(2.27,1.025+i*0.13,1.93),(0.04,0.02,0.04),'metal','rail')
for i in range(3): box(f'cl_c{i}',(2.08,1.45+i*0.13,1.15),(0.42,0.07,0.78),['oat','rose','olive'][i],'clo')
box('cl_bar2',(2.28,1.42,1.95),(0.02,0.46,0.02),'metal','clo')
# 5 lift chair by the window, back to the east wall, facing west: x 1.75-2.55, y 2.0-2.8
CH=group('chair',(2.15,2.4,0))
box('ch_base',(1.8,2.05,0.0),(0.72,0.7,0.12),'char','chair')
LIFT=group('lift',(1.8,2.4,0.12)); par(LIFT,'chair')
box('ch_seat',(1.78,2.08,0.12),(0.62,0.64,0.36),'terra','lift'); box('ch_cush',(1.80,2.12,0.48),(0.55,0.56,0.06),'butter','lift')
box('ch_back',(2.36,2.06,0.12),(0.18,0.68,0.95),'terra','lift'); box('ch_a1',(1.76,2.0,0.12),(0.78,0.1,0.55),'terra','lift'); box('ch_a2',(1.76,2.7,0.12),(0.78,0.1,0.55),'terra','lift')
box('ch_pil',(2.26,2.2,0.54),(0.1,0.4,0.3),'oat','lift')
group('plant',(1.35,2.72,0)); cyl('pl_pot',(1.35,2.72,0.15),0.1,0.3,'oat','plant'); ball('pl_l',(1.35,2.72,0.45),0.17,'plant','plant')
# people: grandma with walker (hook, outside the door), walking in (path beat), sitting on the bed (2 AM beat)
group('gma',(2.25,-0.62,0)); person('gm',(2.25,-0.62,0),1.55,'rose','gma'); walker('gw',(2.25,-0.49,0),'gma')
group('gwalk',(2.1,0.0,0)); person('gk',(2.1,-0.15,0),1.55,'rose','gwalk'); walker('gkw',(2.1,-0.02,0),'gwalk')
sitter('gbed',(0.82,1.45,0.55),'rose','E',1.05)
walker('gbw',(1.55,1.20,0),'gbed')
# wall art (after only): 2 frames above the bed on the west wall, 1 above the lift chair on the east wall, a clock on the north wall
group('art',(0.02,1.7,1.6))
for i,(y0,c) in enumerate(((1.05,'teal'),(1.62,'butter'))):
    box(f'ar_f{i}',(0.012,y0,1.35),(0.025,0.45,0.55),'ash','art'); box(f'ar_p{i}',(0.037,y0+0.05,1.40),(0.006,0.35,0.45),c,'art'); box(f'ar_q{i}',(0.043,y0+0.12,1.48),(0.004,0.2,0.2),'terra' if i==0 else 'teal','art')
group('art2',(2.58,2.35,1.6)); box('ar_f2',(W-0.037,2.1,1.35),(0.025,0.5,0.45),'ash','art2'); box('ar_p2',(W-0.043,2.15,1.40),(0.006,0.4,0.35),'olive','art2'); box('ar_q2',(W-0.047,2.25,1.46),(0.004,0.2,0.15),'butter','art2')
group('clock',(0.6,L-0.03,1.75)); cyl('ck_b',(0.6,L-0.03,1.75),0.16,0.03,'char','clock'); cyl('ck_f',(0.6,L-0.05,1.75),0.135,0.012,'white','clock')
for o in ('ck_b','ck_f'): OB[o].rotation_euler=(math.radians(90),0,0)
box('ck_h',(0.595,L-0.06,1.75),(0.01,0.004,0.1),'char','clock'); box('ck_m',(0.6,L-0.06,1.745),(0.09,0.004,0.01),'terra','clock')
# ---------- BEFORE: full bed in the middle, dresser behind the door, desk, bookshelf, nightstand, moving boxes, swing door ----------
group('m_door',(2.5,-0.02,0)); DOOR=box('mD_leaf',(1.7,-0.04,0.0),(0.8,0.04,2.03),'oldwood','m_door',origin=(2.5,-0.02,0)); box('mD_knob',(1.76,0.0,0.95),(0.05,0.05,0.05),'metal',DOOR)
group('m_bed',(1.31,1.86,0)); box('mB_fr',(0.6,0.87,0),(1.42,1.98,0.3),'oldwood','m_bed'); box('mB_mat',(0.63,0.9,0.3),(1.37,1.905,0.2),'linen','m_bed'); box('mB_bl',(0.61,0.87,0.45),(1.40,1.2,0.08),'olive','m_bed'); box('mB_st',(0.61,1.45,0.53),(1.40,0.14,0.005),'oat','m_bed'); box('mB_cl',(0.85,1.0,0.53),(0.45,0.35,0.04),'teal','m_bed'); box('mB_hb',(0.6,2.77,0.3),(1.42,0.08,0.6),'oldwood','m_bed')
group('m_dress',(2.15,0.645,0)); box('mDr_b',(1.75,0.42,0),(0.8,0.45,0.85),'oldwood','m_dress')
for k,z in enumerate((0.1,0.38,0.62)): box(f'mDr_d{k}',(1.77,0.41,z),(0.76,0.01,0.2),'card','m_dress')
TOPB=box('mDr_box',(1.78,0.57,0.85),(0.28,0.30,0.30),'card','m_dress',origin=(1.92,0.87,0.85)); box('mDr_tape',(1.78,0.71,1.15),(0.28,0.02,0.002),'white',TOPB)
cyl('mDr_lamp',(2.35,0.62,1.0),0.09,0.3,'butter','m_dress')
group('m_desk',(0.27,0.65,0)); box('mK_t',(0.0,0.1,0.72),(0.55,1.1,0.04),'oldwood','m_desk'); box('mK_l1',(0.0,0.1,0),(0.55,0.04,0.72),'oldwood','m_desk'); box('mK_l2',(0.0,1.16,0),(0.55,0.04,0.72),'oldwood','m_desk')
box('mK_pc',(0.1,0.4,0.76),(0.3,0.4,0.25),'char','m_desk'); box('mK_bx',(0.05,0.15,0),(0.45,0.4,0.4),'card','m_desk')
group('m_shelf',(2.45,2.0,0)); box('mS_b',(2.3,1.6,0),(0.3,0.8,1.8),'oldwood','m_shelf')
for k in range(4): box(f'mS_bk{k}',(2.31,1.65,0.1+k*0.44),(0.2,0.7,0.3),['teal','terra','butter','oat'][k],'m_shelf')
group('m_ns',(0.35,2.6,0)); box('mN',(0.15,2.4,0),(0.4,0.4,0.55),'oldwood','m_ns')
group('m_boxes',(2.37,1.27,0))
for k,(z,c) in enumerate([(0.0,'card'),(0.38,'card'),(0.72,'oat')]): box(f'mX{k}',(2.15+k*0.02,1.0,z),(0.43-k*0.04,0.55-k*0.06,0.36 if k<2 else 0.28),c,'m_boxes')
# ---------- baked shading (Workbench FLAT + vertex colours) ----------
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

# ---------- timeline (EP-08: 26 s build + 3 s ending; motion from frame 1: the swing door bangs into the dresser) ----------
def clamp(x): return max(0.0,min(1.0,x))
def sm(x): x=clamp(x); return x*x*(3-2*x)
def back(x,s=1.9):
    x=clamp(x)-1; return 1+(s+1)*x**3+s*x*x
def u(f,a,b): return clamp((f-a)/float(b-a))
def pulse(f,a,b,c,d): return sm(u(f,a,b))*(1-sm(u(f,c,d)))
ST={}
for i,n in enumerate(['m_boxes','m_ns','m_shelf','m_desk','m_dress','m_bed','m_door']): ST[n]=(80+i*2,None,'x')
ST.update({'gma':(90,1,'stay'),
 'slide':(None,100,'drop'),
 'bed':(None,178,'drop'),'grab':(None,206,'pop'),
 'head':(None,258,'drop'),'niche':(None,280,'pop'),'nlamp':(None,292,'pop'),
 'clo':(None,346,'drop'),
 'chair':(None,436,'drop'),'plant':(None,468,'pop'),'art':(None,212,'pop'),'art2':(None,470,'pop'),'clock':(None,296,'pop'),
 'gwalk':(None,556,'win',640),
 'gbed':(None,648,'win',704),'ledb':(None,652,'pop')})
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
# hook: door swings in from 10 deg, bangs into the dresser at 31.7 deg (frame 8), bounces to 22 deg, hits again (frame 18), settles
BLOCK=31.7
def doorang(f):
    if f<=8: return 10+(BLOCK-10)*(u(f,1,8)**1.6)
    if f<=13: return BLOCK-9.5*math.sin(u(f,8,18)*math.pi)
    if f<=18: return BLOCK-9.5*math.sin(u(f,8,18)*math.pi)
    if f<=26: return BLOCK-3*math.sin(u(f,18,26)*math.pi)
    return BLOCK
def dresser_shake(f):
    s=0.0
    for a in (8,18):
        if a<=f<a+8: s+=0.025*math.sin((f-a)*2.2)*(1-(f-a)/8.0)
    return s
def boxtip(f):   # top box tips north off the dresser onto the bed (pivot = north-bottom edge)
    a=-math.radians(92)*sm(u(f,9,19)); dz=-0.36*(u(f,15,22)**2); dy=0.05*sm(u(f,15,22)); return a,dz,dy
def slidex(f): return -0.90*sm(u(f,128,146))*(1-sm(u(f,160,174)))-0.90*sm(u(f,560,572))
def cldoor(f): return 0.48*pulse(f,366,378,420,432)
def railz(f): return pulse(f,382,398,408,420)
def chairtilt(f): return math.radians(24)*pulse(f,462,476,490,502)
def walkpos(f):
    t=sm(u(f,566,626)); P=[Vector((2.1,-0.2,0)),Vector((2.1,0.6,0)),Vector((1.5,1.45,0))]
    if t<0.5: q=P[0].lerp(P[1],t*2)
    else: q=P[1].lerp(P[2],(t-0.5)*2)
    bob=0.012*abs(math.sin(f*0.42)) if 0<t<1 else 0
    return q-Vector((2.1,0.0,0))+Vector((0,0,bob))
def camA(az,el,dist,tgt,lens):
    a,e=math.radians(az),math.radians(el); t=Vector(tgt); return (tuple(t+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*dist),tgt,lens)
def mix(p,q,t): return (tuple(Vector(p[0]).lerp(Vector(q[0]),t)),tuple(Vector(p[1]).lerp(Vector(q[1]),t)),p[2]+(q[2]-p[2])*t)
HK0=((0.1,2.75,2.3),(1.95,0.45,0.95),15); HKa=((0.45,2.35,2.1),(2.05,0.35,0.85),18); HKb=((0.6,2.1,2.0),(2.05,0.3,0.8),19)
S1a=((0.6,2.45,1.75),(1.75,0.05,1.0),19); S1b=((0.75,2.3,1.65),(1.65,0.05,1.0),20)
S2a=((2.25,0.3,1.8),(0.45,1.75,0.3),20); S2b=((2.15,0.45,1.7),(0.45,1.75,0.3),20)
S3a=((1.1,0.75,1.55),(0.55,2.7,0.75),22); S3b=((1.0,0.95,1.45),(0.55,2.7,0.75),22)
S4a=((0.55,1.25,1.55),(2.3,1.4,1.0),21); S4b=((0.65,1.45,1.5),(2.3,1.4,1.0),21)
S5a=((0.75,0.65,1.55),(2.1,2.4,0.55),21); S5b=((0.8,0.85,1.5),(2.1,2.4,0.55),21)
S6a=camA(-148,54,6.0,(1.3,1.4,0.5),30); S6b=camA(-160,60,5.8,(1.3,1.4,0.5),30)
F1=((0.5,2.55,2.05),(1.85,0.55,0.55),18); F2=((0.6,2.45,1.95),(1.75,0.8,0.55),18)
D1=((1.9,0.45,1.55),(0.6,1.9,0.45),22); D2=((1.85,0.6,1.45),(0.6,1.9,0.45),22)
TOP=camA(-6,78,6.6,(1.3,1.42,0.3),35); TOPb=camA(0,83,6.9,(1.3,1.42,0.3),35)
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
SKIP=('lift','rail')
KIDS={}
for ob in OB.values():
    q=ob
    while q.parent is not None and not q.parent.name.startswith('G_'): q=q.parent
    if q.parent is not None: KIDS.setdefault(q.parent.name[2:],[]).append(ob)
SLB=SLD.location.copy(); CLB=CLD.location.copy(); TB=TOPB.location.copy()
def apply(f):
    for n,e in GR.items():
        if n in SKIP: continue
        off,s=gstate(n,f); e.location=GB[n]+off; e.scale=s
    GR['m_dress'].location=GR['m_dress'].location+Vector((0,dresser_shake(f),0))
    DOOR.rotation_euler=(0,0,-math.radians(doorang(f)))
    a,dz,dy=boxtip(f); TOPB.rotation_euler=(a,0,0); TOPB.location=TB+Vector((0,dy,dz))
    SLD.location=SLB+Vector((slidex(f),0,0)); CLD.location=CLB+Vector((0,cldoor(f),0))
    RAIL.location=GB['rail']+Vector((-0.28*railz(f),0,-0.62*railz(f))) if f>=346 else GB['rail']
    LIFT.rotation_euler=(0,-chairtilt(f),0)
    GR['gwalk'].location=GB['gwalk']+walkpos(f)
    for n,e in GR.items():   # zero-scale groups: hide their meshes (degenerate geometry leaves shadow streaks)
        z=e.scale.length<1e-4 or (e.parent is not None and e.parent.scale.length<1e-4)
        for ob in KIDS.get(n,()): ob.hide_render=z
    p,t,l=cam_at(f); cam.location=p; cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cd.lens=l
    h=hidden(f)
    for n in HN: OB[n].hide_render=(n in h)
# ---------- render settings ----------
sc.render.engine='BLENDER_WORKBENCH'; sc.render.fps=FPS; sc.frame_start=1; sc.frame_end=NF
sh=sc.display.shading; sh.light='FLAT'; sh.color_type='VERTEX'; sh.show_shadows=bool(os.environ.get('SHADOWS'));  # off: Workbench shadow volumes leak a bright streak through the door opening on lavapipe
sh.shadow_intensity=0.33; sh.show_cavity=True; sh.cavity_type='BOTH'; sh.cavity_ridge_factor=0.6; sh.cavity_valley_factor=1.0; sh.curvature_ridge_factor=0.8; sh.curvature_valley_factor=1.0
sh.show_object_outline=False; sh.show_specular_highlight=True
sc.display.light_direction=(0.35,0.45,0.82); sc.display.shadow_focus=0.25; sc.display.render_aa='8'
w=bpy.data.worlds.new('w'); w.color=lin('#33263B')[:3]; sc.world=w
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
