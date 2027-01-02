F={2:-0.2199424,3:-0.5096512}; F2={2:-1.139994,3:-0.904247}
import re
rows=[]
for l in open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'mc_weak.log')):
    m=re.match(r's=(\d+) b=([\d.]+) sweeps=\d+  H=([\d.-]+) \+- ([\d.]+)',l)
    if m: rows.append((int(m[1]),float(m[2]),float(m[3]),float(m[4])))
for s,b,H,e in rows: print('s=%d b=%g  b*(H-b-F)=%.4f +- %.4f   two-loop code F2=%.4f   difference*b = %.2f'%(s,b,b*(H-b-F[s]),b*e,F2[s],b*(b*(H-b-F[s])-F2[s])))
