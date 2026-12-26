"""Independent integer tally and optional Lean inputs for the tally alone.

This checks grid order, symmetry multiplicities, endpoint sums and the last
inequalities. It does not certify the node enclosures or the contour boxes.
"""
import argparse
from fractions import Fraction as F
import gzip
from hashlib import sha256
from itertools import combinations_with_replacement, product
from pathlib import Path
import re

from row1906_charged_rows import limits

UNIT=10**9
LOCAL=F(-8,59049)
NEUTRAL=(F(487564,UNIT),F(487703,UNIT))


def stream(path):
    if path.suffix=='.gz': return gzip.open(path,'rt',encoding='ascii')
    return path.open(encoding='ascii')


def cover(path,n):
    with stream(path) as f:
        h=f.readline().split()
        if (len(h)!=10 or h[:7]!=['#','cover',str(n),'10','3','0','960'] or
                not re.fullmatch(r'[0-9a-f]{64}',h[9])):
            raise ValueError('expected a complete symmetric cover')
        vmax,gmax=map(int,h[7:9])
        states=[list(map(int,line.split())) for line in f]
    if len(states)!=960: raise ValueError('cover does not list all 960 initial boxes')
    old=[-1,0,0,0,0]
    for j,s in enumerate(states):
        if len(s)!=5 or s[0]!=j or any(s[i]<old[i] for i in (1,2,3,4)):
            raise ValueError('cover summary is out of order')
        if s[1]<=old[1] or s[2]<=old[2] or s[1]>s[2] or not 0<s[3]<=vmax or not 0<s[4]<=gmax:
            raise ValueError('invalid cover summary')
        old=s
    return old[3],old[4]


def budget(m,n,sector,M):
    h={('v',3):(5,1,6,5),('v',9):(5,1,6,6),
       ('g',3):(3,1,0,1),('g',9):(3,1,1,2)}
    x,t,b,e=h[sector,n]
    q=m*n//2
    return (3 if sector=='v' else 2)*M*e+M*M*(b*b+4*q*b*x+2*q*q*x*x+2*q*t*x)


def pi_log():
    def atan(k):
        s=sum(F((-1)**j,(2*j+1)*k**(2*j+1)) for j in range(24))
        return s,s+F(1,49*k**49)
    a,b=atan(5);c,d=atan(239)
    lo,hi=16*a-4*d,16*b-4*c
    z=sum(F(2,2**(2*j+1)*(2*j+1)) for j in range(36))
    up=z+F(8,3*73*2**73)
    return 11*z/(3*hi*hi),11*up/(3*lo*lo)


def outward(p,scale=UNIT):
    lo,hi=p
    return lo.numerator*scale//lo.denominator,-((-hi.numerator*scale)//hi.denominator)


def lean_number(n):
    return str(n) if n>=0 else f'({n})'


def save_lean_tally(directory,m,rows,sums,div,tail,price):
    """Emit closed kernel reductions. Each file can be checked separately."""
    directory.mkdir(parents=True,exist_ok=False)
    common=r'''import Init

namespace Row1920
structure Row where
  a : Nat
  b : Nat
  c : Nat
  d : Nat
  pairs : List (Int × Int)
deriving Repr, DecidableEq
structure Acc where
  next : Nat
  ok : Bool
  lo : Int
  hi : Int
deriving Repr, DecidableEq

def pairRank (h a b : Nat) : Nat := a*h - a*(a-1)/2 + (b-a)
def halfIndex (a : Nat) : Nat := (a-1)/2
def step (m : Nat) (acc : Acc) (r : Row) : Acc :=
  let h := m/2
  let n := h*(h+1)/2
  let ix := n*pairRank h (halfIndex r.a) (halfIndex r.b) +
              pairRank h (halfIndex r.c) (halfIndex r.d)
  let w : Int := (if r.a == r.b then 1 else 2) * (if r.c == r.d then 1 else 2)
  let angles := [r.a, r.b, r.c, r.d]
  let ok := acc.ok && angles.all (fun a => decide (a < m) && a % 2 == 1) &&
            decide (r.a ≤ r.b) && decide (r.c ≤ r.d) && ix == acc.next &&
            r.pairs.length == 5 &&
            r.pairs.all (fun p => decide (p.1 ≤ p.2) && p.1 % w == 0 && p.2 % w == 0)
  let lo := r.pairs.foldl (fun z p => z+p.1) acc.lo
  let hi := r.pairs.foldl (fun z p => z+p.2) acc.hi
  ⟨acc.next+1,ok,lo,hi⟩

end Row1920
'''
    (directory/'Row1920Ledger.lean').write_text(common,encoding='utf-8')
    setting='set_option maxRecDepth 20000\nset_option maxHeartbeats 0\n'
    startlo=starthi=0
    for start in range(0,len(rows),96):
        chunk=rows[start:start+96]
        code=['import Row1920Ledger','open Row1920',setting,'private def dataRows : List Row := [']
        for i,v in enumerate(chunk):
            pairs=', '.join(f'({lean_number(a)}, {lean_number(b)})' for a,b in zip(v[4::2],v[5::2]))
            entry='⟨'+', '.join(map(str,v[:4]))+', ['+pairs+']⟩'
            code.append(entry+(',' if i+1<len(chunk) else ']'))
        lo=startlo+sum(sum(r[4::2]) for r in chunk)
        hi=starthi+sum(sum(r[5::2]) for r in chunk)
        code.append(f'theorem ledger_{start} : dataRows.foldl (step {m}) '
                    f'⟨{start},true,{lean_number(startlo)},{lean_number(starthi)}⟩ = '
                    f'⟨{start+len(chunk)},true,{lean_number(lo)},{lean_number(hi)}⟩ := by decide')
        code.append(f'#print axioms ledger_{start}')
        (directory/f'Chunk{start:06}.lean').write_text('\n'.join(code)+'\n',encoding='utf-8')
        startlo,starthi=lo,hi
    cap=-((-tail.numerator*UNIT)//tail.denominator)
    lit=lambda i:f'({lean_number(i)} : Int)'
    tnum,tden=tail.numerator,tail.denominator
    lo=F(sums[0],div)+LOCAL+NEUTRAL[0]-tail
    hi=F(sums[1],div)+LOCAL+NEUTRAL[1]+tail
    bottom,top=outward((lo,hi))
    def endpoint_expression(value,neutral,sign):
        part=f'({lit(value)}*{UNIT}*59049-8*{div}*{UNIT}+{neutral}*{div}*59049)'
        return f'{part}*{tden}{sign}{tnum}*{UNIT}*{div}*59049'
    claims=[
        ('tailIdentity',f'{lit(tnum)}*(7^{m}-8*2^{m}) = {lit(64)}*{price}*2^{m}*{tden}'),
        ('tailPrice',f'{lit(64)}*{price}*2^{m}*{UNIT} ≤ {cap}*(7^{m}-8*2^{m})'),
        ('lowerEnd',f'{lit(bottom)}*{div}*59049*{tden} ≤ '+endpoint_expression(sums[0],487564,'-')),
        ('upperEnd',endpoint_expression(sums[1],487703,'+')+f' ≤ {lit(top)}*{div}*59049*{tden}'),
        ('upperWithinWindow',f'{lit(top)}*3200 ≤ {UNIT}*(81*16+200)'),
        ('lowerWithinWindow',f'{lit(bottom)}*800 ≥ {UNIT}*(21*16-50)')]
    code=['import Init',setting]
    for name,statement in claims:
        code.extend([f'theorem {name} : {statement} := by decide',f'#print axioms {name}'])
    (directory/'FinalArithmetic.lean').write_text('\n'.join(code)+'\n',encoding='utf-8')


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--size',required=True,type=int)
    ap.add_argument('--grid',required=True,type=Path)
    ap.add_argument('--cover3',required=True,type=Path)
    ap.add_argument('--cover9',required=True,type=Path)
    ap.add_argument('--emit-lean-tally',type=Path)
    ap.add_argument('--require-pass',action='store_true')
    args=ap.parse_args()
    limits()
    m=args.size
    if m<4 or m%2: ap.error('grid size must be even')
    bounds={3:cover(args.cover3,3),9:cover(args.cover9,9)}
    price=sum(budget(m,n,'v',v)+2*budget(m,n,'g',g) for n,(v,g) in bounds.items())
    tail=64*price/(F(7,2)**m-8)
    pairs=list(combinations_with_replacement(range(1,m,2),2))
    sums=[0]*10
    rows=[]
    row_hash=sha256()
    with stream(args.grid) as f:
        header=f.readline().rstrip('\n')
        dyadic=rf'exact dyadic m={m} B=17592186044416'
        average=rf'average-site charged determinant m={m}'
        expected=rf'# (?:{dyadic}|{average}) scale={UNIT} producer=[0-9a-f]{{64}}'
        if not re.fullmatch(expected,header):
            raise ValueError('wrong grid header')
        for first,second in product(pairs,repeat=2):
            emitted=f.readline()
            row=list(map(int,emitted.split()))
            if len(row)!=14 or row[:4]!=list(first+second):
                raise ValueError('expected the full grid in lexicographic order')
            w=(1+(row[0]!=row[1]))*(1+(row[2]!=row[3]))
            if any(x%w for x in row[4:]) or any(a>b for a,b in zip(row[4::2],row[5::2])):
                raise ValueError('wrong multiplicity or reversed endpoint')
            sums=[a+b for a,b in zip(sums,row[4:])]
            row_hash.update(emitted.encode('ascii'))
            if args.emit_lean_tally: rows.append(row)
        if f.readline(): raise ValueError('unexpected extra nodes')
    div=(m//2)**4*UNIT
    partial=(sum(sums[::2]),sum(sums[1::2]))
    qc=(F(partial[0],div)+LOCAL,F(partial[1],div)+LOCAL)
    cb=(qc[0]-tail,qc[1]+tail)
    total=(cb[0]+NEUTRAL[0],cb[1]+NEUTRAL[1])
    cmin,cmax=pi_log()
    passed=total[0]>=cmax-F(1,16) and total[1]<=cmin+F(1,16)
    print('size',m,'complete representatives',len(pairs)**2,'data-only sha256',row_hash.hexdigest())
    print('five pairs',*sums,'divisor',div)
    print('weighted row totals',*partial,'local correction',LOCAL)
    print('contour prices sum',price,'absolute integration error ceiling in nanounits',outward((0*tail,tail))[1])
    print('finite charged, bulk charged, full bulk in nanounits',*outward(qc),*outward(cb),*outward(total))
    half=F(1,16)
    print('lower and upper test edges in nanounits',*outward((cmin-half,cmax-half)),
          *outward((cmin+half,cmax+half)))
    print('lower bounds for the two clearances in nanounits',
          (total[0]-cmax+half)*UNIT//1,(cmin+half-total[1])*UNIT//1)
    print('arithmetic inclusion against both exact edges',passed,flush=True)
    if args.require_pass and not passed:
        raise ArithmeticError('the complete enclosure does not fit inside the specified window')
    if args.emit_lean_tally:
        if not passed: raise ArithmeticError('the pass-specific tally cannot be emitted')
        save_lean_tally(args.emit_lean_tally,m,rows,partial,div,tail,price)
    limits()


if __name__=='__main__': main()
