# Build a kernel comparison with the cited, exhaustive short word list.
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rheat import *
short=(L/'ym4d-walk45-lean'/'Basis.lean').read_text().splitlines()[9]
assert short.startswith('def shortWords : Array (Nat × Nat × Nat) := #[')
body=base().split('def tag :')[0]+short+'\n'
body+='''def residueHash (p : Nat × Nat × Nat) :=
  let (n,a,code) := p
  ((List.range n).foldl (fun (s : Nat × Nat) k =>
    let r := board[s.1]!
    let next := 6*(r.rev/6)+(code/6^(n-1-k))%6
    (next,s.2 ^^^ (1 <<< r.left) ^^^ (1 <<< r.right))) (a,0)).2
def list6 := ((shortWords.toList.drop 8).map residueHash)
theorem six : shortWords.size = 344 ∧
    (shortWords.toList.take 8).all (fun a => a.1 == 4 && residueHash a == 0) = true ∧
    (shortWords.toList.drop 8).all (fun a => a.1 == 6) = true ∧
    list6.count 0 = 48 ∧
    list6.eraseDups.all (fun h => h == 0 || list6.count h ≤ 32) = true := by decide +kernel
#print axioms six
end R2456.Res
'''
out=S/'ResidueSix.lean'
assert not out.exists()
out.write_text(body)
print('len',len(body),hashlib.sha256(body.encode()).hexdigest())
assert all(arcs[r[0]][2::2]==r[2::2] for r in arcs)
