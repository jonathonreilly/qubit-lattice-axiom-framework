"""Make the direct, unsigned histories and Lean proofs in a fresh replay directory."""
from pathlib import Path
import sys

from generate import arr, fixed_data, graph, key
from geometry_data import geometry_data
import numpy as np

MARK_Q, BITS, HALF = 41, 8, 11
ORD_Q = 257
GROUP = 4


def group_name(family, a):
    return f"H{family}_{a//GROUP:02}"


def tree(items):
    if len(items) == 1:
        return items[0]
    m = len(items)//2
    return "⟨"+tree(items[:m])+","+tree(items[m:])+"⟩"


def lookup(kind, fam, lo, hi):
    if hi == lo+1:
        return f"{kind}{fam}_{lo}"
    m = (lo+hi)//2
    return f"(if i < {m} then {lookup(kind,fam,lo,m)} else {lookup(kind,fam,m,hi)})"


def histories(root, q, bits, depth, rules, folder, family):
    nb = 1 << bits
    trace = np.empty((192,q,nb,depth+1),dtype='<u8')
    trace[...,0] = 0
    trace[root,0,0,0] = 1
    back, delivered = np.empty((192,q,nb),dtype=np.int32), np.empty((q,nb),dtype=np.int32)
    for a,(rev,jump,l,sl,m,sm) in enumerate(rules):
        j = (np.arange(q)-jump)%q
        h = np.asarray([key(32*((int(c)+sl)%q)+l,bits)^key(32*((int(c)+sm)%q)+m,bits) for c in j])
        back[rev] = (a*q+j[:,None])*nb + (h[:,None]^np.arange(nb))
    for n in range(depth):
        rec = trace[...,n].ravel()[back].reshape(32,6,q,nb)
        trace[...,n+1] = (rec.sum(axis=1)[:,None]-rec).reshape(192,q,nb)
    out = [(int(trace[root,0,0,n]),int(trace[root,0,:,n].max())) for n in range(2,depth+1,2)]
    for a,(rev,*_) in enumerate(rules):
        trace[a].tofile(folder/f'w{family}_{a}.bin')
        delivered[:] = back[rev]-a*q*nb
        trace[a].reshape(q*nb,depth+1)[delivered].tofile(folder/f'd{family}_{a}.bin')
    return out


def source(folder, name, imports, body):
    text = ''.join(f'import {s}\n' for s in dict.fromkeys(imports))
    text += 'namespace Walk45\nset_option maxHeartbeats 0\nset_option maxRecDepth 200000\n'
    (folder/(name+'.lean')).write_text(text+body+'\nend Walk45\n')


def theorem(name, statement, proof):
    return f'theorem {name} : {statement} := {proof}\n#print axioms {name}\n'


def make_family(folder, fam, root, rules):
    box = f'box{fam}'
    counts = f'counts{fam}'
    for begin in range(0,192,GROUP):
        name=group_name(fam,begin)
        body=''
        names=[]
        for a in range(begin,begin+GROUP):
            for ch in 'wd':
                label=f'{ch}{fam}_{a}'
                body+=f'noncomputable def {label} : Nat := walkNat% "{label}.bin"\n'
            names.append(f'transport {box} board[{a}]! linkPlanes w{fam}_{a} = d{fam}_{a}')
        thm=f'transfer{fam}_{begin//GROUP}'
        # Parenthesize exactly the tree used by All.
        def binary(xs):
            if len(xs) == 1:
                return '(' + xs[0] + ')'
            return '('+binary(xs[:len(xs)//2])+' ∧ '+binary(xs[len(xs)//2:])+')'
        body+=theorem(thm,binary(names),tree(['by decide']*GROUP))
        source(folder,name,['Tables','Witness'],body)
    for v in range(32):
        b=6*v
        rev=[rules[a][0] for a in range(b,b+6)]
        imports=[group_name(fam,a) for a in list(range(b,b+6))+rev]
        recv=[f'd{fam}_{a}' for a in rev]
        # Explicit local expressions keep unrelated big literals out of reduction.
        total=f'total{fam}_{v}'
        body=f'noncomputable def {total} : Nat := ' + ' + '.join(recv)+'\n'
        checks=[f'rowEq {box} {str(a==root).lower()} w{fam}_{a} {recv[i]} {total}' for i,a in enumerate(range(b,b+6))]
        th=f'node{fam}_{v}'
        body+=theorem(th,'('+' && '.join(checks)+') = true','by decide')
        source(folder,f'N{fam}_{v:02}',imports,body)
    w=f'w{fam}_{root}'
    source(folder,f'R{fam}',[group_name(fam,root)],
           theorem(f'returns{fam}',f'{counts}.size = {box}.depth/2 ∧ (List.range {counts}.size).all (fun i => returnBound {box} {w} (2*(i+1)) {counts}[i]!.2 {counts}[i]!.1) = true','by decide'))
    body=''
    for kind in 'wd':
        body+=f'noncomputable def {kind}At{fam} (i : Nat) : Nat := '+lookup(kind,fam,0,192)+'\n'
    chunks=[tree([f'transfer{fam}_{i}' for i in range(j,j+64//GROUP)]) for j in range(0,192//GROUP,64//GROUP)]
    nproof=tree([f'node{fam}_{v}' for v in range(32)])
    proof=f'by\n  refine ⟨wAt{fam},dAt{fam},⟨{chunks[0]},{chunks[1]},{chunks[2]}⟩,?_,returns{fam}⟩\n  exact {nproof}'
    body+=theorem(f'family{fam}',f'certified {box} board linkPlanes {root} {counts}',proof)
    source(folder,f'Family{fam}',[f'N{fam}_{v:02}' for v in range(32)]+[f'R{fam}'],body)


def main(folder):
    folder.mkdir(exist_ok=True)
    _,_,_,rules=graph()
    fixed_data(MARK_Q,BITS,folder,rules)
    geometry_data(folder/'Basis.lean')
    lines=[]
    cases = [(q, bits, n, root)
             for q, bits, n in ((ORD_Q, 0, 22), (MARK_Q, BITS, 2*HALF-2))
             for root in (0, 4)]
    for fam, (q, bits, n, root) in enumerate(cases):
        caps=histories(root,q,bits,n,rules,folder,fam)
        lines += [f'def box{fam} : Box := ⟨{q},{bits},{n}⟩',
                  f'def counts{fam} : Counts := '+arr(f'({z},{m})' for z,m in caps)]
        make_family(folder,fam,root,rules)
    source(folder,'Tables',['Board','Direct'],'\n'.join(lines))


if __name__=='__main__':
    main(Path(sys.argv[1]))
