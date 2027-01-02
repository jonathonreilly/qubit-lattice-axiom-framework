# Step 5: conditional law of the plaquette signs outside a rectangle Q, given the signs of the links inside Q
import itertools, collections
def test(M3,M4,q3,q4):
    # Q = sites {0..q3}x{0..q4}; links of Q: both ends in Q without wrapping; plaquettes of Q: [0,q3)x[0,q4)
    links=[(a,b,m) for a in range(M3) for b in range(M4) for m in (3,4)]
    ix={l:i for i,l in enumerate(links)}
    inQ=[l for l in links if l[0]<=q3 and l[1]<=q4 and ((l[2]==3 and l[0]<q3) or (l[2]==4 and l[1]<q4))]
    pl=[(a,b) for a in range(M3) for b in range(M4)]
    def bits(a,b):
        return [ix[(a,b,3)],ix[((a+1)%M3,b,4)],ix[(a,(b+1)%M4,3)],ix[(a,b,4)]]
    masks={p:0 for p in pl}
    for p in pl:
        for i in bits(*p): masks[p]^=1<<i
    out=[p for p in pl if not (p[0]<q3 and p[1]<q4)]
    ins=[p for p in pl if (p[0]<q3 and p[1]<q4)]
    qm=0
    for l in inQ: qm|=1<<ix[l]
    cnt=collections.defaultdict(collections.Counter)
    for e in range(1<<len(links)):
        key=e&qm
        so=0
        for j,p in enumerate(out):
            if bin(e&masks[p]).count('1')&1: so|=1<<j
        cnt[key][so]+=1
    ok=True
    for key,c in cnt.items():
        s=0
        for p in ins: s^=bin(key&masks[p]).count('1')&1
        # expected support: all patterns with parity s, each with the same count
        if len(c)!=2**(len(out)-1): ok=False
        if len(set(c.values()))!=1: ok=False
        if any((bin(k).count('1')&1)!=s for k in c): ok=False
    print('M3=%d M4=%d Q=%dx%d plaquettes: %d classes of inside signs, uniform on parity class: %s'%(M3,M4,q3,q4,len(cnt),ok))
test(3,3,1,1); test(3,3,2,1); test(3,3,2,2); test(2,4,1,1); test(2,4,1,2); test(2,4,1,3); test(3,2,1,1)
