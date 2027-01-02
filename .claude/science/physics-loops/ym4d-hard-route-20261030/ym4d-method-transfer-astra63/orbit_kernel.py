from orbit_bound import *
from math import ceil
import json,re,sys
sel=json.loads((root/'guide_orbits.json').read_text())
text=(root/'orbit_proof.txt').read_text()
def emit(k,lo,hi,stem):
    data=[];ids=[];tot=money=0
    for c,l,m,n,T in sel[str(k)][lo:hi]:
        h=ceil(evals(k,T)*10**12)+20
        data.append('    ⟨'+', '.join(map(str,[c,l,n,T,h]))+'⟩')
        ids.append(c);tot+=n;money+=n*h*h
    tokens=dict(STEM=stem,K=str(k),DATA=',\n'.join(data),TOT=str(tot),NUM=str(len(ids)),SUM=str(money),LO=str(ids[0]),HI=str(ids[-1]))
    src=re.sub(r'\b(?:'+'|'.join(tokens)+r')\b',lambda x:tokens[x.group(0)],text)
    print(stem,k,len(ids),tot,money,ids[0],ids[-1])
    with (root/(stem+'.lean')).open('x') as f:f.write(src)
for a in sys.argv[1:]:
    k,l,h,s=a.split(',')
    emit(int(k),int(l),int(h),s)
