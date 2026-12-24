import json
T=json.load(open('h01/b3d/tl.json'))
S={'dry':[['impact',0,.55],['boom',0,.4],['wind',.1,.16],['drip',.7,.25]],
'run':[['water',0,.45],['boom',0,.55],['crowd',.1,.16],['knock',.3,.14],['knock',.9,.14],['knock',1.5,.14],['splash',1.2,.18]],
'calm':[['drip',.4,.2],['water',.0,.08],['drip',2.0,.16],['wind',.6,.05]],'stuck':[['knock',.0,.4],['rumble',0,.5],['knock',.55,.4]],
'lean':[['rumble',0,.6],['splash',.3,.25],['knock',.9,.35],['crowd',.5,.14]],'ran':[['knock',0,.3],['knock',.45,.3],['crowd',0,.16]],
'sink':[['water',0,.35],['splash',.3,.35],['rumble',.5,.4],['water',2.0,.3],['splash',3.7,.45],['drip',4.6,.35]],'where':[['drip',.15,.35],['drip',.8,.3]],
'dive':[['whoosh',0,.4],['water',0,.5],['rumble',.5,.5],['whoosh',.9,.35],['subboom',1.75,.6],['boom',1.75,.9],['water',2.1,.5],['splash',2.4,.4],['crowd',3.0,.1],['water',3.6,.35]],
'plug':[['pop',.1,.5],['water',.1,.5],['whoosh',.1,.3],['rumble',.6,.3]],'barge':[['whoosh',0,.3],['water',0,.45],['splash',.7,.4],['boom',1.2,.35]],
'canal':[['water',0,.5],['splash',.2,.3],['crowd',.1,.12],['whoosh',.8,.2]],'elec':[['drip',.2,.25],['drip',1.1,.2],['knock',2.25,.35],['knock',2.65,.25],['knock',3.05,.25]],
'out':[['crowd',0,.32],['ding',0,.25],['crowd',1.1,.28]],'pop':[['splash',1.25,.45],['pop',1.27,.3],['splash',1.5,.35],['pop',1.75,.25],['splash',1.95,.3]],'end':[['drip',.5,.18],['pop',2.9,.12]]}
import sys; sys.path.insert(0,'/home/claude/financier-videos/engine')
import make_video as mv
ok=lambda n:n in('splash','water','rumble','crowd','boom','drip','hoof','knock','wind') or hasattr(mv,'sfx_'+n)
CY={'sink':.775,'where':.79,'out':.775,'pop':.775,'elec':.76,'canal':.775,'run':.73}
sh=[dict(t0=x['start'],t1=x['end'],n=x['shot'],cap_y=CY.get(x['shot'],.70),sfx=[q for q in S[x['shot']] if ok(q[0])]) for x in T]; print([n for k in S.values() for n,_,_ in k if not ok(n)],[a for a in dir(mv) if a.startswith('sfx_')])
def split(n,cuts):   # cuts: [(t_end or None, zoom, cap_y)]
    i=[k for k,x in enumerate(sh) if x['n']==n][0]; b=sh[i]; out=[]; t=b['t0']
    for k,(e,z,c) in enumerate(cuts): e=e or b['t1']; out.append(dict(b,t0=t,t1=e,s0=b['t0'],s1=b['t1'],cap_y=c,**({'zoom':z} if z else {}),sfx=b['sfx'] if k==0 else [])); t=e
    sh[i:i+1]=out
split('calm',[(4.8,[1.30,.42,.56,1.42,.42,.56],.76),(None,[1.55,.62,.50,1.72,.62,.50],.74)])
split('sink',[(12.55,[1.30,.45,.56,1.42,.48,.54],.79),(None,[1.60,.66,.52,1.85,.66,.55],.79)])
split('where',[(None,[1.0,.5,.55,1.12,.5,.57],.79)])
split('pop',[(None,[1.10,.40,.58,1.20,.40,.60],.78)])
split('dive',[(19.6,None,.72),(None,None,.80)])
split('barge',[(None,None,.80)])
split('dry',[(None,None,.40)])
split('end',[(39.5,[1.05,.5,.5,1.12,.5,.52],.74),(None,[1.42,.5,.56,1.55,.5,.56],.76)])
json.dump(dict(img_dir='.',fps=24,frames='/home/user/h01f',end=T[-1]['end'],vo='h01/v2/vo4.wav',words='h01/v2/words4.json',bpm=112,root=57,music=.10,cap_y=.70,label_y=.17,labels=[['LOUISIANA, 1980',4.6,6.5],['SALT MINE',20.2,22.6],['WRONG WAY',28.0,29.5],['WAY OUT',33.1,35.3],['150 FEET',12.2,13.9],['10 FEET DEEP',14.5,15.6]],hot=['disappeared','stuck','ran','salt','bathtub','eleven','backwards','lights','everybody','nine','never'],shots=sh),open('h01/spec3d.json','w'),indent=1)
