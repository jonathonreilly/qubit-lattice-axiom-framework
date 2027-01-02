import Init

/- Finite specializations for row 2270. The general spectral and probability
   arguments in the note are analytic. Positive links are stored by tail.
   Arithmetic is over Nat or Int with denominators cleared. -/

namespace R2270

set_option maxRecDepth 100000
set_option maxHeartbeats 3000000

structure Site where
  x : Nat
  y : Nat
  z : Nat
  t : Nat
  deriving BEq, DecidableEq

abbrev Edge := Site × Nat
abbrev Face := List (Edge × Int)

def coord (a : Site) : Nat → Nat
  | 0 => a.x
  | 1 => a.y
  | 2 => a.z
  | _ => a.t

def step (a : Site) : Nat → Site
  | 0 => { a with x := a.x + 1 }
  | 1 => { a with y := a.y + 1 }
  | 2 => { a with z := a.z + 1 }
  | _ => { a with t := a.t + 1 }

def face (a : Site) (i j : Nat) : Face :=
  [((a, i), 1), ((step a i, j), 1), ((step a j, i), -1), ((a, j), -1)]

def sites : List Site := do
  let x ← List.range 3
  let y ← List.range 3
  let z ← List.range 3
  let t ← List.range 3
  pure ⟨x, y, z, t⟩

def faces : List Face := do
  let a ← sites
  let i ← List.range 4
  let j ← List.range 4
  if i < j ∧ coord a i < 2 ∧ coord a j < 2 then pure (face a i j) else []

def incidence (e : Edge) (p : Face) : Int :=
  p.foldl (fun n x => if x.1 == e then n + x.2 else n) 0

def gram (e f : Edge) : Int :=
  faces.foldl (fun n p => n + incidence e p * incidence f p) 0

def base : Site := ⟨0, 0, 0, 1⟩
def third : Edge := (step base 1, 0)
def fourth : Edge := (base, 1)

theorem guide_gram_entries : gram third third = 5 ∧ gram fourth third = 1 := by
  decide
#print axioms guide_gram_entries

theorem guide_numerator : (64 : Int) - 5 - 1 = 58 := by decide
#print axioms guide_numerator

theorem four_dimensional_array_margin :
    4 * (6 : Nat) ^ 4 < (2 * 6) ^ 16 ∧ 4 * (6 : Nat) < 100 := by decide
#print axioms four_dimensional_array_margin

end R2270
