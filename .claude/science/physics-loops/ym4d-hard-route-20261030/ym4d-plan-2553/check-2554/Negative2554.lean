/- Negative controls: tightened versions of the finite geometry statements must be FALSE, so the originals are not vacuous. -/
namespace Neg
def inArc (m o l x : Nat) : Bool := decide ((x + m - o % m) % m < l)
def meets (m o l R : Nat) : Bool := (List.range R).any fun x => inArc m o l x
def childB (m n l o : Nat) : Nat := if n = m then (o + m / 2) % m else (o + n - l) % m
def both (m n l R : Nat) : Nat :=
  ((List.range m).filter fun o => meets m o l R && meets m (childB m n l o) l R).length
def cases : List (Nat × Nat × Nat × Nat) :=
  (List.range 11).flatMap fun m => if m % 2 != 0 || m < 4 then [] else
    (List.range (m+1)).flatMap fun n => if n < 3 then [] else
      (List.range n).flatMap fun l => if 2*l < n then [] else
        (List.range (l+1)).filterMap fun R => if R == 0 then none else some (m,n,l,R)
/-- number of parameter cases covered by `exceptional_offsets` -/
theorem case_count : cases.length = 220 := by decide +kernel
/-- the count equals `2l-n+2R-2` in some case, so the bound `2l-n+2R` cannot be lowered by three -/
theorem sharp : (cases.any fun (m,n,l,R) => decide (both m n l R + n + 3 > 2*l + 2*R)) = true := by decide +kernel
end Neg
#eval Neg.cases.length
#eval (Neg.cases.map fun (m,n,l,R) => (2*l + 2*R - (Neg.both m n l R + n) : Nat)).foldl min 100
#print axioms Neg.case_count
#print axioms Neg.sharp
