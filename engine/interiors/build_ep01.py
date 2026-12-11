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

# ---------- shell ----------
W,L,H=2.5,4.0,2.6; T=0.1
box('floor',(-T,-T,-0.12),(W+2*T,L+2*T,0.12),'floor')
for i in range(1,12): box(f'plank{i}',(i*W/12-0.003,0,0.0),(0.006,L,0.002),'plankline')
box('wallW',(-T,-T,0),(T,L+2*T,H),'wall')
# north wall with window x 1.15-2.35, z 0.9-2.3
box('wallN_a',(0,L,0),(1.15,T,H),'wall'); box('wallN_b',(2.35,L,0),(0.15,T,H),'wall'); box('wallN_c',(1.15,L,0),(1.2,T,0.9),'wall'); box('wallN_d',(1.15,L,2.3),(1.2,T,0.3),'wall')
box('win_glass',(1.15,L+0.04,0.9),(1.2,0.02,1.4),'glass'); box('win_mull',(1.73,L+0.02,0.9),(0.04,0.05,1.4),'white'); box('win_sill',(1.1,L-0.06,0.86),(1.3,0.1,0.04),'white')
for n,(p,s) in {'l':((1.15,L+0.02,0.9),(0.04,0.06,1.4)),'r':((2.31,L+0.02,0.9),(0.04,0.06,1.4)),'t':((1.15,L+0.02,2.26),(1.2,0.06,0.04)),'b':((1.15,L+0.02,0.9),(1.2,0.06,0.04))}.items(): box('win_f'+n,p,s,'white')
# south wall with door x 0.1-0.9, z 0-2.05 ; east wall ; ceiling
box('wallS_a',(-0.0,-T,0),(0.1,T,H),'wall'); box('wallS_b',(0.9,-T,0),(1.6,T,H),'wall'); box('wallS_c',(0.1,-T,2.05),(0.8,T,0.55),'wall'); box('door_leaf',(0.1,-0.07,0),(0.8,0.04,2.05),'white'); box('door_knob',(0.78,-0.03,1.0),(0.05,0.05,0.05),'metal')
box('wallE',(W,-T,0),(T,L+2*T,H),'wall')
box('ceil',(-T,-T,H),(W+2*T,L+2*T,0.08),'wall'); OB['ceil'].display.show_shadows=False
SOUTH=['wallS_a','wallS_b','wallS_c','door_leaf','door_knob']; EAST=['wallE']; WEST=['wallW']; NORTH=['wallN_a','wallN_b','wallN_c','wallN_d','win_glass','win_mull','win_sill','win_fl','win_fr','win_ft','win_fb']

# ---------- furniture groups (step order) ----------
# 1 bed base with 3 drawers opening east
group('bed',(0.485,2.615,0))
box('bed_car',(0,1.6,0.06),(0.95,2.03,0.36),'oak','bed'); box('bed_plinth',(0.0,1.6,0),(0.97,2.03,0.06),'dark','bed')
DR=[]
for i in range(3):
    y=1.6+0.02+i*0.67
    d=box(f'bed_dr{i}',(0.36,y,0.08),(0.61,0.65,0.31),'oak','bed'); box(f'bed_dr{i}_in',(0.38,y+0.02,0.36),(0.55,0.61,0.035),'inner',d); box(f'bed_dr{i}_h',(0.972,y+0.2,0.25),(0.012,0.25,0.025),'dark',d)
    box(f'bed_dr{i}_s1',(0.45,y+0.08,0.38),(0.4,0.22,0.03),['rust','navy','mustard'][i],d); box(f'bed_dr{i}_s2',(0.45,y+0.35,0.38),(0.4,0.22,0.03),['linen','pink','accent'][i],d); DR.append(d)
# 2 mattress
group('mat',(0.485,2.615,0.42))
box('mattress',(0.01,1.61,0.42),(0.94,2.01,0.20),'linen','mat'); box('blanket',(0.0,1.6,0.5),(0.975,1.3,0.135),'accent','mat'); box('blanket_fold',(0.0,2.85,0.62),(0.975,0.18,0.03),'linen','mat')
box('pillow',(0.18,3.18,0.62),(0.62,0.38,0.11),'white','mat'); box('pillow2',(0.28,3.05,0.62),(0.42,0.3,0.09),'mustard','mat')
# 3 headboard niche wall (open to the south)
group('niche',(0.485,3.815,0))
box('ni_back',(0,3.97,0),(0.97,0.03,2.6),'oak','niche'); box('ni_l',(0,3.63,0),(0.02,0.34,2.6),'oak','niche'); box('ni_r',(0.95,3.63,0),(0.02,0.34,2.6),'oak','niche'); box('ni_top',(0,3.63,2.58),(0.97,0.34,0.02),'oak','niche')
for i,z in enumerate([0.62,1.05,1.5,1.95]): box(f'ni_sh{i}',(0.02,3.63,z),(0.93,0.34,0.025),'oak','niche')
box('ni_door',(0.02,3.63,1.975),(0.93,0.02,0.605),'white','niche'); box('ni_low',(0.02,3.63,0),(0.93,0.02,0.62),'oak','niche')
group('niche_items',(0.485,3.8,1.0))
for i,(x,w,h,m) in enumerate([(0.08,0.05,0.26,'rust'),(0.14,0.04,0.3,'navy'),(0.19,0.06,0.24,'mustard'),(0.26,0.04,0.28,'accent'),(0.31,0.05,0.25,'pink')]): box(f'ni_bk{i}',(x,3.72,1.075),(w,0.2,h),m,'niche_items')
cyl('ni_pot',(0.72,3.8,1.14),0.07,0.13,'white','niche_items'); ball('ni_plant',(0.72,3.8,1.3),0.13,'plant','niche_items')
cyl('ni_lampb',(0.25,3.8,0.66),0.06,0.03,'dark','niche_items'); cyl('ni_lamps',(0.25,3.8,0.76),0.015,0.2,'dark','niche_items'); cyl('ni_lamph',(0.25,3.8,0.9),0.09,0.12,'led','niche_items')
box('ni_box1',(0.5,3.7,1.525),(0.36,0.24,0.2),'linen','niche_items'); box('ni_box2',(0.1,3.7,1.525),(0.3,0.24,0.16),'accent','niche_items'); box('ni_clock',(0.62,3.75,0.645),(0.16,0.06,0.16),'white','niche_items')
# 4 wardrobe to the ceiling, sliding doors on the west face
group('ward',(2.175,0.8,0))
box('wa_back',(2.47,0,0),(0.03,1.6,2.6),'white','ward'); box('wa_s',(1.85,0,0),(0.65,0.02,2.6),'white','ward'); box('wa_n',(1.85,1.58,0),(0.65,0.02,2.6),'white','ward'); box('wa_top',(1.85,0,2.58),(0.65,1.6,0.02),'white','ward'); box('wa_bot',(1.85,0,0),(0.65,1.6,0.08),'white','ward')
box('wa_mid',(1.9,0.79,0.08),(0.57,0.02,2.5),'white','ward'); box('wa_in',(2.46,0.02,0.08),(0.012,1.56,2.5),'inner','ward')
box('wa_rail1',(2.15,0.02,2.0),(0.025,0.77,0.025),'metal','ward'); box('wa_rail2',(2.15,0.02,1.0),(0.025,0.77,0.025),'metal','ward'); box('wa_rail3',(2.15,0.81,1.75),(0.025,0.77,0.025),'metal','ward')
cl=['rust','navy','linen','mustard','accent','pink','dark','white']
for i in range(7): box(f'wa_c1_{i}',(1.95,0.07+i*0.1,1.25),(0.45,0.05,0.72),cl[i%8],'ward'); box(f'wa_c2_{i}',(1.95,0.07+i*0.1,0.3),(0.45,0.05,0.67),cl[(i+3)%8],'ward')
for i in range(6): box(f'wa_c3_{i}',(1.95,0.87+i*0.11,0.55),(0.45,0.05,1.17),cl[(i+5)%8],'ward')
for i,z in enumerate([2.12,2.35]): box(f'wa_sh{i}',(1.9,0.02,z),(0.57,1.56,0.02),'white','ward')
box('wa_bx1',(1.95,0.1,2.14),(0.45,0.5,0.19),'linen','ward'); box('wa_bx2',(1.95,0.9,2.14),(0.45,0.55,0.19),'accent','ward'); box('wa_bx3',(1.95,0.2,2.37),(0.45,0.9,0.18),'linen','ward'); box('wa_shoes',(1.95,0.85,0.1),(0.45,0.7,0.14),'dark','ward')
WD1=box('wa_door1',(1.85,0.0,0.06),(0.02,0.81,2.52),'white','ward'); box('wa_door1_h',(1.84,0.7,0.9),(0.012,0.03,0.6),'oak',WD1)
WD2=box('wa_door2',(1.872,0.79,0.06),(0.02,0.81,2.52),'oak','ward'); box('wa_door2_h',(1.862,0.87,0.9),(0.012,0.03,0.6),'white',WD2)
# 5 desk top at the window (+ monitor, lamp)
group('desk',(1.735,3.7,0.74))
box('desk_top',(0.97,3.4,0.74),(1.53,0.6,0.03),'oak','desk'); box('desk_leg',(0.97,3.4,0),(0.03,0.6,0.74),'oak','desk')
group('desk_items',(1.6,3.75,0.77))
box('mon_base',(1.42,3.78,0.77),(0.22,0.14,0.012),'dark','desk_items'); box('mon_neck',(1.515,3.84,0.78),(0.03,0.03,0.12),'dark','desk_items'); box('mon',(1.24,3.83,0.9),(0.58,0.025,0.34),'dark','desk_items'); box('mon_scr',(1.255,3.826,0.915),(0.55,0.005,0.31),'glass','desk_items')
box('kbd',(1.36,3.52,0.77),(0.34,0.11,0.012),'white','desk_items'); cyl('mug',(1.95,3.6,0.815),0.04,0.09,'rust','desk_items')
box('dk_b1',(2.2,3.7,0.77),(0.2,0.14,0.03),'navy','desk_items'); box('dk_b2',(2.21,3.71,0.8),(0.18,0.13,0.025),'mustard','desk_items')
# 6 drawer unit under the desk (opens south)
group('ddr',(2.3,3.7,0))
box('dd_car',(2.1,3.42,0),(0.4,0.58,0.74),'white','ddr'); DD=[]
for i in range(3):
    z=0.06+i*0.225
    d=box(f'dd_dr{i}',(2.12,3.4,z),(0.36,0.5,0.205),'white','ddr'); box(f'dd_dr{i}_in',(2.14,3.42,z+0.17),(0.32,0.46,0.03),'inner',d); box(f'dd_dr{i}_h',(2.22,3.388,z+0.1),(0.16,0.012,0.02),'oak',d)
    box(f'dd_dr{i}_s',(2.17,3.5,z+0.19),(0.26,0.3,0.025),['navy','rust','mustard'][i],d); DD.append(d)
# 7 chair
group('chair',(1.6,2.95,0))
cyl('ch_base',(1.6,2.95,0.03),0.24,0.03,'dark','chair'); cyl('ch_post',(1.6,2.95,0.24),0.025,0.42,'metal','chair'); box('ch_seat',(1.37,2.72,0.44),(0.46,0.46,0.07),'accent','chair'); box('ch_back',(1.39,2.72,0.56),(0.42,0.05,0.42),'accent','chair')
# 8 bridge cabinets over the bed (lift-up doors facing east)
group('bridge',(0.15,2.615,1.62))
box('br_back',(0,1.6,1.62),(0.02,2.03,0.98),'white','bridge'); box('br_top',(0,1.6,2.58),(0.3,2.03,0.02),'white','bridge'); box('br_bot',(0,1.6,1.62),(0.3,2.03,0.02),'white','bridge'); box('br_mid',(0.02,1.6,2.1),(0.27,2.03,0.02),'white','bridge')
for i,y in enumerate([1.6,2.265,2.94,3.61]): box(f'br_div{i}',(0,y,1.62),(0.3,0.02,0.98),'white','bridge')
bc=['linen','accent','rust','navy','mustard','pink']
for i in range(3):
    y=1.62+i*0.675
    box(f'br_i{i}a',(0.04,y+0.05,1.64),(0.22,0.25,0.3),bc[i],'bridge'); box(f'br_i{i}b',(0.04,y+0.34,1.64),(0.22,0.24,0.22),bc[i+3],'bridge'); box(f'br_i{i}c',(0.04,y+0.08,2.12),(0.22,0.5,0.25),bc[(i+1)%6],'bridge')
BD=[]
for i in range(3):
    y=1.6+i*0.6767
    d=box(f'br_door{i}',(0.3,y+0.004,1.62),(0.02,0.669,0.98),'white','bridge',origin=(0.3,y+0.338,2.6)); box(f'br_door{i}_h',(0.32,y+0.2,1.66),(0.012,0.27,0.02),'oak',d,origin=(0.3,y+0.338,2.6)); BD.append(d)
# 9 wall shelves on the east wall
group('shelf',(2.375,2.5,1.75))
for i,z in enumerate([1.3,1.74,2.18]): box(f'sh_b{i}',(2.25,1.75,z),(0.25,1.5,0.025),'oak','shelf')
box('sh_s1',(2.47,1.75,1.3),(0.03,0.03,0.9),'dark','shelf'); box('sh_s2',(2.47,3.22,1.3),(0.03,0.03,0.9),'dark','shelf')
group('shelf_items',(2.375,2.5,1.75))
bk=['rust','navy','mustard','accent','pink','linen','dark']
for r,z in enumerate([1.325,1.765,2.205]):
    y=1.8+0.25*(r%2)
    for i in range(7): 
        w=0.035+0.012*((i*7+r*3)%3); h=0.2+0.03*((i+r)%4); box(f'sh_k{r}_{i}',(2.28,y,z),(0.19,w,h),bk[(i+r*2)%7],'shelf_items'); y+=w+0.004
cyl('sh_pot',(2.37,3.0,1.39),0.06,0.12,'white','shelf_items'); ball('sh_pl',(2.37,3.0,1.54),0.11,'plant','shelf_items'); box('sh_bx',(2.28,2.75,1.765),(0.19,0.35,0.16),'linen','shelf_items')
# styling + LEDs (lights-on)
group('rug',(1.65,2.0,0)); box('rug_o',(1.1,1.75,0.0),(1.05,1.5,0.012),'rug','rug'); box('rug_s1',(1.1,1.95,0.012),(1.05,0.06,0.002),'accent','rug'); box('rug_s2',(1.1,2.98,0.012),(1.05,0.06,0.002),'accent','rug')
LED=[box('led_br',(0.06,1.62,1.6),(0.2,1.99,0.02),'led'),box('led_ni',(0.04,3.66,1.47),(0.89,0.03,0.025),'led'),box('led_ni2',(0.04,3.66,1.92),(0.89,0.03,0.025),'led'),box('led_bed',(0.975,1.62,0.02),(0.02,1.99,0.03),'led'),box('led_desk',(1.0,3.95,0.7),(1.1,0.03,0.03),'led'),box('led_ceil',(0.95,1.7,2.585),(0.6,0.6,0.02),'led')]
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
ST={'bed':(10,61,'drop'),'mat':(8,126,'drop'),'niche':(13,166,'grow'),'niche_items':(7,186,'pop'),'ward':(17,256,'drop'),'desk':(15,346,'slideN'),'desk_items':(9,366,'pop'),'ddr':(19,381,'drop'),'chair':(11,446,'slideS'),'bridge':(21,496,'slideW'),'shelf':(23,566,'slideE'),'shelf_items':(12,586,'pop'),'rug':(6,470,'pop')}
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
    d={'slideN':Vector((0,-3.2,0)),'slideS':Vector((0,-2.6,0)),'slideW':Vector((3.0,0,0)),'slideE':Vector((-2.6,0,0))}[kind]
    return d*(1-back(t,1.3)),Vector((1,1,1))*min(1,t*6)
def pulse(f,a,b,c,d): return sm(u(f,a,b))*(1-sm(u(f,c,d)))
SUB=[]  # (obj, fn(f)->offset Vector)
for i,d in enumerate(DR): SUB.append((d,(lambda f,i=i: Vector((0.5*max(pulse(f,84+i*4,98+i*4,108+i*2,120+i*2), pulse(f,690+i*3,710+i*3,745,760) if i==1 else 0),0,0)))))
for i,d in enumerate(DD): SUB.append((d,(lambda f,i=i: Vector((0,-0.42*pulse(f,404+i*4,416+i*4,428+i*2,440+i*2),0)))))
SUB.append((WD1,lambda f: Vector((0,0.77*pulse(f,283,303,343,346),0))))
ROT=[(d,(lambda f,i=i: -math.radians(78)*pulse(f,520+i*4,536+i*4,553+i*2,565+i*2))) for i,d in enumerate(BD)]
CH=GR['chair']
# camera: key poses (pos,target,lens)
A0=((5.7,-4.3,6.2),(1.15,2.0,0.85),30)
def camA(az,el,dist,tgt,lens):
    a,e=math.radians(az),math.radians(el); t=Vector(tgt); return (tuple(t+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*dist),tgt,lens)
P_WIDE=camA(-8,48,6.6,(1.25,1.95,1.95),30)
P_WIDE2=camA(7,45,6.0,(1.25,1.95,1.95),30)
P_BED=camA(20,33,5.9,(0.8,2.45,0.45),30); P_BED2=camA(28,30,5.1,(0.8,2.45,0.45),30)
P_NI=camA(10,25,5.9,(0.65,3.2,1.15),30); P_NI2=camA(17,23,5.2,(0.62,3.3,1.2),30)
P_WA=((-1.5,-1.9,2.0),(1.95,0.8,1.3),28); P_WA2=((-0.9,-1.35,1.75),(2.0,0.8,1.3),28)
P_DK=camA(-24,31,5.6,(1.7,3.35,0.7),30); P_DK2=camA(-14,28,4.8,(1.75,3.35,0.65),30)
P_BR=((2.42,1.95,1.7),(0.2,2.7,1.8),17); P_BR2=((2.3,2.25,1.65),(0.2,2.62,1.85),17)
P_SH=((0.42,1.45,1.75),(2.45,2.6,1.72),18); P_SH2=((0.7,1.7,1.68),(2.45,2.55,1.72),18)
W1=((0.5,0.3,1.5),(1.2,4.0,1.2),15); W2=((0.95,1.3,1.5),(1.7,4.0,1.0),15); W3=((1.5,1.6,1.5),(0.3,3.6,1.15),15); W4=((1.6,1.9,1.5),(0.2,3.0,1.2),16)
def mix(p,q,t): return (tuple(Vector(p[0]).lerp(Vector(q[0]),t)),tuple(Vector(p[1]).lerp(Vector(q[1]),t)),p[2]+(q[2]-p[2])*t)
def cam_at(f):
    if os.environ.get('CAMT'): return eval(os.environ['CAMT'])
    if f<=60: return mix(P_WIDE,P_WIDE2,sm(u(f,1,60))**0.8)
    if f<=165: return mix(P_BED,P_BED2,sm(u(f,61,165)))
    if f<=255: return mix(P_NI,P_NI2,sm(u(f,166,255)))
    if f<=345: return mix(P_WA,P_WA2,sm(u(f,256,345)))
    if f<=495: return mix(P_DK,P_DK2,sm(u(f,346,495)))
    if f<=565: return mix(P_BR,P_BR2,sm(u(f,496,565)))
    if f<=630: return mix(P_SH,P_SH2,sm(u(f,566,630)))
    if f<=780:
        if f<=680: return mix(W1,W2,sm(u(f,631,680)))
        if f<=735: return mix(W2,W3,sm(u(f,680,735)))
        return mix(W3,W4,sm(u(f,735,780)))
    return mix(P_WIDE2,P_WIDE,sm(u(f,781,840)))
def hidden(f):
    h=set(); p=cam_at(f)[0]
    h.add('ceil'); h.add('led_ceil')
    if p[1]<0: h|=set(SOUTH)
    if p[0]>2.45: h|=set(EAST)
    if p[0]<0.05: h|=set(WEST)
    if f<631: h|={o.name for o in LED}
    return h
cd=bpy.data.cameras.new('cam'); cam=bpy.data.objects.new('cam',cd); sc.collection.objects.link(cam); sc.camera=cam; cd.sensor_fit='VERTICAL'; cd.sensor_height=36; cd.clip_start=0.05; cd.clip_end=100
HN=set(SOUTH)|set(EAST)|set(WEST)|{'ceil'}|{o.name for o in LED}
BASE={o:o.location.copy() for o,_ in SUB}; GB={n:e.location.copy() for n,e in GR.items()}
def apply(f):
    for n,e in GR.items():
        off,s=gstate(n,f); e.location=GB[n]+off; e.scale=s
        if n=='chair': e.rotation_euler=(0,0,math.radians(-200)*(1-sm(u(f,446,466))) if f>=446 else 0)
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
        apply(f); sc.frame_set(f); apply(f); sc.render.filepath=f'/home/claude/interiors/ep01/work/t_{f:04d}.jpg'; bpy.ops.render.render(write_still=True)
elif args and args[0]=='seg':
    a,b=int(args[1]),int(args[2]); bake(a,b); sc.frame_start=a; sc.frame_end=b
    sc.render.image_settings.media_type='VIDEO' if hasattr(sc.render.image_settings,'media_type') else None
    sc.render.image_settings.file_format='FFMPEG'; ff=sc.render.ffmpeg; ff.format='MPEG4'; ff.codec='H264'; ff.constant_rate_factor='PERC_LOSSLESS'; ff.ffmpeg_preset='GOOD'; ff.gopsize=15; ff.audio_codec='NONE'
    sc.render.filepath=args[3]; sc.render.use_file_extension=False
    bpy.ops.render.render(animation=True)
