# explicit routes for (E3) with 1/18 at times T = 5, 7, 11, 13 (T not divisible by 3 or 4), found by refL_dp (double), checked here with 50 digits, rounding up
import subprocess,re
src=open('work/referee/refL_routes.py').read().split("txt=open")[0]
exec(src)
y0='0.028588'
s=D(y0); fold=2*(1+s).ln()-(1+s*s).ln()
print('cap',y0,'has fold %.8f >= 1/18 = %.8f: %s'%(fold,1/18,fold>=D(1)/18))
for T,A,B in ((5,200,330),(7,220,330),(10,230,340),(11,240,350),(13,250,370)):
    o=subprocess.run(['./work/referee/refL_dp',str(T),str(2*T),y0,str(A),str(B)],capture_output=True,text=True).stdout
    m=re.search(r'YES at \((\d+),(\d+)\)',o)
    if not m: print('T=%d'%T,o.strip()); continue
    o=subprocess.run(['./work/referee/refL_dp',str(T),str(2*T),y0,str(A),str(B),m.group(1),m.group(2)],capture_output=True,text=True).stdout
    p=[(int(a),int(b)) for a,b in re.findall(r'\((\d+),(\d+)\)',o.split('route:')[1])][::-1]
    if p[0]!=(T,2*T): p=[(T,2*T)]+p
    caps,tail,rate,r1,r2=route(y0,p)
    print('T=%d'%T,' last cap %.3e, tail test %.6f > 2: %s, rate %.4f/T'%(caps[-1],tail,tail>2,rate*T))
    print('   route',' '.join('(%d,%d)'%q for q in p))
