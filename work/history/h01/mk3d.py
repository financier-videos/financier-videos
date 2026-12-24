import json
T=json.load(open('h01/b3d/tl.json'))
S={'run':[['water',0,.45],['boom',0,.55],['crowd',.1,.16],['knock',.3,.14],['knock',.9,.14],['knock',1.5,.14],['splash',1.2,.18]],
'calm':[['drip',.4,.2],['water',.0,.08],['drip',2.0,.16],['wind',.6,.05]],'stuck':[['knock',.0,.4],['rumble',0,.5],['knock',.55,.4]],
'lean':[['rumble',0,.6],['splash',.3,.25],['knock',.9,.35],['crowd',.5,.14]],'ran':[['knock',0,.3],['knock',.45,.3],['crowd',0,.16]],
'sink':[['water',0,.35],['splash',.3,.35],['rumble',.5,.4],['water',2.0,.3],['splash',3.7,.45],['drip',4.6,.35]],'where':[['drip',.15,.35],['drip',.8,.3]],
'dive':[['whoosh',0,.4],['water',0,.5],['rumble',.5,.5],['whoosh',.9,.35],['boom',1.75,.55],['water',2.1,.5],['splash',2.4,.4],['crowd',3.0,.1],['water',3.6,.35]],
'plug':[['pop',.1,.5],['water',.1,.5],['whoosh',.1,.3],['rumble',.6,.3]],'barge':[['whoosh',0,.3],['water',0,.45],['splash',.7,.4],['boom',1.2,.35]],
'canal':[['water',0,.5],['splash',.2,.3],['crowd',.1,.12],['whoosh',.8,.2]],'elec':[['drip',.2,.25],['drip',1.1,.2],['knock',2.25,.35],['knock',2.65,.25],['knock',3.05,.25]],
'out':[['crowd',0,.32],['ding',0,.25],['crowd',1.1,.28]],'pop':[['splash',1.25,.45],['pop',1.27,.3],['splash',1.5,.35],['pop',1.75,.25],['splash',1.95,.3]],'end':[['drip',.5,.18],['pop',2.9,.12]]}
import sys; sys.path.insert(0,'/home/claude/financier-videos/engine')
import make_video as mv
ok=lambda n:n in('splash','water','rumble','crowd','boom','drip','hoof','knock','wind') or hasattr(mv,'sfx_'+n)
sh=[dict(t0=x['start'],t1=x['end'],n=x['shot'],sfx=[q for q in S[x['shot']] if ok(q[0])]) for x in T]; print([n for k in S.values() for n,_,_ in k if not ok(n)],[a for a in dir(mv) if a.startswith('sfx_')])
json.dump(dict(img_dir='.',fps=24,frames='/home/user/h01f',end=T[-1]['end'],vo='h01/v2/vo3.wav',words='h01/v2/words3.json',bpm=112,root=57,music=.10,cap_y=.70,label_y=.17,labels=[['LOUISIANA, 1980',4.6,6.5],['150 FEET',12.2,13.9],['10 FEET DEEP',14.5,15.6]],hot=['disappeared','stuck','ran','salt','bathtub','eleven','backwards','lights','everybody','nine','never'],shots=sh),open('h01/spec3d.json','w'),indent=1)
