# Interiors EP-04 (home office + guest room in 89 sq ft: wall bed, bridge cabinets, desk under the window, sliding closet, nightstand tray, pocket door) scene build + bake (Blender 5.3, Workbench). Usage: python build_ep04.py [test f1,f2,.. | still F out.jpg | seg A B out.mp4] [scale%]
import bpy, bmesh, sys, math, os
from mathutils import Vector, Matrix
FPS=30; NF=1470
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


# ---------- shell (EP-04: 3.0 x 2.75 x 2.6 m = 88.8 sq ft) ----------
W,L,H=3.0,2.75,2.6; T=0.1
box('floor',(-T,-T,-0.12),(W+2*T,L+2*T,0.12),'floor')
for i in range(1,12): box(f'plank{i}',(i*W/12-0.003,0,0.0),(0.006,L,0.002),'plankline')
box('wallW',(-T,-T,0),(T,L+2*T,H),'wall'); box('wallS',(-T,-T,0),(W+2*T,T,H),'wall')
# north wall, window x 1.1-1.9, z 0.95-2.15
box('wallN_a',(-T,L,0),(1.1+T,T,H),'wall'); box('wallN_b',(1.9,L,0),(W-1.9+T,T,H),'wall'); box('wallN_c',(1.1,L,0),(0.8,T,0.95),'wall'); box('wallN_d',(1.1,L,2.15),(0.8,T,0.45),'wall')
box('win_glass',(1.1,L+0.04,0.95),(0.8,0.02,1.2),'glass')
for n,(p,s) in {'l':((1.1,L+0.02,0.95),(0.04,0.06,1.2)),'r':((1.86,L+0.02,0.95),(0.04,0.06,1.2)),'t':((1.1,L+0.02,2.11),(0.8,0.06,0.04)),'m':((1.48,L+0.02,0.95),(0.04,0.06,1.2))}.items(): box('win_f'+n,p,s,'white')
# east wall, pocket door y 1.65-2.45 (slides south into the wall)
box('wallE_a',(W,-T,0),(T,1.65+T,H),'wall'); box('wallE_b',(W,2.45,0),(T,L-2.45+T,H),'wall'); box('wallE_c',(W,1.65,2.05),(T,0.8,0.55),'wall')
DOOR=box('door_leaf',(W+0.035,1.65,0),(0.03,0.8,2.04),'oak'); box('door_pull',(W+0.025,2.35,0.95),(0.012,0.04,0.2),'metal',DOOR)
box('ceil',(-T,-T,H),(W+2*T,L+2*T,0.08),'wall'); OB['ceil'].display.show_shadows=False
SOUTH=['wallS']; EAST=['wallE_a','wallE_b','wallE_c','door_leaf','door_pull']; WEST=['wallW']; NORTH=['wallN_a','wallN_b','wallN_c','wallN_d','win_glass','win_fl','win_fr','win_ft','win_fm']

# ---------- AFTER furniture ----------
# 1 wall bed (full 1370x1905) in a cabinet on the west wall: cabinet x 0-0.6, y 0-1.6, h 2.38; bed opens east to x 2.62
group('murphy',(0.3,0.8,0))
box('mu_back',(0,0,0),(0.02,1.6,2.38),'white','murphy'); box('mu_s',(0,0,0),(0.6,0.02,2.38),'white','murphy'); box('mu_n',(0,1.58,0),(0.6,0.02,2.38),'white','murphy'); box('mu_top',(0,0,2.36),(0.6,1.6,0.02),'white','murphy')
box('mu_in',(0.02,0.02,0.02),(0.01,1.56,2.34),'inner','murphy')
PIV=(0.53,0.8,0.25)
MB=group('mbed',PIV); par(MB,'murphy')
box('mb_face',(0.6,0.06,0.18),(2.02,1.48,0.025),'mint','mbed'); box('mb_frS',(0.6,0.06,0.2),(2.02,0.04,0.14),'birch','mbed'); box('mb_frN',(0.6,1.5,0.2),(2.02,0.04,0.14),'birch','mbed')
box('mb_frE',(2.58,0.06,0.2),(0.04,1.48,0.14),'birch','mbed'); box('mb_frW',(0.6,0.06,0.2),(0.04,1.48,0.14),'birch','mbed')
box('mb_mat',(0.66,0.115,0.2),(1.905,1.37,0.2),'linen','mbed'); box('mb_bl',(1.2,0.1,0.33),(1.4,1.4,0.1),'coral','mbed'); box('mb_pil',(0.72,0.25,0.4),(0.32,0.5,0.1),'white','mbed'); box('mb_pil2',(0.72,0.87,0.4),(0.32,0.5,0.1),'white','mbed')
box('mb_strap',(1.5,0.1,0.43),(0.05,1.4,0.012),'dark','mbed')
LEG=box('mb_leg',(2.5,0.12,0.0),(0.06,1.36,0.2),'birch','mbed',origin=(2.53,0.8,0.2))
# 2 bridge cabinets over the bed cabinet (long-term storage)
group('bridge',(0.3,0.8,2.49))
box('br_c',(0,0,2.38),(0.6,1.6,0.22),'white','bridge'); box('br_d1',(0.6,0.02,2.4),(0.02,0.77,0.18),'birch','bridge'); box('br_d2',(0.6,0.81,2.4),(0.02,0.77,0.18),'birch','bridge')
# 3 desk under the window: x 0.8-2.4, y 2.2-2.75, top 0.75; drawer pedestal x 2.0-2.4
group('desk',(1.6,2.47,0.75))
box('dk_top',(0.8,2.2,0.72),(1.6,0.55,0.03),'birch','desk'); box('dk_l1',(0.8,2.2,0),(0.03,0.55,0.72),'white','desk'); box('dk_ped',(2.0,2.22,0),(0.4,0.53,0.72),'white','desk')
PED=box('dk_dr',(2.02,2.2,0.42),(0.36,0.5,0.25),'white','desk'); box('dk_drf',(2.02,2.18,0.42),(0.36,0.02,0.25),'oak',PED); box('dk_drp',(2.02,2.27,0.58),(0.36,0.25,0.06),'card',PED)
box('dk_drf2',(2.02,2.2,0.08),(0.36,0.02,0.3),'oak','desk')
group('desk_items',(1.5,2.5,0.76))
box('lap_b',(1.25,2.32,0.75),(0.34,0.24,0.02),'dark','desk_items'); box('lap_s',(1.25,2.54,0.77),(0.34,0.02,0.22),'dark','desk_items'); box('lap_g',(1.27,2.535,0.79),(0.3,0.01,0.18),'glass','desk_items')
cyl('lamp_b',(2.22,2.6,0.765),0.06,0.03,'dark','desk_items'); cyl('lamp_p',(2.22,2.6,0.95),0.012,0.36,'dark','desk_items'); cyl('lamp_h',(2.22,2.53,1.12),0.06,0.08,'yellow','desk_items')
box('mug',(0.95,2.4,0.75),(0.07,0.07,0.09),'coral','desk_items'); box('note',(1.75,2.35,0.75),(0.18,0.13,0.01),'yellow','desk_items')
group('chair',(1.42,1.88,0))
cyl('ch_leg',(1.42,1.88,0.22),0.03,0.42,'metal','chair'); cyl('ch_base',(1.42,1.88,0.03),0.24,0.04,'dark','chair'); cyl('ch_seat',(1.42,1.88,0.46),0.22,0.06,'blue','chair'); box('ch_back',(1.24,1.64,0.5),(0.36,0.05,0.22),'blue','chair')
# 4 closet with sliding doors in the NW corner: x 0-0.75, y 2.1-2.75, to the ceiling
group('ward',(0.375,2.42,0))
box('wa_e',(0.73,2.1,0),(0.02,0.65,H),'white','ward'); box('wa_top',(0,2.1,H-0.02),(0.75,0.65,0.02),'white','ward'); box('wa_bot',(0,2.1,0),(0.75,0.65,0.08),'white','ward'); box('wa_bk',(0,2.73,0),(0.75,0.02,H),'inner','ward')
box('wa_rail',(0.02,2.43,1.75),(0.71,0.025,0.025),'metal','ward')
cl=['blue','linen','coral','mint','dark','yellow','blue']
for i in range(7): box(f'wa_c{i}',(0.06+i*0.095,2.2,0.95),(0.05,0.48,0.78),cl[i],'ward')
for i,z in enumerate([0.45,2.05]): box(f'wa_sh{i}',(0.02,2.12,z),(0.71,0.6,0.02),'white','ward')
for i,c in enumerate(['card','mint']): box(f'wa_bx{i}',(0.06+i*0.34,2.2,2.07),(0.3,0.45,0.3),c,'ward')
box('wa_sh0b',(0.08,2.22,0.1),(0.6,0.4,0.3),'card','ward')
WS1=box('wa_d1',(0.0,2.08,0.08),(0.385,0.02,H-0.1),'linen','ward'); WS2=box('wa_d2',(0.365,2.06,0.08),(0.385,0.02,H-0.1),'linen','ward')
box('wa_d1h',(0.33,2.065,1.0),(0.03,0.015,0.4),'metal',WS1); box('wa_d2h',(0.4,2.045,1.0),(0.03,0.015,0.4),'metal',WS2)
# 5 shelf unit by the bed head with a pull-out nightstand tray: x 0-0.45, y 1.62-2.08, h 0.95
group('nstand',(0.22,1.85,0))
box('ns_body',(0,1.62,0),(0.45,0.46,0.95),'white','nstand'); box('ns_top',(0,1.61,0.95),(0.47,0.48,0.03),'birch','nstand')
box('ns_gap',(0.445,1.65,0.53),(0.006,0.4,0.1),'dark','nstand')
TRAY=box('ns_tray',(0.03,1.66,0.55),(0.41,0.38,0.025),'birch','nstand'); box('ns_tl',(0.42,1.66,0.55),(0.03,0.38,0.06),'oak',TRAY)
box('ns_glass',(0.3,1.75,0.575),(0.06,0.06,0.1),'glass',TRAY); box('ns_book',(0.12,1.8,0.575),(0.16,0.12,0.03),'coral',TRAY)
group('ns_lamp',(0.22,1.73,0.98)); cyl('nl_b',(0.22,1.73,1.0),0.05,0.04,'white','ns_lamp'); cyl('nl_p',(0.22,1.73,1.13),0.01,0.22,'white','ns_lamp'); cyl('nl_h',(0.22,1.73,1.27),0.09,0.12,'linen','ns_lamp')
# 7 rug, plant, teddy
group('rug',(1.6,0.85,0)); box('rug_o',(0.9,0.3,0.0),(1.5,1.1,0.012),'mint','rug'); box('rug_d',(1.05,0.45,0.012),(1.2,0.8,0.002),'linen','rug')
group('plant',(2.75,0.25,0)); cyl('pl_pot',(2.75,0.25,0.17),0.13,0.34,'white','plant'); ball('pl_a',(2.75,0.25,0.6),0.25,'plant','plant')
group('teddy',(1.15,0.81,0.4)); ball('td_b',(1.15,0.81,0.5),0.1,'card','teddy'); ball('td_h',(1.15,0.81,0.66),0.075,'card','teddy'); ball('td_e1',(1.1,0.77,0.72),0.03,'card','teddy'); ball('td_e2',(1.1,0.85,0.72),0.03,'card','teddy'); ball('td_n',(1.215,0.81,0.65),0.022,'dark','teddy')
# people (same builders as EP-03, adult scale)
def kid(g,base,h,shirt,parent,hair='dark'):
    x,y,z=base; s=h/1.2
    cyl(g+'_l1',(x-0.05*s,y,z+0.26*s),0.045*s,0.52*s,'pants',parent); cyl(g+'_l2',(x+0.05*s,y,z+0.26*s),0.045*s,0.52*s,'pants',parent)
    cyl(g+'_t',(x,y,z+0.73*s),0.12*s,0.42*s,shirt,parent); ball(g+'_h',(x,y,z+1.07*s),0.1*s,'skin',parent); ball(g+'_hr',(x,y+0.01,z+1.105*s),0.093*s,hair,parent)
    cyl(g+'_a1',(x-0.16*s,y,z+0.72*s),0.035*s,0.4*s,shirt,parent); cyl(g+'_a2',(x+0.16*s,y,z+0.72*s),0.035*s,0.4*s,shirt,parent)
def skid(g,base,shirt,face,h=1.0):
    x,y,z=base; s=h
    group(g,base)
    d={'E':(1,0),'N':(0,1),'W':(-1,0)}[face]
    cyl(g+'_t',(x,y,z+0.22*s),0.11*s,0.42*s,shirt,g); ball(g+'_h',(x,y,z+0.55*s),0.095*s,'skin',g); ball(g+'_hr',(x-0.012*d[0],y-0.012*d[1],z+0.585*s),0.088*s,'dark',g)
    th=(0.3*s if d[0] else 0.2*s, 0.3*s if d[1] else 0.2*s, 0.1*s)
    box(g+'_th',(x+(0 if d[0]>=0 else -0.3*s) if d[0] else x-0.1*s, y+(0 if d[1]>=0 else -0.3*s) if d[1] else y-0.1*s, z),th,'pants',g)
    return GR[g]
group('man',(2.55,1.2,0)); kid('pm',(2.55,1.2,0),1.75,'blue','man')
skid('work',(1.42,1.84,0.49),'blue','N',1.45)
group('mom',(2.05,1.85,0)); kid('pw',(2.05,1.85,0),1.62,'coral','mom','white')
LED=[box('led_br',(0.62,0.05,2.36),(0.025,1.5,0.02),'led'),box('led_dk',(0.85,2.68,1.02),(1.0,0.03,0.025),'led'),box('led_wa',(0.05,2.15,2.03),(0.65,0.03,0.02),'led')]
# ---------- BEFORE: a fixed full bed, desk wedged in, dresser and boxes (leave at the clear) ----------
group('m_bed',(0.72,1.6,0)); box('mB_fr',(0,0.6,0),(1.45,2.05,0.3),'oak','m_bed'); box('mB_mat',(0.04,0.64,0.3),(1.37,1.95,0.18),'linen','m_bed'); box('mB_bl',(0.03,0.6,0.42),(1.39,1.2,0.1),'coral','m_bed'); box('mB_hb',(0,2.6,0.3),(1.45,0.08,0.6),'oak','m_bed')
group('m_desk',(2.2,2.42,0)); box('mD_t',(1.6,2.15,0.72),(1.2,0.6,0.04),'oak','m_desk'); box('mD_l1',(1.6,2.15,0),(0.04,0.6,0.72),'oak','m_desk'); box('mD_l2',(2.76,2.15,0),(0.04,0.6,0.72),'oak','m_desk'); box('mD_mon',(2.0,2.55,0.76),(0.5,0.05,0.32),'dark','m_desk')
group('m_chair',(1.95,1.75,0)); cyl('mC_s',(1.95,1.75,0.46),0.22,0.06,'blue','m_chair'); cyl('mC_l',(1.95,1.75,0.22),0.03,0.44,'metal','m_chair')
group('m_dress',(2.65,0.35,0)); box('mDr_b',(2.35,0.1,0),(0.6,0.5,0.85),'oak','m_dress'); box('mDr_t1',(2.4,0.15,0.85),(0.3,0.25,0.18),'card','m_dress')
group('m_boxes',(1.85,0.45,0)); box('mb1',(1.55,0.1,0),(0.55,0.5,0.45),'card','m_boxes'); box('mb2',(1.6,0.15,0.45),(0.45,0.4,0.35),'card','m_boxes'); box('mb3',(1.6,0.65,0),(0.4,0.35,0.3),'card','m_boxes')
group('m_rack',(1.75,1.35,0)); box('mr_p1',(1.6,1.0,0),(0.03,0.03,1.6),'metal','m_rack'); box('mr_p2',(1.6,1.7,0),(0.03,0.03,1.6),'metal','m_rack'); box('mr_t',(1.6,1.0,1.58),(0.03,0.73,0.03),'metal','m_rack')
for i,c in enumerate(['blue','linen','coral','dark','mint']): box(f'mr_c{i}',(1.45,1.06+i*0.13,0.75),(0.3,0.06,0.8),c,'m_rack')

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
ST={'m_boxes':(100,None,'x'),'m_rack':(103,None,'x'),'m_dress':(106,None,'x'),'m_chair':(109,None,'x'),'m_desk':(112,None,'x'),'m_bed':(115,None,'x'),
 'man':(118,1,'stay'),
 'murphy':(None,128,'drop'),'mbed':(None,None,'fixed'),'bridge':(None,272,'drop'),
 'desk':(None,382,'slideE'),'chair':(None,412,'pop'),'desk_items':(None,426,'pop'),
 'ward':(None,572,'drop'),'nstand':(None,732,'drop'),'ns_lamp':(None,790,'pop'),
 'rug':(None,1000,'pop'),'plant':(None,1015,'drop'),
 'work':(None,1046,'popout'),'mom':(None,1236,'popout2'),'teddy':(None,1256,'popout2')}
LEDON=1030
ENT=17
def gstate(name,f):
    ex,en,kind=ST[name]; Z=Vector((0,0,0)); O=Vector((1,1,1))
    if kind=='fixed': return Z,O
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
    if kind in ('popout','popout2'):
        end={'popout':1138,'popout2':1308}[kind]
        s=max(0.001,back(u(f,en,en+12),2.4))*(1-sm(u(f,end,end+8))); return Z,Vector((s,s,s))*1.0 if s>0.002 else Vector((0,0,0))
    if name=='chair':
        s=max(0.001,back(u(f,en,en+12),2.4)); return Vector((0,0.45*pulse(f,1150,1170,1352,1372),0)),Vector((s,s,s))
    if kind=='drop':
        e=1-back(t,1.4); sq=1+0.10*math.sin(clamp((t-0.72)/0.28)*math.pi) if t>0.72 else 1
        return Vector((0,0,2.8*max(e,0))),Vector((sq,sq,(1/sq)**2 if sq!=1 else 1))*min(1,t*6)
    if kind=='grow': return Z,Vector((1,1,max(0.001,back(t,1.2))))*min(1,t*8)
    if kind=='pop':
        s=max(0.001,back(u(f,en,en+12),2.4)); return Z,Vector((s,s,s))
    d={'slideE':Vector((2.6,0,0)),'slideS':Vector((0,-2.6,0))}[kind]
    return d*(1-back(t,1.3)),Vector((1,1,1))*min(1,t*6)
def pulse(f,a,b,c,d): return sm(u(f,a,b))*(1-sm(u(f,c,d)))
def bedopen(f):  # 0 = folded up in the wall, 1 = down
    return 0.28*pulse(f,205,222,236,252)+pulse(f,1176,1226,1316,1356)
SUB=[(PED,lambda f: Vector((0,-0.36*pulse(f,470,486,528,544),0))),
     (WS2,lambda f: Vector((-0.34*pulse(f,620,640,682,702),0,0))),
     (TRAY,lambda f: Vector((0.3*pulse(f,768,784,832,848),0,0))),
     (DOOR,lambda f: Vector((0,-0.78*pulse(f,880,906,948,974),0)))]
ROT=[]
def camA(az,el,dist,tgt,lens):
    a,e=math.radians(az),math.radians(el); t=Vector(tgt); return (tuple(t+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*dist),tgt,lens)
def mix(p,q,t): return (tuple(Vector(p[0]).lerp(Vector(q[0]),t)),tuple(Vector(p[1]).lerp(Vector(q[1]),t)),p[2]+(q[2]-p[2])*t)
C=(1.5,1.37)
HKa=camA(30,58,6.6,(1.5,1.37,0.45),30); HKb=camA(38,54,6.0,(1.5,1.37,0.5),30)
S1a=camA(72,22,5.0,(0.4,0.8,1.15),28); S1b=camA(60,28,4.6,(0.4,0.8,1.15),28)
S2a=camA(82,12,4.8,(0.35,0.8,1.9),26); S2b=camA(72,18,4.4,(0.35,0.8,1.95),26)
S3a=camA(-12,24,4.8,(1.6,2.45,0.9),28); S3b=camA(4,30,4.4,(1.6,2.45,0.9),28)
S4a=((2.75,0.3,2.05),(0.35,2.35,1.05),20); S4b=((2.5,0.55,1.9),(0.35,2.35,1.05),20)
S5a=((2.15,2.0,1.9),(0.2,1.82,0.75),20); S5b=((1.85,1.95,1.75),(0.2,1.82,0.75),20)
S6a=((0.75,0.7,1.6),(3.0,2.05,1.0),20); S6b=((1.0,0.95,1.5),(3.0,2.05,1.0),20)
S7a=camA(-35,56,6.2,(1.5,1.37,0.6),30); S7b=camA(-20,62,5.8,(1.5,1.37,0.6),30)
K1=((2.75,0.25,1.6),(1.35,2.35,0.85),16); K2=((2.45,0.6,1.5),(1.35,2.35,0.85),16)
G1=camA(42,40,5.0,(1.45,0.95,0.45),28); G2=camA(52,36,4.6,(1.4,0.95,0.5),28)
TOP=camA(8,80,7.0,(1.5,1.37,0.3),30); TOPb=camA(2,84,7.3,(1.5,1.37,0.3),30)
def cam_at(f):
    if os.environ.get('CAMT'): return eval(os.environ['CAMT'])
    if f<=124: return mix(HKa,HKb,sm(u(f,1,124)))
    if f<=265: return mix(S1a,S1b,sm(u(f,125,265)))
    if f<=375: return mix(S2a,S2b,sm(u(f,266,375)))
    if f<=565: return mix(S3a,S3b,sm(u(f,376,565)))
    if f<=725: return mix(S4a,S4b,sm(u(f,566,725)))
    if f<=865: return mix(S5a,S5b,sm(u(f,726,865)))
    if f<=990: return mix(S6a,S6b,sm(u(f,866,990)))
    if f<=1040: return mix(S7a,S7b,sm(u(f,991,1040)))
    if f<=1145: return mix(K1,K2,sm(u(f,1041,1145)))
    if f<=1370: return mix(G1,G2,sm(u(f,1146,1370)))
    return mix(TOP,TOPb,sm(u(f,1371,NF)))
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
    b=bedopen(f); MB.rotation_euler=(0,-math.radians(90)*(1-b),0); LEG.scale=(1,1,max(0.001,sm((b-0.85)/0.15)))
    p,t,l=cam_at(f); cam.location=p; cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cd.lens=l
    h=hidden(f)
    for n in HN: OB[n].hide_render=(n in h)
def bake(a,b):
    for f in range(a,b+1):
        apply(f)
        for e in GR.values(): e.keyframe_insert('location',frame=f); e.keyframe_insert('scale',frame=f)
        MB.keyframe_insert('rotation_euler',frame=f); LEG.keyframe_insert('scale',frame=f)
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
        apply(f); sc.frame_set(f); apply(f); sc.render.filepath=f'/home/claude/interiors/ep04/work/t_{f:04d}.jpg'; bpy.ops.render.render(write_still=True)
elif args and args[0]=='still':
    sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=95; f=int(args[1])
    apply(f); sc.frame_set(f); apply(f); sc.render.filepath=args[2]; bpy.ops.render.render(write_still=True)
elif args and args[0]=='seg':
    a,b=int(args[1]),int(args[2]); bake(a,b); sc.frame_start=a; sc.frame_end=b
    sc.render.image_settings.media_type='VIDEO' if hasattr(sc.render.image_settings,'media_type') else None
    sc.render.image_settings.file_format='FFMPEG'; ff=sc.render.ffmpeg; ff.format='MPEG4'; ff.codec='H264'; ff.constant_rate_factor='PERC_LOSSLESS'; ff.ffmpeg_preset='GOOD'; ff.gopsize=15; ff.audio_codec='NONE'
    sc.render.filepath=args[3]; sc.render.use_file_extension=False
    bpy.ops.render.render(animation=True)
