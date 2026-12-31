import WilsonSliceSusResponse

/-!
One price for every spatial support, including the entire plane.
The dyadic list is kept fixed across the cutoff limit.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Columns
open Fold Wave Response
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)
open Curvature ObliqueWilson.Time.Dyadic
variable (c : Cutoff)

def ratio := 2 * cost c.beta (periodN c) (half c) * penalty c.beta / atTime c 1
def weights (m : ℕ) := ∑ j ∈ Ico 5 (2^m+1), U j

variable {m : ℕ} (ok : room c (m+1))
include ok

theorem half_space {i d : ℕ} (l : 2 ≤ i) (r : i ≤ 2^m+1)
    (k : atTime c i = 2*d) : atTime c 1 ≤ d ∧ 2*d ≤ half c := by
  have t := Curvature.order c l
  have e : atTime c 2 = 2*atTime c 1 := by simp [atTime]
  have z := Curvature.space c ok r
  omega

variable {D : ℕ → Finset (Face (periodN c))} {g : ℕ → Obs G (periodN c)}
  (p : uses c D g m)
include p

theorem each {i : ℕ} (h : i ∈ Ico 5 (2^m+1)) :
    probeAt c g i ≤ ratio c * sample c G 1 := by
  obtain ⟨l,r⟩ := mem_Ico.mp h
  have a : 2 ≤ i-1 := by omega
  have b : 2 ≤ i+1 := by omega
  have u : i-1 ≤ 2^m+1 := by omega
  have v : i+1 ≤ 2^m+1 := by omega
  obtain ⟨d,x,_,xd⟩ := half_ready c ok a u
  obtain ⟨e,y,_,ye⟩ := half_ready c ok b v
  obtain ⟨hs,t,w,eq,supp⟩ := p i h
  have ht : ∀ j, t j ≠ 0 → horizontal j := fun j k => hs j (by_contra fun hj => k (supp j hj))
  obtain ⟨ds,db⟩ := half_space c ok a u x
  obtain ⟨es,eb⟩ := half_space c ok b v y
  rw [probeAt,x,y,eq]
  exact trial c.beta (period_eq c) ht (early c le_rfl) ds es db eb xd ye w

theorem price_list :
    measured (probeAt c g) (2^m) ≤ (weights m * ratio c) * sample c G 1 := by
  rw [weights,sum_mul,sum_mul]
  apply sum_le_sum
  intro i h
  rw [mul_assoc]
  exact mul_le_mul_of_nonneg_left (each c ok p h) (U_nn (by have := mem_Ico.mp h; omega))

theorem necessary (hm : 3 ≤ m)
    (big : 72*signal (sample c G) (2^m) ≤ measured (probeAt c g) (2^m)) :
    72 * H 8 * entry c G 3 3 ≤ (weights m * ratio c) * entry c G 0 0 := by
  have b : 8 ≤ 2^m := pow_le_pow_right₀ (by decide : (1:ℕ) ≤ 2) hm
  have f := falling c ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide))
    ok (n:=2^m) (by omega) (by omega)
  have t : H 8 * sample c G 8 ≤ signal (sample c G) (2^m) := by
    apply single_le_sum (f:=fun i => H i * sample c G i) _ (mem_Ico.mpr (by omega : 5 ≤ 8 ∧ 8 < 2^m+1))
    intro i hi
    obtain ⟨l,u⟩ := mem_Ico.mp hi
    exact mul_nonneg (le_trans (by norm_num) (Curvature.weight (by decide : 4 ≤ 4) (by omega : 4 < i)))
      (f.1.trans (f.2 i _ (by omega) (by omega) le_rfl))
  rw [← match_entry,← match_entry,mul_assoc]
  exact (mul_le_mul_of_nonneg_left t (by norm_num : (0:ℝ) ≤ 72)).trans
    (big.trans (Columns.price_list c ok p))

#print axioms each
#print axioms price_list
#print axioms necessary

end ObliqueWilson.Time.Columns
