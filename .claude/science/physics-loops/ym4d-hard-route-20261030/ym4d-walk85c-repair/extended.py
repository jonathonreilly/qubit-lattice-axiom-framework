"""Propose a 14-step pending history. Each time, age and seed is checked in Lean."""
from pathlib import Path
import shutil

BITS = 48
CELLS = 257
WIDTH = BITS*CELLS
DIGIT = (1 << BITS)-1
MASK = (1 << WIDTH)-1
GUARD = (MASK//DIGIT) << (BITS-1)
LENGTHS = (4, 6, 8, 10, 12, 14)


def rotate(word, jump):
    shift = BITS*(jump % CELLS)
    return ((word << shift) & MASK) | (word >> (WIDTH-shift))


def maximum(u, v):
    select = (((u+GUARD-v) & GUARD) >> (BITS-1))*DIGIT
    return (u & select) | (v & (MASK ^ select))


def vector(folder, name, numbers):
    data = []
    for i, n in enumerate(numbers):
        file = name+f"_{i}.bin"
        (folder/file).write_bytes(n.to_bytes((n.bit_length()+7)//8, "little"))
        data.append(f'walkNat% "{file}"')
    return f"def {name} : Array Nat := #["+ ",".join(data)+"]"


def write(folder, name, imports, lines):
    source = ["import "+module for module in imports]
    source += ["namespace WalkRepair2186.Pending", "set_option maxHeartbeats 0",
               "set_option maxRecDepth 100000", *lines, "end WalkRepair2186.Pending"]
    (folder/(name+".lean")).write_text("\n".join(source)+"\n")


def pending(folder, graph, check):
    shutil.copy(Path(__file__).with_name("WidePending.lean"), folder)
    check(folder, "WidePending", True)
    board = graph()[3]
    series = {}
    for f in (0,4,6):
        old = [1]+[0]*31
        now = [0]*32
        for i,(rev,jump,*_) in enumerate(board[:6]):
            if i != f:
                now[rev//6] += rotate(1,jump)
        h = [old, now]
        for t in range(1,14):
            factor = 6 if t == 1 and f == 6 else 5
            old, now = now, [sum(rotate(now[rev//6],-j) for rev,j,*_ in board[6*v:6*v+6])
                             -factor*old[v] for v in range(32)]
            h.append(now)
        series[f] = h
        key = f"hist{f}"
        label = f"WideHistory{f}"
        rows = [vector(folder,key+f"_{i}",v) for i,v in enumerate(h)]
        rows.append(f"def {key} := #["+ ",".join(key+f"_{n}" for n in range(15))+"]")
        write(folder,label,["Witness","WidePending"],rows)
        check(folder,label,True)
        for n in range(0,14):
            name = f"histCheck{f}_{n}"
            eq = (f"{key}[0]! = start ∧ {key}[1]! = first {f}" if n==0 else
                  f"{key}[{n+1}]! = step {n} {f} {key}[{n-1}]! {key}[{n}]!")
            label2 = f"WideHistCheck{f}_{n}"
            write(folder,label2,[label],[f"theorem {name} : {eq} := by decide +kernel",f"#print axioms {name}"])
            check(folder,label2)

    for f in (0,4):
        rest = [0]*192
        parent = "WidePending"
        prior = "(Array.replicate 192 0)"
        for a in range(13,0,-1):
            h = series[f]
            score = [sum(5**(13-(n-a))*h[n-a][v] for n in LENGTHS if a<n) for v in range(32)]
            here = []
            for rev,j,*_ in board:
                v = rev//6
                best = 0
                for i in range(6*v,6*v+6):
                    if i != rev:
                        best = maximum(best,rest[i])
                here.append(rotate(score[v]+best,-j))
            label = f"WideValue{f}_{a}"
            var = f"future{f}_{a}"
            write(folder,label,["Witness","WidePending"],[vector(folder,var,here)])
            check(folder,label,True)
            for lo in range(0,192,48):
                th = f"age{f}_{a}_{lo}"
                mod = f"WideAge{f}_{a}_{lo}"
                stm = (f"theorem {th} : (List.range 48).all (fun j => "
                       f"{var}[{lo}+j]! == next hist{f} {prior} {a} ({lo}+j)) = true := by decide +kernel")
                write(folder,mod,[f"WideHistory{f}",parent,label],[stm,f"#print axioms {th}"])
                check(folder,mod)
            parent, prior, rest = label, var, here


def readouts(folder, check):
    rows = []
    for f in (0, 4, 6):
        values = []
        for n in range(15):
            word = int.from_bytes((folder/f"hist{f}_{n}_0.bin").read_bytes(), "little")
            values.append(str(word & DIGIT))
        rows.append(f"def hits{f} : Array Nat := #["+ ",".join(values)+"]")
    write(folder, "WideReadouts", ["WidePending"], rows)
    check(folder, "WideReadouts", True)
    for f in (0, 4, 6):
        for lo in range(0,15,5):
            label = f"WideRoots{f}_{lo}"
            th = f"roots{f}_{lo}"
            lines = [f"theorem {th} : (List.range 5).all (fun j => "
                     f"(hist{f}[{lo}+j]![0]! &&& mask1) == hits{f}[{lo}+j]!) = true := by decide +kernel",
                     f"#print axioms {th}"]
            write(folder,label,["WideReadouts",f"WideHistory{f}"],lines)
            check(folder,label)
    for f in (0, 4):
        th = f"pendingBound{f}"
        lines = [f"theorem {th} : 1000*(future{f}_1[{f}]! &&& mask1) ≤ 1607*5^13 := by decide +kernel",
                 f"#print axioms {th}"]
        label = f"WideBound{f}"
        write(folder,label,[f"WideValue{f}_1"],lines)
        check(folder,label)


def window_tests(folder, check):
    from ast import literal_eval

    for i in range(6):
        for f in (0, 4):
            th = f"birth{f}_{i}"
            bound = 4+2*i
            stmt = f"theorem {th} : prob {i} ≤ born hits{f} {bound} ∧ 0 < prob {i} ∧ prob {i} < 1 := by decide +kernel"
            label = f"WideBirth{f}_{i}"
            write(folder,label,["Windows"],[stmt,f"#print axioms {th}"])
            check(folder,label)

    line = next(s for s in (folder/"MarkData.lean").read_text().splitlines() if s.startswith("def orderedSix "))
    hashes = [pair[0] for pair in literal_eval(line.split(":= #")[1])]
    counts = []
    for lo in range(0,335,24):
        hi = min(335,lo+24)
        count = sum(hashes[i] != 0 and hashes[i] == hashes[i+1] and
                    (i == 0 or hashes[i-1] != hashes[i]) and
                    (i+2 == len(hashes) or hashes[i+2] != hashes[i]) for i in range(lo,hi))
        counts.append(count)
        th = f"classCount{lo}"
        stmt = f"theorem {th} : (List.range {hi-lo}).countP (fun j => twoAt ({lo}+j)) = {count} := by decide +kernel"
        write(folder,f"WideClass{lo}",["Windows"],[stmt,f"#print axioms {th}"])
        check(folder,f"WideClass{lo}")
    write(folder,"WideClasses",["Windows"],[
        "theorem classTotal : ("+"+".join(map(str,counts))+":Nat) = 40 := by decide", "#print axioms classTotal"])
    check(folder,"WideClasses")
