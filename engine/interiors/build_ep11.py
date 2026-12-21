# Interiors EP-11 (64 sq ft bedroom, 8 x 8 ft: the bed goes up 4 ft on a wall-fixed platform, the closet = 2 rolling wardrobe carts under it,
# a wall-hung desk under the window, a shelf over the door, an ottoman that is the laundry basket).
# NEW OPENING RULE test #1 (srm.md MA'LUMOT 19-dek): frame 0 = messy room + big "64 SQ FT" label, the platform drops in inside 1 s,
# the person appears only after step 5 (MORNING / NIGHT beats).
# Blender 5.3 Workbench. Opening motion: top box tumbles off the stack, a shirt slides off the overloaded rack, the floor mattress and the
# dresser fly out, the platform drops (lands at frame 29 = 0.97 s).
# Usage: python build_ep11.py [test f1,f2,.. | still F out.jpg | frames A B dir] [scale%]   (work dir: env EP11W)
import bpy, bmesh, sys, math, os
from mathutils import Vector, Matrix
FPS=30; NF=690
args=sys.argv[1:]
WORK=os.environ.get('EP11W','/tmp/ep11')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return [x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in c]+[1]
MAT={}
def mat(name,hexc,rough=0.6,metal=0.0):
    m=bpy.data.materials.new(name); m.diffuse_color=lin(hexc); m.roughness=rough; m.metallic=metal; MAT[name]=m; return m
# EP-11 palette: cobalt / coral / lemon / mint, walnut + light oak, ink; background deep wine
mat('wall','#F1EEE9',0.9); mat('oak','#D9B98C',0.55); mat('white','#FAFAF7',0.45)
mat('cobalt','#2F5DA8',0.8); mat('coral','#EE6C4D',0.8); mat('lemon','#F2C94C',0.8); mat('mint','#8FD3C1',0.8); mat('walnut','#9A6A44',0.6)
mat('ink','#1F2430',0.4); mat('oat','#EFE6D6',0.95); mat('glass','#C4E0EA',0.15); mat('metal','#C9CCD1',0.3,0.8); mat('blush','#F2B8B0',0.8)
mat('card','#C49A6C',0.9); mat('plant','#3F7F4A',0.9); mat('skin','#D9AE8E',0.8); mat('hairb','#4A2F22',0.8); mat('denim','#4F6E92',0.8)
mat('grey','#8C939C',0.7); mat('led','#FFE7B0',1.0); mat('olive','#7A8B4A',0.8)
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
def person(g,base,h,shirt,parent,hair='hairb',bun=False,face='W'):
    x,y,z=base; s=h/1.2
    cyl(g+'_l1',(x,y-0.05*s,z+0.26*s),0.045*s,0.52*s,'ink',parent); cyl(g+'_l2',(x,y+0.05*s,z+0.26*s),0.045*s,0.52*s,'ink',parent)
    cyl(g+'_t',(x,y,z+0.73*s),0.12*s,0.42*s,shirt,parent); ball(g+'_h',(x,y,z+1.07*s),0.1*s,'skin',parent); ball(g+'_hr',(x+0.012,y,z+1.105*s),0.093*s,hair,parent)
    if bun: ball(g+'_bun',(x+0.06*s,y,z+1.15*s),0.045*s,hair,parent)
    for k,dy in enumerate((-0.16,0.16)):   # arms reach forward (west) toward the cart
        a=cyl(f'{g}_a{k+1}',(x-0.08*s,y+dy*s*0.9,z+0.80*s),0.035*s,0.36*s,shirt,parent); a.rotation_euler=(0,math.radians(-55),0)
def shirt(p,x0,y,zt,m,g,long=0.8):   # garment hanging from a rail along y at height zt: hanger + body (thin in y)
    box(p+'_hg',(x0+0.06,y-0.004,zt-0.03),(0.4,0.008,0.03),'metal',g); box(p+'_b',(x0+0.04,y-0.012,zt-0.03-long),(0.46,0.024,long),m,g)
# ---------- shell (EP-11: 2.44 x 2.44 x 2.5 m = 5.954 m2 = 64.1 sq ft, 8 x 8 ft) ----------
W,L,H=2.44,2.44,2.5; T=0.1
box('floor',(-T,-T,-0.12),(W+2*T,L+2*T,0.12),'oak')
mat('flA','#DDBF94',0.5); mat('flB','#CBAB7E',0.5); mat('base','#3B2B33',0.6)
for i in range(10): box(f'plank{i}',(0,i*L/10+0.002,0.0),(W,L/10-0.004,0.003),'flA' if i%2 else 'flB')   # planks run east-west (EP-10 ran north-south)
box('wallW',(-T,-T,0),(T,L+2*T,H),'wall'); box('wallE',(W,-T,0),(T,L+2*T,H),'wall')
box('wallN_a',(-T,L,0),(1.6+T,T,H),'wall'); box('wallN_b',(2.3,L,0),(W-2.3+T,T,H),'wall'); box('wallN_c',(1.58,L,0),(0.74,T,0.9),'wall'); box('wallN_d',(1.58,L,2.1),(0.74,T,0.4),'wall')
box('win_glass',(1.6,L+0.04,0.9),(0.7,0.02,1.2),'glass')
for n,(p,s) in {'l':((1.6,L+0.02,0.9),(0.04,0.06,1.2)),'r':((2.26,L+0.02,0.9),(0.04,0.06,1.2)),'t':((1.6,L+0.02,2.06),(0.7,0.06,0.04)),'b':((1.6,L+0.02,0.9),(0.7,0.06,0.04)),'m':((1.93,L+0.02,0.9),(0.03,0.05,1.2))}.items(): box('win_f'+n,p,s,'white')
box('wallS_a',(-T,-T,0),(1.55+T,T,H),'wall'); box('wallS_b',(2.35,-T,0),(W-2.35+T,T,H),'wall'); box('wallS_c',(1.53,-T,2.04),(0.84,T,0.46),'wall')
box('ceil',(-T,-T,H),(W+2*T,L+2*T,0.08),'wall'); OB['ceil'].display.show_shadows=False
group('door',(2.35,0.0,0)); DOOR=box('dr_leaf',(1.55,-0.04,0.0),(0.8,0.04,2.03),'white','door',origin=(2.35,-0.02,0)); box('dr_knob',(1.6,0.0,0.95),(0.05,0.05,0.05),'metal',DOOR)
DOOR.rotation_euler=(0,0,math.radians(-84))   # open inward, resting along the east wall (room-side face then faces the wall)
BS={'S':[((0,0,0),(1.55,0.015,0.09)),((2.35,0,0),(0.09,0.015,0.09))],'N':[((0,L-0.015,0),(W,0.015,0.09))],'W':[((0,0,0),(0.015,L,0.09))],'E':[((W-0.015,0,0),(0.015,L,0.09))]}
BSN={k:[] for k in BS}
for k,lst in BS.items():
    for i,(p0,sz) in enumerate(lst): box(f'bs_{k}{i}',p0,sz,'base'); BSN[k].append(f'bs_{k}{i}')
# wall dressing (keeps big wall planes from reading as flat empty panels): switch, socket, framed prints, clock
box('sw',(W-0.012,0.95,1.05),(0.012,0.08,0.12),'white'); box('sock',(0.0,0.3,0.3),(0.012,0.08,0.08),'white')
box('pr1',(0.0,0.9,1.95),(0.02,0.42,0.32),'cobalt'); box('pr1i',(0.02,0.94,1.99),(0.004,0.34,0.24),'lemon')
box('pr2',(0.0,1.5,1.85),(0.02,0.3,0.42),'coral'); box('pr2i',(0.02,1.54,1.89),(0.004,0.22,0.34),'oat')
box('pr3',(0.7,L-0.02,1.9),(0.36,0.02,0.36),'mint'); box('pr3i',(0.74,L-0.024,1.94),(0.28,0.004,0.28),'white')
cyl('clk',(1.32,L-0.02,2.15),0.12,0.025,'ink',seg=24); OB['clk'].rotation_euler=(math.radians(90),0,0); cyl('clkf',(1.32,L-0.035,2.15),0.1,0.01,'white',seg=24); OB['clkf'].rotation_euler=(math.radians(90),0,0)
for k,y in enumerate((1.05,1.25,1.45)): box(f'hk{k}',(W-0.06,y,1.62),(0.06,0.03,0.03),'metal')
box('hkb',(W-0.02,0.98,1.58),(0.02,0.56,0.1),'oak'); box('robe',(W-0.1,1.2,0.95),(0.08,0.36,0.66),'blush'); box('bag',(W-0.09,1.4,1.2),(0.07,0.24,0.32),'lemon')
SOUTH=['wallS_a','wallS_b','wallS_c']+BSN['S']; EAST=['wallE','sw','hk0','hk1','hk2','hkb','robe','bag']+BSN['E']; NORTH=['wallN_a','wallN_b','wallN_c','wallN_d','win_glass','win_fl','win_fr','win_ft','win_fb','win_fm','pr3','pr3i','clk','clkf']+BSN['N']; WEST=['wallW','sock','pr1','pr1i','pr2','pr2i']+BSN['W']

# ---------- AFTER ----------
# 1 platform bed on the west wall: x 0-1.44, y 0.53-2.44, deck z 1.08-1.20 (ledgers fixed to W + N walls, 2 posts on the open side),
#   full mattress 1.37 x 1.91 (z 1.20-1.40), guard rail 0.32 above the mattress, ladder on the south face (x 0.9-1.32)
group('plat',(0.72,1.48,1.14))
box('pl_deck',(0.0,0.53,1.08),(1.44,1.91,0.12),'walnut','plat'); box('pl_lw',(0.0,0.53,0.96),(0.04,1.91,0.12),'walnut','plat'); box('pl_ln',(0.0,2.40,0.96),(1.44,0.04,0.12),'walnut','plat')
box('pl_p1',(1.36,0.53,0.0),(0.08,0.08,1.08),'walnut','plat'); box('pl_p2',(1.36,2.36,0.0),(0.08,0.08,1.08),'walnut','plat')
box('pl_led',(1.38,0.62,1.065),(0.04,1.72,0.012),'led','plat')
group('pmat',(0.72,1.48,1.3)); box('pm_m',(0.035,0.55,1.2),(1.37,1.87,0.2),'oat','pmat'); box('pm_d',(0.05,0.56,1.40),(1.34,1.2,0.05),'cobalt','pmat'); box('pm_d2',(0.05,1.72,1.40),(1.34,0.1,0.052),'lemon','pmat')
box('pm_p1',(0.08,2.0,1.40),(0.6,0.36,0.1),'white','pmat'); box('pm_p2',(0.74,2.0,1.40),(0.6,0.36,0.1),'blush','pmat')
group('rail',(1.42,1.2,1.45)); box('rl_e',(1.40,0.53,1.66),(0.04,1.83,0.06),'walnut','rail')
for k,y in enumerate((0.57,1.0,1.45,1.9,2.32)): box(f'rl_v{k}',(1.405,y,1.2),(0.03,0.04,0.46),'walnut','rail')
box('rl_s',(0.0,0.53,1.66),(0.88,0.04,0.06),'walnut','rail'); box('rl_sv',(0.86,0.53,1.2),(0.04,0.04,0.46),'walnut','rail')
group('lad',(1.11,0.4,0.8))
for k,x in enumerate((0.9,1.28)):
    r=box(f'ld_r{k}',(x,0.36,0.0),(0.04,0.05,1.68),'oak','lad',origin=(x+0.02,0.25,0.0)); r.rotation_euler=(math.radians(-13),0,0)
for k in range(5):
    z=0.28+0.27*k; y=0.25+z*math.tan(math.radians(13))+0.08
    box(f'ld_s{k}',(0.92,y-0.02,z),(0.38,0.04,0.035),'oak','lad')
# 2 closet = 2 rolling wardrobe carts under the platform: x 0.89-1.44 (0.55 deep), C1 y 0.76-1.34, C2 y 1.37-1.94, h 1.02, rail at 0.98; pull out 0.55 east
def cart(g,y0,cols):
    box(g+'_b',(0.89,y0,0.06),(0.55,0.58,0.03),'ink',g); box(g+'_f',(1.41,y0,0.06),(0.03,0.58,0.96),'mint' if g=='c1' else 'coral',g)
    box(g+'_k',(1.44,y0+0.24,0.55),(0.025,0.1,0.04),'metal',g); box(g+'_bk',(0.89,y0,0.06),(0.02,0.58,0.96),'ink',g)
    for j,(xx,yy) in enumerate(((0.91,y0+0.02),(1.37,y0+0.02),(0.91,y0+0.54),(1.37,y0+0.54))): box(f'{g}_s{j}',(xx,yy,0.06),(0.03,0.025,0.96),'ink',g)   # open sides: garments show
    for j,yy in enumerate((y0+0.02,y0+0.54)): box(f'{g}_tp{j}',(0.91,yy,0.99),(0.5,0.025,0.03),'ink',g)
    cyl(g+'_rod',(1.16,y0+0.29,0.98),0.012,0.56,'metal',g).rotation_euler=(math.radians(90),0,0)
    for j,yy in enumerate((y0+0.08,y0+0.2,y0+0.32,y0+0.44)):   # garments: hanger along x (thin in y), 0.46 wide, 0.8 long
        box(f'{g}_h{j}',(0.93,yy-0.004,0.95),(0.46,0.008,0.03),'metal',g); box(f'{g}_g{j}',(0.94,yy-0.016,0.17),(0.44,0.032,0.78),cols[j%len(cols)],g)
    for j,(xx,yy) in enumerate(((0.95,y0+0.05),(1.37,y0+0.05),(0.95,y0+0.53),(1.37,y0+0.53))): cyl(f'{g}_w{j}',(xx,yy,0.03),0.028,0.05,'grey',g,seg=10)
group('c1',(1.16,1.05,0.5)); cart('c1',0.76,['cobalt','lemon','blush','denim'])
group('c2',(1.16,1.66,0.5)); cart('c2',1.37,['coral','oat','olive','cobalt'])
group('under',(0.4,1.6,0.2)); box('un_s',(0.06,1.3,0.0),(0.72,0.45,0.28),'lemon','under'); box('un_b1',(0.1,1.85,0.0),(0.5,0.42,0.36),'card','under'); box('un_b2',(0.1,0.85,0.0),(0.6,0.4,0.3),'card','under')
# 3 wall-hung desk under the window: x 1.52-2.42, y 1.96-2.44, top z 0.74-0.77, 2 brackets, lamp, laptop, plant, cork strip
group('desk',(1.97,2.2,0.75))
box('dk_t',(1.52,1.96,0.74),(0.9,0.48,0.03),'oak','desk'); box('dk_a',(1.52,2.4,0.4),(0.9,0.04,0.34),'oak','desk')
for k,x in enumerate((1.58,2.34)): box(f'dk_br{k}',(x,2.1,0.5),(0.03,0.34,0.24),'ink','desk')
group('dkit',(1.95,2.2,0.8)); box('lp_b',(1.8,2.02,0.77),(0.34,0.24,0.018),'grey','dkit'); box('lp_s',(1.8,2.25,0.788),(0.34,0.015,0.22),'ink','dkit')
cyl('dk_lamp',(2.3,2.3,0.92),0.06,0.3,'coral','dkit',r2=0.03); cyl('dk_pot',(1.62,2.32,0.83),0.05,0.12,'lemon','dkit'); ball('dk_pl',(1.62,2.32,0.94),0.08,'plant','dkit',sub=1)
# 4 shelf over the door: south wall x 1.35-2.44, y 0-0.28, z 2.12; 3 boxes on it; mirror on the inside of the door leaf
group('shelf',(1.9,0.14,2.13)); box('sh_t',(1.35,0.0,2.12),(1.09,0.28,0.025),'oak','shelf')
for k,x in enumerate((1.4,2.36)): box(f'sh_br{k}',(x,0.0,1.98),(0.03,0.24,0.14),'ink','shelf')
for k,(x,m) in enumerate(((1.42,'cobalt'),(1.78,'coral'),(2.12,'mint'))):
    group(f'sb{k}',(x+0.15,0.13,2.29)); box(f'sbx{k}',(x,0.02,2.145),(0.3,0.25,0.28),m,f'sb{k}'); box(f'sbl{k}',(x+0.1,0.018,2.24),(0.1,0.006,0.06),'white',f'sb{k}')
MG=group('mir',(1.95,0.006,1.05)); par(MG,DOOR); box('mi_f',(1.66,0.0,0.25),(0.58,0.012,1.6),'ink','mir'); box('mi_g',(1.69,0.012,0.28),(0.52,0.006,1.54),'glass','mir')   # on the room side of the leaf: seen once the door closes
# 5 ottoman = laundry basket: 0.42 x 0.42 x 0.45 at x 1.75-2.17, y 1.45-1.87 (desk seat), lid lifts
group('otto',(1.96,1.66,0.2)); box('ot_b',(1.75,1.45,0.0),(0.42,0.42,0.38),'cobalt','otto'); box('ot_in',(1.78,1.48,0.3),(0.36,0.36,0.08),'oat','otto')
LIDO=group('olid',(1.96,1.87,0.42)); par(LIDO,'otto'); box('ot_l',(1.74,1.44,0.38),(0.44,0.44,0.08),'lemon','olid',origin=(1.96,1.87,0.42))
# people (only after step 5): MORNING she picks a shirt from cart 1; NIGHT she is up on the platform
group('wom',(2.2,1.05,0)); person('wo',(2.2,1.05,0.0),1.36,'coral','wom',bun=True)
group('sleep',(0.7,1.6,1.45)); box('sl_bump',(0.12,0.75,1.40),(1.1,1.2,0.14),'cobalt','sleep'); ball('sl_h',(0.72,2.12,1.55),0.1,'skin','sleep'); ball('sl_hr',(0.72,2.18,1.58),0.095,'hairb','sleep')
group('rlamp',(0.06,2.3,1.75)); box('rl_arm',(0.0,2.26,1.7),(0.18,0.03,0.03),'ink','rlamp'); cyl('rl_sh',(0.18,2.27,1.66),0.06,0.1,'lemon','rlamp',r2=0.035)
# ---------- BEFORE: mattress on the floor, overloaded rolling rack, dresser, stack of boxes, open suitcase, laundry ----------
group('m_mat',(0.9,1.4,0.1)); box('mM_m',(0.25,0.45,0.0),(1.37,1.91,0.2),'oat','m_mat'); box('mM_d',(0.3,0.5,0.2),(1.2,1.2,0.07),'coral','m_mat'); box('mM_p',(0.35,1.95,0.2),(0.55,0.35,0.11),'white','m_mat')
MPIL=group('mpil',(1.1,2.1,0.26)); par(MPIL,'m_mat'); box('mM_p2',(0.95,1.95,0.2),(0.55,0.35,0.11),'blush','mpil')
group('m_dres',(0.25,0.0,0)); box('mD_b',(0.02,0.0,0.0),(0.8,0.42,0.9),'walnut','m_dres')
for k in range(3): box(f'mD_d{k}',(0.06,0.42,0.06+0.28*k),(0.72,0.02,0.24),'card','m_dres')
box('mD_t',(0.2,0.12,0.9),(0.3,0.2,0.12),'lemon','m_dres')
group('m_rack',(2.05,1.4,0.9)); box('mR_b',(1.84,0.85,0.04),(0.42,1.1,0.03),'ink','m_rack')
for k,y in enumerate((0.86,1.92)): box(f'mR_u{k}',(2.04,y,0.04),(0.03,0.03,1.55),'metal','m_rack')
cyl('mR_rod',(2.055,1.405,1.58),0.014,1.1,'metal','m_rack').rotation_euler=(math.radians(90),0,0)
RC=['cobalt','lemon','coral','mint','denim','blush','olive','oat','coral','cobalt','lemon','mint','denim']
for j in range(13):
    yy=0.9+j*0.077; box(f'mR_g{j}',(1.84,yy-0.016,0.72),(0.44,0.034,0.84),RC[j],'m_rack')
MSH=group('mshirt',(2.05,1.92,1.2)); par(MSH,'m_rack'); box('mR_fall',(1.83,1.9,0.7),(0.46,0.04,0.86),'coral','mshirt')
group('m_box',(1.95,0.35,0)); box('mB_1',(1.68,0.12,0.0),(0.5,0.42,0.36),'card','m_box'); box('mB_2',(1.72,0.15,0.36),(0.44,0.38,0.32),'card','m_box')
box('mB_t1',(1.68,0.32,0.355),(0.5,0.04,0.008),'lemon','m_box')
MTOP=group('mtop',(1.95,0.33,0.82)); par(MTOP,'m_box'); box('mB_3',(1.76,0.17,0.68),(0.38,0.32,0.28),'card','mtop'); box('mB_t3',(1.76,0.31,0.955),(0.38,0.04,0.008),'coral','mtop')
group('m_suit',(1.95,2.0,0.1)); box('mS_b',(1.6,1.55,0.0),(0.7,0.45,0.22),'mint','m_suit'); box('mS_l',(1.6,2.0,0.0),(0.7,0.42,0.06),'mint','m_suit')
box('mS_c',(1.65,1.6,0.22),(0.3,0.3,0.06),'cobalt','m_suit'); box('mS_c2',(1.95,1.62,0.22),(0.3,0.28,0.05),'lemon','m_suit')
group('m_laun',(0.45,0.26,0)); ball('mL_1',(0.4,0.26,0.06),0.12,'denim','m_laun'); ball('mL_2',(0.55,0.33,0.05),0.1,'coral','m_laun'); ball('mL_3',(0.47,0.14,0.04),0.08,'oat','m_laun')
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
# ---------- timeline (23 s build + 3 s ending in post; motion from frame 1) ----------
def clamp(x): return max(0.0,min(1.0,x))
def sm(x): x=clamp(x); return x*x*(3-2*x)
def back(x,s=1.9):
    x=clamp(x)-1; return 1+(s+1)*x**3+s*x*x
def u(f,a,b): return clamp((f-a)/float(b-a))
def pulse(f,a,b,c,d): return sm(u(f,a,b))*(1-sm(u(f,c,d)))
ST={'m_mat':(5,None,'x'),'m_dres':(8,None,'x'),'m_rack':(98,None,'x'),'m_suit':(101,None,'x'),'m_box':(272,None,'x'),'m_laun':(366,None,'x'),
 'plat':(None,10,'drop'),'lad':(None,40,'pop'),'rail':(None,50,'pop'),'pmat':(None,60,'drop'),
 'c1':(None,104,'slide'),'c2':(None,114,'slide'),'under':(None,128,'pop'),
 'desk':(None,184,'drop'),'dkit':(None,204,'pop'),
 'shelf':(None,260,'drop'),'sb0':(None,282,'pop'),'sb1':(None,290,'pop'),'sb2':(None,298,'pop'),'mir':(None,312,'pop'),
 'otto':(None,340,'pop'),
 'wom':(None,462,'win',532),'sleep':(None,552,'win',612),'rlamp':(None,552,'pop')}
ENT=17
def gstate(name,f):
    ex,en,kind=ST[name][:3]; Z=Vector((0,0,0)); O=Vector((1,1,1))
    if en is None:   # mess flies up and shrinks out
        if f<ex: return Z,O
        t=u(f,ex,ex+12); e=t*t
        if t>=1: return Z,Vector((0,0,0))
        return Vector((0,0,3.0*e)),O*(1-0.85*e)
    if f<en: return Z,Vector((0,0,0))
    t=u(f,en,en+ENT)
    if kind=='win':
        end=ST[name][3]; s=max(0.001,back(u(f,en,en+12),2.4))*(1-sm(u(f,end,end+8)))
        return Z,(Vector((s,s,s)) if s>0.002 else Vector((0,0,0)))
    if kind=='drop':
        e=1-back(t,1.4); sq=1+0.10*math.sin(clamp((t-0.72)/0.28)*math.pi) if t>0.72 else 1
        return Vector((0,0,2.8*max(e,0))),Vector((sq,sq,(1/sq)**2 if sq!=1 else 1))*min(1,t*6)
    if kind=='slide':   # carts roll in from the east (outside the cut-away wall) with a small overshoot
        e=1-back(u(f,en,en+16),1.2); return Vector((1.8*e,0,0)),O
    if kind=='pop':
        s=max(0.001,back(u(f,en,en+12),2.4)); return Z,Vector((s,s,s))
def mtop(f):   # top box tumbles off the stack toward the camera (frames 1-16), lands tilted
    q=u(f,1,16); return Vector((0.28*q,-0.05*q,-0.62*q*q)), math.radians(-70)*sm(q)
def mshirt(f):   # one shirt slides off the end of the overloaded rack and drops (frames 1-14)
    q=u(f,1,14); return Vector((0.05*q,0.12*q,-0.62*q*q)), math.radians(35)*q
def mpil(f):     # pillow bounces once on the floor mattress
    return Vector((0,0,0.18*math.sin(math.pi*u(f,1,9))))
def cartx(n,f):
    if n=='c1': return 0.55*(pulse(f,140,152,164,176)+pulse(f,470,482,522,534))
    return 0.55*pulse(f,148,160,172,184)
def olid(f): return math.radians(-78)*pulse(f,352,362,384,394)
def camA(az,el,dist,tgt,lens):
    a,e=math.radians(az),math.radians(el); t=Vector(tgt); return (tuple(t+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*dist),tgt,lens)
def mix(p,q,t): return (tuple(Vector(p[0]).lerp(Vector(q[0]),t)),tuple(Vector(p[1]).lerp(Vector(q[1]),t)),p[2]+(q[2]-p[2])*t)
# hook: dollhouse cut-away from OUTSIDE the south-east corner (EP-10 inside SW, EP-09 NE, EP-08 NW), slow push-in
HK0=camA(48,40,5.0,(1.15,1.2,0.95),28); HKa=camA(45,38,4.7,(1.1,1.2,0.95),28); HKb=camA(41,36,4.4,(1.05,1.25,0.95),28)
S2a=camA(74,16,3.9,(1.05,1.4,0.6),24); S2b=camA(62,20,3.6,(1.1,1.35,0.6),24)
S3a=camA(12,24,3.6,(1.95,2.05,0.95),26); S3b=camA(20,28,3.3,(1.95,2.05,0.95),26)
S4a=((1.75,2.3,1.5),(1.9,0.0,1.75),17); S4b=((1.85,2.25,1.45),(1.9,0.0,1.7),18)
S5a=camA(30,38,2.9,(1.9,1.55,0.35),26); S5b=camA(40,42,2.7,(1.9,1.6,0.35),26)
S6a=camA(60,58,6.3,(1.2,1.25,0.6),28); S6b=camA(68,62,6.1,(1.2,1.25,0.6),28)
M1=camA(88,8,3.6,(1.6,1.1,0.85),24); M2=camA(82,10,3.4,(1.6,1.1,0.85),24)
N1=camA(62,22,3.9,(0.8,1.5,1.35),26); N2=camA(70,24,3.6,(0.8,1.5,1.35),26)
TOP=camA(30,80,7.0,(1.22,1.22,0.3),32); TOPb=camA(18,84,7.2,(1.22,1.22,0.3),32)
def cam_at(f):
    if os.environ.get('CAMT'): return eval(os.environ['CAMT'])
    if f<=30: return mix(HK0,HKa,u(f,1,30)*0.85+0.15*sm(u(f,1,30)))
    if f<=99: return mix(HKa,HKb,sm(u(f,31,99)))
    if f<=179: return mix(S2a,S2b,sm(u(f,100,179)))
    if f<=255: return mix(S3a,S3b,sm(u(f,180,255)))
    if f<=333: return mix(S4a,S4b,sm(u(f,256,333)))
    if f<=403: return mix(S5a,S5b,sm(u(f,334,403)))
    if f<=457: return mix(S6a,S6b,sm(u(f,404,457)))
    if f<=543: return mix(M1,M2,sm(u(f,458,543)))
    if f<=615: return mix(N1,N2,sm(u(f,544,615)))
    return mix(TOP,TOPb,sm(u(f,616,NF)))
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
SKIP=('mtop','mshirt','mpil','olid','door')
KIDS={}
for ob in OB.values():
    q=ob.parent
    while q is not None and q.name[2:] in SKIP: q=q.parent
    if q is not None: KIDS.setdefault(q.name[2:],[]).append(ob)
def apply(f):
    for n,e in GR.items():
        if n in SKIP or n not in ST: continue
        off,s=gstate(n,f); e.location=GB[n]+off; e.scale=s
    for n in ('c1','c2'): GR[n].location=GR[n].location+Vector((cartx(n,f),0,0))
    so,sr=mtop(f); MTOP.location=GB['mtop']+so; MTOP.rotation_euler=(sr,0,sr*0.3)
    so,sr=mshirt(f); MSH.location=GB['mshirt']+so; MSH.rotation_euler=(sr,0,0)
    MPIL.location=GB['mpil']+mpil(f)
    LIDO.rotation_euler=(olid(f),0,0)
    DOOR.rotation_euler=(0,0,math.radians(-84)*(1-sm(u(f,298,312))))   # step 4: the door swings shut, the mirror on it shows
    for n,e in GR.items():   # zero-scale groups: hide their meshes
        z=e.scale.length<1e-4 or (e.parent is not None and e.parent.scale.length<1e-4)
        if n in SKIP: continue
        for ob in KIDS.get(n,()): ob.hide_render=z
    p,t,l=cam_at(f); cam.location=p; cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cd.lens=l
    h=hidden(f)
    for n in HN: OB[n].hide_render=(n in h)
    dh=p[0]>W-0.05 or p[1]<0   # leaf open = along the east wall, closed = in the south wall: hide it whenever that wall is cut away
    for n in ('dr_leaf','dr_knob'): OB[n].hide_render=dh
    if dh:
        for ob in KIDS.get('mir',()): ob.hide_render=True
    if p[1]<0:   # the over-door shelf hangs on the south wall: when that wall is cut away it would float in front of the room
        for n in ('shelf','sb0','sb1','sb2'):
            for ob in KIDS.get(n,()): ob.hide_render=True
# ---------- render settings ----------
sc.render.engine='BLENDER_WORKBENCH'; sc.render.fps=FPS; sc.frame_start=1; sc.frame_end=NF
sh=sc.display.shading; sh.light='FLAT'; sh.color_type='VERTEX'; sh.show_shadows=bool(os.environ.get('SHADOWS'))
sh.shadow_intensity=0.33; sh.show_cavity=True; sh.cavity_type='BOTH'; sh.cavity_ridge_factor=0.6; sh.cavity_valley_factor=1.0; sh.curvature_ridge_factor=0.8; sh.curvature_valley_factor=1.0
sh.show_object_outline=False; sh.show_specular_highlight=True
sc.display.light_direction=(-0.35,0.45,0.82); sc.display.shadow_focus=0.25; sc.display.render_aa='8'
w=bpy.data.worlds.new('w'); w.color=lin('#3A1E2A')[:3]; sc.world=w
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
