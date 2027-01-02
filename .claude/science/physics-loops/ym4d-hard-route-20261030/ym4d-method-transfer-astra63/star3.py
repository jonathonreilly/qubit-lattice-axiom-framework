from pathlib import Path
exec(Path(__file__).with_name('starpinch.py').read_text().split('for beta in')[0])
for b in (.77,.79,.8,.81,.85):
 r=b/(4+b*b/6)
 print(b,[(m,test(r,m)) for m in (.96,1.,1.03,1.05,1.08,1.1,1.12,1.15,1.2,1.3)],min((test(r,m*.001)[1],m) for m in range(780,1500)))
