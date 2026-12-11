# Interiors EP-01 scene build + bake (Blender 5.3, Workbench). Usage: python3 build_ep01.py [test f1,f2,.. | seg A B out.mp4] [scale%]
import bpy, bmesh, sys, math
from mathutils import Vector, Matrix
FPS=30; NF=840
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
mat('wall','#E9E3D6',0.9); mat('floor','#B58A5A',0.5); mat('oak','#C9A77A',0.55); mat('white','#FAFAF7',0.45); mat('accent','#5E8C7B',0.7)
mat('dark','#2B2B2E',0.4); mat('linen','#F1ECE2',0.95); mat('glass','#BFE3F2',0.15); mat('metal','#B9BCC2',0.3,0.8); mat('led','#FFE2A6',1.0)
mat('rust','#D9774A',0.8); mat('mustard','#E0B13C',0.8); mat('navy','#33507A',0.8); mat('plant','#4E8F4A',0.9); mat('rug','#E7DCC8',1.0); mat('pink','#E3A6A0',0.8)
mat('inner','#EDE6D8',0.8); mat('plankline','#9C7447',0.6)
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

# ---------- shell (EP-02: 2.4 x 3.3 x 2.7 m = 85 sq ft) ----------
W,L,H=2.4,3.3,2.7; T=0.1
box('floor',(-T,-T,-0.12),(W+2*T,L+2*T,0.12),'floor')
for i in range(1,12): box(f'plank{i}',(i*W/12-0.003,0,0.0),(0.006,L,0.002),'plankline')
box('wallW',(-T,-T,0),(T,L+2*T,H),'wall')
# north wall, window x 1.05-1.70, z 0.9-2.3
box('wallN_a',(0,L,0),(1.05,T,H),'wall'); box('wallN_b',(1.70,L,0),(0.70,T,H),'wall'); box('wallN_c',(1.05,L,0),(0.65,T,0.9),'wall'); box('wallN_d',(1.05,L,2.3),(0.65,T,0.4),'wall')
box('win_glass',(1.05,L+0.04,0.9),(0.65,0.02,1.4),'glass'); box('win_sill',(1.0,L-0.06,0.86),(0.75,0.1,0.04),'white')
for n,(p,s) in {'l':((1.05,L+0.02,0.9),(0.04,0.06,1.4)),'r':((1.66,L+0.02,0.9),(0.04,0.06,1.4)),'t':((1.05,L+0.02,2.26),(0.65,0.06,0.04)),'b':((1.05,L+0.02,0.9),(0.65,0.06,0.04))}.items(): box('win_f'+n,p,s,'white')
# south wall, door x 1.5-2.3
box('wallS_a',(0,-T,0),(1.5,T,H),'wall'); box('wallS_b',(2.3,-T,0),(0.1,T,H),'wall'); box('wallS_c',(1.5,-T,2.05),(0.8,T,0.65),'wall'); box('door_leaf',(1.5,-0.07,0),(0.8,0.04,2.05),'white'); box('door_knob',(1.58,-0.03,1.0),(0.05,0.05,0.05),'metal')
box('wallE',(W,-T,0),(T,L+2*T,H),'wall')
box('ceil',(-T,-T,H),(W+2*T,L+2*T,0.08),'wall'); OB['ceil'].display.show_shadows=False
SOUTH=['wallS_a','wallS_b','wallS_c','door_leaf','door_knob']; EAST=['wallE']; WEST=['wallW']

# ---------- furniture ----------
# 1 loft frame: deck x 0-1.0, y 1.25-3.3, top 1.60
group('loft',(0.5,2.275,0))
box('lf_deck',(0,1.25,1.54),(1.0,2.05,0.06),'oak','loft'); box('lf_beamE',(0.94,1.25,1.42),(0.06,2.05,0.12),'oak','loft'); box('lf_beamS',(0,1.25,1.42),(1.0,0.06,0.12),'oak','loft')
box('lf_post1',(0.93,1.25,0),(0.07,0.07,1.42),'oak','loft'); box('lf_post2',(0.93,3.23,0),(0.07,0.07,1.42),'oak','loft')
# 2 mattress + rail
group('mat',(0.5,2.275,1.6))
box('mattress',(0.02,1.3,1.60),(0.94,1.95,0.18),'linen','mat'); box('blanket',(0.01,1.29,1.66),(0.96,1.2,0.135),'accent','mat'); box('blanket_fold',(0.01,2.45,1.785),(0.96,0.16,0.03),'linen','mat')
box('pillow',(0.2,2.82,1.78),(0.6,0.36,0.1),'white','mat'); box('pillow2',(0.3,2.7,1.78),(0.4,0.28,0.08),'mustard','mat')
group('rail',(0.98,2.275,1.6))
box('rl_top',(0.96,1.25,2.05),(0.04,2.05,0.04),'oak','rail'); box('rl_mid',(0.97,1.25,1.85),(0.02,2.05,0.03),'oak','rail')
for i,y in enumerate([1.25,1.93,2.61,3.26]): box(f'rl_p{i}',(0.96,y,1.6),(0.04,0.04,0.45),'oak','rail')
box('rl_s_top',(0.5,1.25,2.05),(0.5,0.04,0.04),'oak','rail'); box('rl_s_p',(0.5,1.25,1.6),(0.04,0.04,0.45),'oak','rail')
# 3 stairs = drawers: 5 steps, rise 0.2667, tread 0.25, x 0-0.5, y 0-1.25 (bottom at the south wall)
group('stairs',(0.25,0.625,0))
RISE=1.6/6; SD=[]
scol=['rust','navy','mustard','accent','pink']
for i in range(5):
    y=i*0.25; hgt=(i+1)*RISE
    box(f'st_car{i}',(0,y,0),(0.48,0.25,hgt-RISE),'white','stairs') if i>0 else None
    box(f'st_tread{i}',(0,y,hgt-0.03),(0.5,0.25,0.03),'oak','stairs')
    box(f'st_side{i}',(0,y,hgt-RISE),(0.02,0.25,RISE-0.03),'white','stairs')
    for k in range(i): box(f'st_gap{i}_{k}',(0.48,y+0.01,(k+1)*RISE-0.008),(0.006,0.23,0.008),'dark','stairs'); box(f'st_h{i}_{k}',(0.482,y+0.08,(k+0.5)*RISE),(0.01,0.09,0.018),'oak','stairs')
    d=box(f'st_dr{i}',(0.03,y+0.008,hgt-RISE+0.01),(0.455,0.234,RISE-0.045),'white','stairs'); box(f'st_dr{i}_h',(0.485,y+0.08,hgt-RISE*0.5),(0.012,0.09,0.018),'oak',d)
    box(f'st_dr{i}_in',(0.05,y+0.02,hgt-0.075),(0.4,0.21,0.03),'inner',d); box(f'st_dr{i}_s',(0.09,y+0.04,hgt-0.06),(0.3,0.17,0.03),scol[i],d); SD.append(d)
# 4 wardrobe to the ceiling, sliding doors facing west: x 1.75-2.4, y 1.9-3.3
X0,Y0,WY,HH=1.75,1.9,1.4,2.7
group('ward',(X0+0.325,Y0+WY/2,0))
box('wa_back',(X0+0.62,Y0,0),(0.03,WY,HH),'white','ward'); box('wa_s',(X0,Y0,0),(0.65,0.02,HH),'oak','ward'); box('wa_n',(X0,Y0+WY-0.02,0),(0.65,0.02,HH),'white','ward'); box('wa_top',(X0,Y0,HH-0.02),(0.65,WY,0.02),'white','ward'); box('wa_bot',(X0,Y0,0),(0.65,WY,0.08),'white','ward')
box('wa_mid',(X0+0.05,Y0+WY/2-0.01,0.08),(0.57,0.02,HH-0.1),'white','ward'); box('wa_in',(X0+0.61,Y0+0.02,0.08),(0.012,WY-0.04,HH-0.1),'inner','ward')
box('wa_rail1',(X0+0.3,Y0+0.02,2.0),(0.025,WY/2-0.03,0.025),'metal','ward'); box('wa_rail2',(X0+0.3,Y0+0.02,1.0),(0.025,WY/2-0.03,0.025),'metal','ward'); box('wa_rail3',(X0+0.3,Y0+WY/2+0.01,1.75),(0.025,WY/2-0.03,0.025),'metal','ward')
cl=['rust','navy','linen','mustard','accent','pink','dark','white']
for i in range(6): box(f'wa_c1_{i}',(X0+0.1,Y0+0.07+i*0.1,1.25),(0.45,0.05,0.72),cl[(i+2)%8],'ward'); box(f'wa_c2_{i}',(X0+0.1,Y0+0.07+i*0.1,0.3),(0.45,0.05,0.67),cl[(i+5)%8],'ward')
for i in range(5): box(f'wa_c3_{i}',(X0+0.1,Y0+WY/2+0.07+i*0.11,0.55),(0.45,0.05,1.17),cl[(i+1)%8],'ward')
for i,z in enumerate([2.12,2.4]): box(f'wa_sh{i}',(X0+0.05,Y0+0.02,z),(0.57,WY-0.04,0.02),'white','ward')
box('wa_bx1',(X0+0.1,Y0+0.1,2.14),(0.45,0.45,0.2),'linen','ward'); box('wa_bx2',(X0+0.1,Y0+0.8,2.14),(0.45,0.5,0.2),'accent','ward'); box('wa_bx3',(X0+0.1,Y0+0.2,2.42),(0.45,0.8,0.2),'linen','ward'); box('wa_shoes',(X0+0.1,Y0+0.75,0.1),(0.45,0.6,0.14),'dark','ward')
WD1=box('wa_door1',(X0,Y0,0.06),(0.02,WY/2+0.01,HH-0.08),'oak','ward'); box('wa_door1_h',(X0-0.01,Y0+WY/2-0.1,0.9),(0.012,0.03,0.6),'white',WD1)
WD2=box('wa_door2',(X0+0.022,Y0+WY/2-0.01,0.06),(0.02,WY/2+0.01,HH-0.08),'white','ward'); box('wa_door2_h',(X0+0.012,Y0+WY/2+0.07,0.9),(0.012,0.03,0.6),'oak',WD2)
# 5 desk under the loft, along the west wall: x 0-0.55, y 1.7-3.25
group('desk',(0.275,2.475,0.74))
box('desk_top',(0,1.7,0.74),(0.55,1.55,0.03),'oak','desk'); box('desk_leg',(0,1.7,0),(0.55,0.03,0.74),'oak','desk')
group('desk_items',(0.275,2.4,0.77))
box('mon_base',(0.1,2.3,0.77),(0.14,0.22,0.012),'dark','desk_items'); box('mon_neck',(0.12,2.395,0.78),(0.03,0.03,0.12),'dark','desk_items'); box('mon',(0.1,2.12,0.9),(0.025,0.58,0.34),'dark','desk_items'); box('mon_scr',(0.126,2.135,0.915),(0.005,0.55,0.31),'glass','desk_items')
box('kbd',(0.33,2.24,0.77),(0.11,0.34,0.012),'white','desk_items'); cyl('mug',(0.4,1.9,0.815),0.04,0.09,'rust','desk_items')
cyl('lampb',(0.12,2.95,0.785),0.06,0.03,'dark','desk_items'); cyl('lamps',(0.12,2.95,0.89),0.015,0.2,'dark','desk_items'); cyl('lamph',(0.12,2.95,1.02),0.08,0.1,'led','desk_items')
# 6 drawer unit under the desk at the north end (opens east)
group('ddr',(0.26,3.02,0))
box('dd_car',(0,2.8,0),(0.5,0.45,0.74),'white','ddr'); DD=[]
for i in range(3):
    z=0.06+i*0.225
    d=box(f'dd_dr{i}',(0.06,2.82,z),(0.46,0.41,0.205),'white','ddr'); box(f'dd_dr{i}_in',(0.08,2.84,z+0.17),(0.4,0.37,0.03),'inner',d); box(f'dd_dr{i}_h',(0.522,2.95,z+0.1),(0.012,0.15,0.02),'oak',d)
    box(f'dd_dr{i}_s',(0.14,2.88,z+0.19),(0.28,0.28,0.025),['navy','rust','mustard'][i],d); DD.append(d)
# 7 chair (tucked under the loft)
group('chair',(0.78,2.3,0))
cyl('ch_base',(0.78,2.3,0.03),0.22,0.03,'dark','chair'); cyl('ch_post',(0.78,2.3,0.24),0.025,0.42,'metal','chair'); box('ch_seat',(0.56,2.08,0.44),(0.44,0.44,0.07),'accent','chair'); box('ch_back',(0.95,2.1,0.56),(0.05,0.4,0.42),'accent','chair')
# 8 shelves on the west wall above the desk
group('shelf',(0.11,2.45,1.2))
for i,z in enumerate([1.08,1.33]): box(f'sh_b{i}',(0,1.75,z),(0.22,1.45,0.025),'oak','shelf')
group('shelf_items',(0.11,2.45,1.2))
bk=['rust','navy','mustard','accent','pink','linen','dark']
for r,z in enumerate([1.105,1.355]):
    y=1.8+0.5*r
    for i in range(6):
        w=0.035+0.012*((i*7+r*3)%3); h=0.14+0.02*((i+r)%3); box(f'sh_k{r}_{i}',(0.02,y,z),(0.17,w,h),bk[(i+r*2)%7],'shelf_items'); y+=w+0.004
cyl('sh_pot',(0.11,3.0,1.155),0.05,0.1,'white','shelf_items'); ball('sh_pl',(0.11,3.0,1.27),0.09,'plant','shelf_items'); box('sh_bx',(0.02,1.85,1.355),(0.17,0.3,0.13),'linen','shelf_items')
# 9 rug + plant
group('rug',(1.2,1.2,0)); box('rug_o',(0.65,0.55,0.0),(1.0,1.3,0.012),'rug','rug'); box('rug_s1',(0.65,0.72,0.012),(1.0,0.06,0.002),'accent','rug'); box('rug_s2',(0.65,1.62,0.012),(1.0,0.06,0.002),'accent','rug')
group('plant',(2.15,1.5,0)); cyl('pl_pot',(2.15,1.5,0.17),0.14,0.34,'white','plant'); ball('pl_a',(2.15,1.5,0.62),0.26,'plant','plant'); ball('pl_b',(2.08,1.56,0.9),0.18,'plant','plant')
LED=[box('led_deck',(0.06,1.3,1.4),(0.03,1.95,0.025),'led'),box('led_deck2',(0.5,1.31,1.515),(0.4,1.9,0.02),'led'),box('led_sh',(0.02,1.75,1.05),(0.03,1.45,0.02),'led'),box('led_ceil',(1.2,1.0,2.685),(0.6,0.6,0.02),'led')]
for o in LED: o.display.show_shadows=False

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
ST={'loft':(40,61,'drop'),'mat':(37,126,'drop'),'rail':(36,146,'pop'),'stairs':(44,166,'grow'),'ward':(42,256,'drop'),'desk':(39,346,'slideX'),'desk_items':(37,366,'pop'),'ddr':(41,381,'drop'),'chair':(38,446,'slideX'),'shelf':(43,496,'slideX'),'shelf_items':(38,516,'pop'),'rug':(36,566,'pop'),'plant':(39,586,'drop')}
ENT=17
def gstate(name,f):
    """returns (offset vec, scale vec)"""
    ex,en,kind=ST[name]
    if f<ex: return Vector((0,0,0)),Vector((1,1,1))
    if f<en:
        t=u(f,ex,ex+13); e=t*t
        if t>=1: return Vector((0,0,0)),Vector((0,0,0))
        return Vector((0,0,3.2*e)),Vector((1,1,1))*(1-0.85*e)
    t=u(f,en,en+ENT)
    if kind=='drop':
        e=1-back(t,1.4); sq=1+0.10*math.sin(clamp((t-0.72)/0.28)*math.pi) if t>0.72 else 1
        return Vector((0,0,2.8*max(e,0)-0.0)),Vector((sq,sq,(1/sq)**2 if sq!=1 else 1))*min(1,t*6)
    if kind=='grow': return Vector((0,0,0)),Vector((1,1,max(0.001,back(t,1.2))))*min(1,t*8)
    if kind=='pop': 
        s=max(0.001,back(u(f,en,en+12),2.4)); return Vector((0,0,0)),Vector((s,s,s))
    d={'slideN':Vector((0,-3.2,0)),'slideS':Vector((0,-2.6,0)),'slideW':Vector((3.0,0,0)),'slideE':Vector((-2.6,0,0)),'slideX':Vector((2.6,0,0))}[kind]
    return d*(1-back(t,1.3)),Vector((1,1,1))*min(1,t*6)
def pulse(f,a,b,c,d): return sm(u(f,a,b))*(1-sm(u(f,c,d)))
SUB=[]
for i,d in enumerate(SD): SUB.append((d,(lambda f,i=i: Vector((0.36*max(pulse(f,-9+i*4,4+i*4,22+i,31+i), pulse(f,190+i*5,204+i*5,228+i*2,244+i*2), pulse(f,650,668,700,715) if i==2 else 0),0,0)))))
for i,d in enumerate(DD): SUB.append((d,(lambda f,i=i: Vector((0.36*pulse(f,404+i*4,416+i*4,428+i*2,440+i*2),0,0)))))
SUB.append((WD1,lambda f: Vector((0,(WY/2-0.03)*pulse(f,283,303,343,346),0))))
ROT=[]
CH=GR['chair']

def camA(az,el,dist,tgt,lens):
    a,e=math.radians(az),math.radians(el); t=Vector(tgt); return (tuple(t+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*dist),tgt,lens)
P_WIDE=camA(-8,48,6.6,(1.25,1.95,1.95),30)
P_WIDE=camA(-7,48,6.1,(1.2,1.65,2.0),30); P_WIDE2=camA(6,45,5.6,(1.2,1.65,2.0),30)
P_LF=camA(16,30,5.6,(0.7,2.2,1.15),30); P_LF2=camA(22,27,5.0,(0.7,2.2,1.2),30)
P_ST=camA(10,28,4.9,(0.45,0.8,0.85),30); P_ST2=camA(16,25,4.3,(0.45,0.8,0.85),30)
P_WA=((0.2,2.2,1.05),(1.9,2.65,1.2),15); P_WA2=((0.36,2.45,1.1),(1.9,2.62,1.22),15)
P_DK=((1.65,0.8,1.55),(0.35,2.6,0.75),18); P_DK2=((1.5,1.25,1.4),(0.35,2.6,0.75),18)
P_SH=((1.4,1.85,1.5),(0.1,2.5,1.2),18); P_SH2=((1.22,2.05,1.4),(0.1,2.5,1.2),18)
P_RG=camA(-4,56,5.6,(1.2,1.6,0.9),30); P_RG2=camA(5,52,5.2,(1.2,1.6,0.9),30)
W1=((1.9,0.3,1.5),(0.8,3.3,1.2),15); W2=((1.55,1.1,1.5),(0.4,3.0,0.9),15); W3=((1.35,1.7,1.5),(0.5,3.2,1.1),15); W4=((1.8,0.9,1.6),(0.45,2.3,1.75),15)

def mix(p,q,t): return (tuple(Vector(p[0]).lerp(Vector(q[0]),t)),tuple(Vector(p[1]).lerp(Vector(q[1]),t)),p[2]+(q[2]-p[2])*t)
def cam_at(f):
    if os.environ.get('CAMT'): return eval(os.environ['CAMT'])
    if f<=34: return mix(camA(15,22,3.5,(0.42,0.7,0.75),30),camA(9,22,3.1,(0.42,0.7,0.75),30),sm(u(f,1,34)))
    if f<=60: return mix(P_WIDE,P_WIDE2,sm(u(f,35,60))*0.5)
    if f<=165: return mix(P_LF,P_LF2,sm(u(f,61,165)))
    if f<=255: return mix(P_ST,P_ST2,sm(u(f,166,255)))
    if f<=345: return mix(P_WA,P_WA2,sm(u(f,256,345)))
    if f<=495: return mix(P_DK,P_DK2,sm(u(f,346,495)))
    if f<=565: return mix(P_SH,P_SH2,sm(u(f,496,565)))
    if f<=630: return mix(P_RG,P_RG2,sm(u(f,566,630)))
    if f<=780:
        if f<=680: return mix(W1,W2,sm(u(f,631,680)))
        if f<=735: return mix(W2,W3,sm(u(f,680,735)))
        return mix(W3,W4,sm(u(f,735,780)))
    return mix(P_WIDE2,P_WIDE,sm(u(f,781,840)))

def hidden(f):
    h=set(); p=cam_at(f)[0]
    h.add('ceil'); h.add('led_ceil')
    if p[1]<0: h|=set(SOUTH)
    if p[0]>W-0.05: h|=set(EAST)
    if p[0]<0.05: h|=set(WEST)
    if f<631: h|={o.name for o in LED}
    return h
cd=bpy.data.cameras.new('cam'); cam=bpy.data.objects.new('cam',cd); sc.collection.objects.link(cam); sc.camera=cam; cd.sensor_fit='VERTICAL'; cd.sensor_height=36; cd.clip_start=0.05; cd.clip_end=100
HN=set(SOUTH)|set(EAST)|set(WEST)|{'ceil'}|{o.name for o in LED}
BASE={o:o.location.copy() for o,_ in SUB}; GB={n:e.location.copy() for n,e in GR.items()}
def apply(f):
    for n,e in GR.items():
        off,s=gstate(n,f); e.location=GB[n]+off; e.scale=s
        if n=='chair': e.rotation_euler=(0,0,math.radians(200)*(1-sm(u(f,446,466))) if f>=446 else 0)
    for o,fn in SUB: o.location=BASE[o]+fn(f)
    for o,fn in ROT: o.rotation_euler=(0,fn(f),0)
    p,t,l=cam_at(f); cam.location=p; cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cd.lens=l
    h=hidden(f)
    for n in HN: OB[n].hide_render=(n in h)
def bake(a,b):
    for f in range(a,b+1):
        apply(f)
        for e in GR.values(): e.keyframe_insert('location',frame=f); e.keyframe_insert('scale',frame=f); e.keyframe_insert('rotation_euler',frame=f)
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
    L=sysp.solid_lights[i]; L.use=True; L.direction=Vector((d[0],d[2],-d[1])).normalized(); L.diffuse_color=(k,k*0.97,k*0.92); L.specular_color=(0.08,0.08,0.08); L.smooth=0.6
am=float(os.environ.get('AMB','0.30')); sysp.light_ambient=(am,am,am*1.03)
w=bpy.data.worlds.new('w'); w.color=lin('#F7F3EA')[:3] if (args and ((args[0]=='seg' and int(args[1])>=631 and int(args[2])<=780) or os.environ.get('WALK'))) else lin('#17302F')[:3]; sc.world=w
sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'
if args and args[0]=='seg' and int(args[1])>=631 and int(args[2])<=780: sh.show_shadows=False
scale=int(args[-1]) if args and args[-1].isdigit() else 100
sc.render.resolution_x=1080; sc.render.resolution_y=1920; sc.render.resolution_percentage=scale
if args and args[0]=='test':
    sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=90
    for f in [int(x) for x in args[1].split(',')]:
        sh.show_shadows=not (631<=f<=780)
        apply(f); sc.frame_set(f); apply(f); sc.render.filepath=f'/home/claude/interiors/ep02/work/t_{f:04d}.jpg'; bpy.ops.render.render(write_still=True)
elif args and args[0]=='seg':
    a,b=int(args[1]),int(args[2]); bake(a,b); sc.frame_start=a; sc.frame_end=b
    sc.render.image_settings.media_type='VIDEO' if hasattr(sc.render.image_settings,'media_type') else None
    sc.render.image_settings.file_format='FFMPEG'; ff=sc.render.ffmpeg; ff.format='MPEG4'; ff.codec='H264'; ff.constant_rate_factor='PERC_LOSSLESS'; ff.ffmpeg_preset='GOOD'; ff.gopsize=15; ff.audio_codec='NONE'
    sc.render.filepath=args[3]; sc.render.use_file_extension=False
    bpy.ops.render.render(animation=True)
