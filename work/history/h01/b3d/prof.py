import sys,time
sys.argv=['ep.py',sys.argv[1],'still','0','/tmp/pf','0.5']
src=open('ep.py').read().split("b, f, D = SH[shot]")[0]; exec(src)
b,f,D=SH[shot]; b(); T0=float(__import__('os').environ.get('T','2'))
for spp in (1,1,28):
    S.cycles.samples=spp
    for k in range(2):
        t0=time.time(); f(T0+k*.05); t1=time.time(); S.render.filepath='/tmp/pf/x.jpg'; bpy.ops.render.render(write_still=True); print('PF',spp,k,'upd',round(t1-t0,2),'render',round(time.time()-t1,2),flush=True)
