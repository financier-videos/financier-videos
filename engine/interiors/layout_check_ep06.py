# EP-06 layout: room 2.4 (x) x 2.9 (y) x 2.6; boxes = (name, x0,x1, y0,y1, z0,z1, floor?)
W,L,H=2.4,2.9,2.6
B=[('alcove_bed',0.0,2.0,1.9,2.9,0.0,0.42,1),
   ('bookcase',2.0,2.4,1.9,2.9,0.0,2.6,1),
   ('wardrobe',1.85,2.4,0.9,1.9,0.0,2.6,1),
   ('bridge_cab',0.0,2.0,2.55,2.9,1.75,2.6,0),
   ('wall_desk',0.0,0.5,0.95,1.95,0.72,0.75,0),
   ('toy_bench',0.0,1.2,0.0,0.4,0.0,0.45,1),
   ('chair',0.55,0.95,1.25,1.65,0.0,0.85,1),
   ('rug',0.7,1.6,0.6,1.7,0,0.01,0)]
import itertools
def ov(a,b): return a[1]<b[2] and b[1]<a[2] and a[3]<b[4] and b[3]<a[4] and a[5]<b[6] and b[5]<a[6]
bad=[(a[0],b[0]) for a,b in itertools.combinations(B,2) if ov(a,b) and 'rug' not in (a[0],b[0])]
print('overlaps',bad)
print('inside',all(0<=b[1]<b[2]<=W and 0<=b[3]<b[4]<=L and b[6]<=H for b in B))
# door: south wall x1.5-2.3, hinge east (2.3,0), r 0.8, sweeps quarter circle into room toward west
import math
hit=[b[0] for b in B if b[7] and any(math.hypot(min(max(2.3,b[1]),b[2])-2.3+0,0)>=0 for _ in [0]) and
     min(math.hypot(x-2.3,y-0) for x in [b[1],b[2],min(max(2.3,b[1]),b[2])] for y in [b[3],b[4],min(max(0,b[3]),b[4])])<0.8 and b[3]<0.8 and b[2]>1.5]
print('door arc hits',hit)
room=W*L; used=sum((b[2]-b[1])*(b[4]-b[3]) for b in B if b[7] and b[0]!='chair')
print('room m2 %.2f sqft %.0f used %.2f free %.0f%%'%(room,room*10.764,used,100*(1-used/room)))
before=[1.0*2.0, 0.9*0.45, 1.0*0.5, 0.5*0.5, 0.4*0.6, 0.35*0.35, 0.6*0.6]  # twin bed mid, dresser, desk, toy bin, bookshelf, chair, beanbag
print('before free %.0f%%'%(100*(1-sum(before)/room)))
print('mattress top 0.42+0.18=0.60, under bridge 1.75 -> headroom %.2f'%(1.75-0.6))
print('drawers 0.5 deep pull to y',1.9-0.5-0.45,'path desk->wardrobe x',0.5,'..',1.85,'=',1.35)
