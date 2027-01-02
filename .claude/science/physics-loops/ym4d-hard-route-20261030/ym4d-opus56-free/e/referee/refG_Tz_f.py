import re,os
W={}
for line in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'refG_codes.out')):
    m=re.match(r'^(\d+) (\d+) (\d+) (\d+)$',line)
    if m: W[int(m.group(1))]=int(m.group(2))
def T(z): return sum(n*z**d for d,n in W.items())
