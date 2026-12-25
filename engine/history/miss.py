import json,os,sys
for h in sys.argv[1:]:
    T=json.load(open(f'/home/claude/financier-videos/work/history/{h}/b3d/tl.json')); H=set(int(f[:5]) for f in os.listdir(f'/home/user/{h}f')); r=[]
    for s in T:
        a,b=round(s['start']*24),round(s['end']*24); m=[i for i in range(a+a%2,b,2) if i not in H]; m and r.append((s['shot'],len(m)))
    print(h,len(H),r)
