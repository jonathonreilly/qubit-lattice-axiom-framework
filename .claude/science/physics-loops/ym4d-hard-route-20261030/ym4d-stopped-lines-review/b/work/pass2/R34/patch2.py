import io
p='R34.md'
t=io.open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]); t=t.replace(a,b)
r('for in every `.md`, `.txt` and `.tex` file under `record/` (about 2,600 files, all of `library/`, the run files named in the brief,\n`committee-Y/` and `ym4d-plan-*/`).',
  'for in every `.md`, `.txt` and `.tex` file under `record/` (4,114 files: all of `library/`, the run files named in the brief,\n`committee-Y/`, `ym4d-plan-*/` and the rest).')
r('''the other four couplings must be at most
    b_*(4), about 1e-4. My kill: on a lattice''','''the other four couplings must be at most
    b_*(4) (formula at 32-37: about 3e-11; with this row's count 1554 and the bound 1 - e^(-4t) about 8e-5, my arithmetic). My kill: on a lattice''')
r('''so all four mixed couplings small means g^2 large. No weakly coupled
    trajectory, isotropic or not, enters this window.''','''so all four mixed couplings small means g^2 large. No weakly coupled
    trajectory, isotropic or not, enters this window (tree-level relation; corrections at weak coupling are factors near 1).''')
r('''Both at fixed coupling, and 1/2 was later covered by
  other means (2116-2119).''','''Both at fixed coupling; decay at 1/2 was later covered by
  another method (2116-2119).''')
io.open(p,'w',encoding='utf-8').write(t)
