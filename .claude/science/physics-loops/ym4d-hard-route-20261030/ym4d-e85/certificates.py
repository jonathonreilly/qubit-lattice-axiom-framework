"""Produce signed Fourier histories; the Lean sources accept only checked witnesses."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ym4d-walk45-lean"))
from generate import arr, graph, key

import numpy as np

BITS = 160
BIAS = 1 << 150
BYTES = BITS // 8
HERE = Path(__file__).resolve().parent
# q spatial cells, tag period in cells, mark bits, last height
COVERS = {"O": (1024, 1, 0, 56), "M": (256, 2, 8, 46), "C": (128, 1, 4, 46)}


def character(params, rules, chi, save=None):
    q, phases, bits, last = params
    cells = q // phases
    width = BITS*cells
    mask = (1 << width) - 1
    digit = (1 << BITS) - 1
    centre = BIAS * (mask // digit)
    states = 32*phases
    incoming = [[] for _ in range(states)]
    for j in range(phases):
        for a, (rev, dj, u, su, v, sv) in enumerate(rules):
            dest = j*32 + a//6
            src = (j+dj) % phases*32 + rev//6
            tag = key(32*((j+su) % phases)+u,bits) ^ key(32*((j+sv) % phases)+v,bits)
            negative = (tag & chi).bit_count() % 2
            shift = (-((j+dj)//phases) % cells)*BITS
            incoming[dest].append((src,shift,negative))
    old = [0] * states
    current = [1] + [0]*(states-1)
    if save is not None:
        history = np.empty((states,cells,last+1,BYTES), dtype=np.uint8)
    out = []
    for n in range(last+1):
        out.append(((current[0] + centre) % mask & digit) - BIAS)
        if save is not None:
            for v, word in enumerate(current):
                data = ((word+centre) % mask).to_bytes(cells*BYTES,"little")
                history[v,:,n,:] = np.frombuffer(data,np.uint8).reshape(cells,BYTES)
        if n == last:
            break
        following = []
        for v, edges in enumerate(incoming):
            value = -(6 if n == 1 else 5)*old[v]
            for src, shift, minus in edges:
                z = current[src]
                z = ((z << shift) & mask) + (z >> (width-shift))
                value += -z if minus else z
            # Mersenne reduction, including signed accumulators.
            z = (value & mask) + (value >> width)
            following.append(z+mask if z < 0 else z-mask if z >= mask else z)
        old,current = current,following
    if save is not None:
        for v in range(states):
            (save / f"h{v}.bin").write_bytes(history[v].tobytes())
    return out


def packed(values):
    return int.from_bytes(b"".join((BIAS+x).to_bytes(BYTES,"little") for x in values),"little")


def data_file(folder, coarse=False):
    _,_,_,rules = graph()
    code = ["import Transfer", "namespace E85", "set_option maxRecDepth 100000"]
    for name,params in COVERS.items():
        if (name=="C") != coarse:
            continue
        q,phases,bits,last = params
        tags = [key(i,bits) for i in range(32*phases)]
        code.append(f"def cover{name} : Cover := ⟨{q},{phases},{last},{arr(tags)}⟩")
        rows = [character(params,rules,chi) for chi in range(1<<bits)]
        roots = [hex(packed(vals)) for vals in rows]
        counts = []
        for slice_ in zip(*rows):
            value, rem = divmod(sum(slice_), 1<<bits)
            assert rem == 0 and value >= 0
            counts.append(value)
        code.append(f"def roots{name} : Array Nat := {arr(roots)}")
        code.append(f"def paths{name} : Array Nat := {arr(counts)}")
        code.append(f"theorem inversion{name} : roots{name}.size = {1<<bits} ∧ "
                    f"roots{name}.toList.sum = {1<<bits} * rootCode paths{name}.toList := by decide +kernel")
        code.append(f"#print axioms inversion{name}")
        (folder/f"{name}.counts").write_text("\n".join(map(str,counts))+"\n")
    (folder/("Coarse.lean" if coarse else "Counts.lean")).write_text(
        "\n".join(code+["end E85",""]))


def make_sector(folder, name, chi):
    params = COVERS[name]
    character(params,graph()[3],chi,folder)
    refs = arr(f'walkNat% "h{v}.bin"' for v in range(32*params[1]))
    text = f'''import {"Coarse" if name=="C" else "Counts"}
import Witness
namespace E85
set_option maxHeartbeats 0
set_option maxRecDepth 100000
private def history : Array Nat := {refs}
theorem sector{name}{chi} : ∃ h, witnessOK cover{name} {chi} roots{name}[{chi}]! h := by
  exact ⟨history, by unfold witnessOK; decide +kernel⟩
#print axioms sector{name}{chi}
end E85
'''
    (folder/"Sector.lean").write_text(text)


def ordinary_slices(folder, check):
    """Check a time slice against its two named predecessors before advancing."""
    rules = graph()[3]
    width = BITS*1024
    mask = (1 << width)-1
    old, now = [0]*32, [1]+[0]*31
    for n in range(57):
        module = f"OrdH{n}"
        for v, value in enumerate(now):
            (folder/f"o{v}.bin").write_bytes(value.to_bytes(width//8,"little"))
        refs = arr(f'walkNat% "o{v}.bin"' for v in range(32))
        (folder/(module+".lean")).write_text(
            f"import Witness\nnamespace E85\ndef oh{n} : Array Nat := {refs}\nend E85\n")
        check(folder,module,module,True)
        imports = "\n".join(f"import OrdH{k}" for k in range(max(0,n-2),n+1))
        # Empty arrays have no in-bounds indices. Use explicit 32 zero words.
        prev = f"oh{n-1}" if n else "(Array.replicate 32 0)"
        older = f"oh{n-2}" if n>1 else "(Array.replicate 32 0)"
        (folder/"OrdStep.lean").write_text(
            f"import Ordinary\n{imports}\nnamespace E85\n"
            f"set_option maxHeartbeats 0\nset_option maxRecDepth 100000\n"
            f"theorem ordinaryStep{n} : ordinaryOK {n} oh{n} {prev} {older} := by\n"
            f"  unfold ordinaryOK\n  decide +kernel\n#print axioms ordinaryStep{n}\nend E85\n")
        check(folder,f"OrdStep{n}","OrdStep")
        after = []
        for v in range(32):
            total = 0
            for rev,dj,*_ in rules[6*v:6*v+6]:
                shift = (-dj % 1024)*BITS
                w = now[rev//6]
                total += ((w << shift) & mask) + (w >> (width-shift))
            after.append(total-(6 if n==1 else 5)*old[v])
        old,now = now,after


def short_mark_data(folder):
    from ast import literal_eval
    source = next(s for s in (folder/"Basis.lean").read_text().splitlines()
                  if s.startswith("def shortWords "))
    words = literal_eval(source.partition("#")[2])
    rules = graph()[3]
    values = []
    for i, (n,a,code) in enumerate(words[8:]):
        _,_,left,dl,_,dr = rules[a]
        j = (-(dl if left==0 else dr)) % 257
        parity = 0
        for k in range(n):
            rev,delta,l,ls,r,rs = rules[a]
            for link,off in ((l,ls),(r,rs)):
                parity ^= 1 << ((32*((j+off)%257)+link)%127)
            a = 6*(rev//6)+(code//6**(n-1-k))%6
            j = (j+delta)%257
        values.append((parity,i))
    values.sort()
    rows = arr(f"({h},{i})" for h,i in values)
    inverse = [0]*len(values)
    for k,(_,idx) in enumerate(values):
        inverse[idx] = k
    out = ["import Short","namespace E85","open Walk45",
           "set_option maxRecDepth 100000","set_option maxHeartbeats 0",
           f"def orderedSix : Array (Nat × Nat) := {rows}",
           f"def inverseSix : Array Nat := {arr(inverse)}",
           """def agrees (k : Nat) :=
  let (h,i) := orderedSix[k]!
  let (n,a,w) := shortWords[8+i]!
  i < 336 && n == 6 && (shortResult n a w).mark == h

def orderedAt (k : Nat) :=
  let pos := inverseSix[k]!
  let h := orderedSix[k]!.1
  pos < 336 && orderedSix[pos]!.2 == k && ((h==0) == (k<48)) &&
  (k==0 || orderedSix[k-1]!.1 ≤ h) && (k<48 || 336 ≤ k+16 || orderedSix[k+16]!.1 != h)

theorem markShape : orderedSix.size = 336 ∧ inverseSix.size = 336 := by decide +kernel
#print axioms markShape"""]
    (folder/"MarkData.lean").write_text("\n".join(out+["end E85",""]))
    for lo in range(0,336,16):
        proof = f"""import MarkData
namespace E85
set_option maxRecDepth 100000
set_option maxHeartbeats 0
theorem markPart{lo} : (List.range 16).all (fun k =>
  orderedAt ({lo}+k) && agrees ({lo}+k)) = true := by decide +kernel
#print axioms markPart{lo}
end E85
"""
        (folder/f"MarkPart{lo}.lean").write_text(proof)


def corner_data(folder):
    from itertools import combinations
    from math import comb
    def edge(i,j):
        return 8*min(i,j)+max(i,j)
    edges = [edge(i,j) for i in range(8) for j in range(i) if i//2!=j//2]
    possibilities = {}
    for n in (3,4):
        temp = []
        for w in combinations([e for e in edges if e!=edge(0,3)],n):
            mask = 0
            for e in w:
                mask ^= (1<<(e//8)) ^ (1<<(e%8))
            if mask==85:
                temp.append(w)
        possibilities[n] = temp
    code = ["import Corner","namespace E85Corner","set_option maxRecDepth 100000",
            "set_option maxHeartbeats 0"]
    for arg in (2,3):
        vals = []
        for low in range(0,256,16):
            value = 0
            for s in range(low,low+16):
                cross = sum(((s>>(e//8))^(s>>(e%8)))&1 for e in edges if e!=edge(0,arg))
                nz = 23-cross
                term = sum((-1)**j * comb(cross,j)*comb(nz,n-j)*6**n*25**(7-n)
                           for n in range(8) for j in range(n+1))
                value += (-1)**((s&85).bit_count())*term
            vals.append(value)
        nums = ",".join(map(str,vals))
        code.append(f"def partial{arg} : Array Int := #[{nums}]")
        for j in range(16):
            code.append(f"theorem cut{arg}p{j} : priceSlice {arg} {16*j} = partial{arg}[{j}]! "
                        f":= by decide +kernel\n#print axioms cut{arg}p{j}")
    code.append("""theorem fourPrices :
  partial2.toList.sum ≤ (256*25^7 : Int) ∧
  partial3.toList.sum - 256*(2*6^3*25^4 + 6^4*25^3) ≤ (256*25^7 : Int) := by
  decide +kernel
#print axioms fourPrices""")
    for k in range(64):
        u,v,t = 1+2*(k//16),1+2*(k//4%4),1+2*(k%4)
        witnesses = [[],[],[]]
        if u//2!=1 and v//2!=2 and t//2!=3:
            known = {edge(2,u),edge(4,v),edge(6,t)}
            threes = [list(w) for w in possibilities[3] if known.intersection(w)]
            four = next(list(w) for w in possibilities[4] if known.intersection(w))
            witnesses = [threes[0],threes[1],four]
        code.append(f"theorem del{k} : deletionOK {k} "+" ".join(map(str,witnesses))+
                    f" = true := by decide +kernel\n#print axioms del{k}")
    (folder/"CornerData.lean").write_text("\n".join(code+["end E85Corner",""]))
