import math,subprocess
def s_of(phi):
    lo,hi=0,1
    for _ in range(80):
        m=(lo+hi)/2
        if 2*math.log1p(m)-math.log1p(m*m)<phi: lo=m
        else: hi=m
    return hi
s18=s_of(1/18); print('fold 1/18 <-> s = %.6f'%s18)
def reach(a,b,y,A=120,B=170):
    o=subprocess.run(['./work/referee/refL_dp',str(a),str(b),repr(y),str(A),str(B)],capture_output=True,text=True).stdout
    return 'YES' in o,o.strip()
def thr(a,b,lo,hi):
    for _ in range(12):
        m=(lo+hi)/2
        if reach(a,b,m)[0]: lo=m
        else: hi=m
    return lo
for T in (1,2,3,4,5,6,7):
    t=thr(T,2*T,0.02,0.035); print('time %d, side %d: best cap reached %.5f, fold %.5f = 1/%.2f ; reaches 1/18: %s'%(T,2*T,t,2*math.log1p(t)-math.log1p(t*t),1/(2*math.log1p(t)-math.log1p(t*t)),t>=s18))
for a,b,lo,hi in ((2,3,0.007,0.012),(3,4,0.003,0.007),(1,3,0.08,0.11),(1,4,0.15,0.2),(4,6,0.007,0.012),(6,8,0.003,0.007)):
    print((a,b),'best threshold of the scalar method %.5f'%thr(a,b,lo,hi))
