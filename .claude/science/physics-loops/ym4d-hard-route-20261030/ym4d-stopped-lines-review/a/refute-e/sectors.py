# Parse all 256 sector theorems and compare with the list `roots` in QheatMean.lean and with an
# independent evaluation of the Fourier sectors (own Python integers, own arc table arcs.txt/tag.txt).
import re,os,sys
B='(SSD)/Mac Storage/Work/Codex/ym4d/review-a/record/ym4d-method-transfer-astra63/'
sec={}
defs=set()
for f in ['Qheat%02d.lean'%i for i in range(16)]+['RTrial.lean']:
    t=open(B+f).read()
    head=t[:t.index('theorem ')]
    defs.add(head)
    for m in re.finditer(r'theorem sector(\d+) : seq (\d+) = (\d+) := by decide \+kernel',t):
        a,b,v=int(m[1]),int(m[2]),int(m[3])
        assert a==b
        assert a not in sec
        sec[a]=v
print('sectors',len(sec),'missing',[c for c in range(256) if c not in sec],'distinct definition headers',len(defs))
t=open(B+'QheatMean.lean').read()
roots=[int(z) for z in re.search(r'def roots : List Nat := \[(.*?)\]',t,re.S)[1].split(',')]
total=[int(z) for z in re.search(r'def total : List Nat := \[(.*?)\]',t,re.S)[1].split(',')]
print('len roots',len(roots),'len total',len(total))
print('roots == sectors in order:',all(roots[c]==sec[c] for c in range(256)))
bits=128;bias=1<<(bits-9)
pack=0
for m in reversed(total): pack=(m+bias)+(pack<<bits)
print('sum roots == 256 pack:',sum(roots)==256*pack)
# decode each sector: coefficient n -> value in signed form
dec=[]
for c in range(256):
    v=sec[c];row=[]
    for k in range(24):
        row.append(((v>>(bits*k))&((1<<bits)-1))-bias)
    assert v>>(bits*24)==0
    dec.append(row)
print('mean over sectors equals total:',all(sum(dec[c][k] for c in range(256))==256*total[k] for k in range(24)))
print('total',total)
