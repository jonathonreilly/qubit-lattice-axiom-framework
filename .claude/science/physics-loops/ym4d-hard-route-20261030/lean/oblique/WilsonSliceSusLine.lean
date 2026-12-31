import WilsonSliceSusAverage

/-!
One coordinate at a time. Different coefficients on every slice
are allowed. Each pair at a short distance is charged to contacts.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Columns
open Fold Wave Response
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)
variable {B : ℕ} (per : N = 2*B) (j : Fin 4)

def fringe (B : ℕ) := (range B).filter (fun i => ¬(4 ≤ i ∧ i+4 ≤ B))

theorem width (B : ℕ) : (fringe B).card ≤ 8 := by
  have s : fringe B ⊆ range 4 ∪ Ico (B-4) B := by
    intro i h
    simp only [fringe,mem_filter,mem_range,mem_union,mem_Ico] at h ⊢
    omega
  apply (card_le_card s).trans
  apply (card_union_le _ _).trans
  rw [card_range,Nat.card_Ico]
  omega

theorem low (f : Obs G N) (r : ZMod N) : -Q β f ≤ cross β j f f r := by
  have a := contact β j r (-f) f
  have b : Q β (-f) = Q β f := by
    simpa using scaleQ β (-1) f
  rw [b,cross,sym β (-f),map_neg,sym] at a
  unfold cross
  linarith only [a]

def combine (j : Fin 4) (f : ZMod N → Obs G N) := ∑ t, slide j t (f t)

def matchedRows (B : ℕ) (j : Fin 4) (a : ZMod N) (f : ZMod N → Obs G N) :=
  ∀ d : ℕ, 4 ≤ d → d+4 ≤ B → ∀ t r,
    2 * cross β j (f t) (f r) (2*d) ≤
      cross β j (f t) (f t) (-a + 2*d) + cross β j (f r) (f r) (a + 2*d)

variable {a : ZMod N} {f : ZMod N → Obs G N} (p : matchedRows β B j a f)

include p in
theorem pair_rows (d : ℕ) (hd : d ∈ range B) (t r : ZMod N) :
    2 * cross β j (f t) (f r) (2*d) ≤
      cross β j (f t) (f t) (-a + 2*d) + cross β j (f r) (f r) (a + 2*d) +
      (if d ∈ fringe B then 2 * (Q β (f t) + Q β (f r)) else 0) := by
  split_ifs with k
  · linarith only [contact β j (2*(d:ZMod N)) (f t) (f r),
      low β j (f t) (-a+2*d),low β j (f r) (a+2*d)]
  simp only [fringe,mem_filter,hd,true_and,not_not] at k
  rw [add_zero]
  exact p d k.1 k.2 _ _

theorem cycle (x : ZMod N) (u : ZMod N → ℝ) : ∑ t, u (t+x) = ∑ t, u t :=
  Equiv.sum_comp (Equiv.addRight x) u

include p in
theorem row (d : ℕ) (hd : d ∈ range B) :
    2 * (∑ t, bil β (slide j t (f t)) (slide j (t+2*(d:ZMod N)) (f (t+2*(d:ZMod N))))) ≤
      ∑ t, (cross β j (f t) (f t) (-a + 2*d) + cross β j (f t) (f t) (a + 2*d) +
        (if d ∈ fringe B then 4 * Q β (f t) else 0)) := by
  simp only [shift_pair,mul_sum]
  apply (sum_le_sum (s:=univ) (fun t _ => pair_rows β j p d hd t (t+2*(d:ZMod N)))).trans_eq
  by_cases k : d ∈ fringe B
  · simp only [if_pos k,mul_add,sum_add_distrib,← mul_sum]
    rw [cycle (2*(d:ZMod N)) (fun r => cross β j (f r) (f r) (a+2*d)),
        cycle (2*(d:ZMod N)) (fun r => Q β (f r))]
    ring
  simp only [if_neg k,add_zero,sum_add_distrib]
  rw [cycle (2*(d:ZMod N)) (fun r => cross β j (f r) (f r) (a+2*d))]

#print axioms width
#print axioms row

end ObliqueWilson.Time.Columns
