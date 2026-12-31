import WilsonSliceSpatialFaces

/-!
Uniform over the coefficients and offsets at all entries of a
finite test. The price uses a sum of single-plaquette autocorrelations.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Curvature
open Fold Wave Response ObliqueWilson.Time.Dyadic
attribute [local instance] Response.countable Response.prob

variable (c : Cutoff)
  (D : ℕ → Finset (Face (periodN c)))

def costAt (i : ℕ) := priceOf c.beta (D i) (atTime c (i-1)) (atTime c (i+1))
def traceCost (m : ℕ) := measured (costAt c D) (2^m)

def uses (g : ℕ → Obs G (periodN c)) (m : ℕ) :=
  ∀ i ∈ Ico 5 (2^m+1), (∀ p ∈ D i, horizontal p) ∧
    ∃ t z, g i = affine t z ∧ ∀ p ∉ D i, t p = 0

variable {m : ℕ} (h : room c (m+1))
include h

theorem half_ready {j : ℕ} (lo : 2 ≤ j) (hi : j ≤ 2^m+1) :
    ∃ d : ℕ, atTime c j = 2*d ∧ Ready (half c) d ∧
      corr G (periodN c) c.beta (2*d) ≤ sample c G 1 := by
  obtain ⟨r,e⟩ := Dyadic.even c 0
  let d := j*r
  have t : atTime c j = 2*d := by rw [atTime,e]; unfold d; ring
  have k : atTime c 1 ≤ d := by
    rw [atTime,one_mul,e]
    exact Nat.mul_le_mul_right _ lo
  have a := early c (show 1 ≤ 1 by decide)
  have b := space c h hi
  rw [t] at b
  exact ⟨d,t,⟨by omega,by omega⟩,lower_time ct c.beta (su_symm 2 (by decide))
    (su_cyclic 2 (by decide)) (period_eq c) a k (by omega)⟩

theorem price_list {g : ℕ → Obs G (periodN c)} (tr : uses c D g m) :
    measured (probeAt c g) (2^m) ≤ traceCost c D m * sample c G 1 := by
  rw [traceCost,measured,measured,sum_mul]
  apply sum_le_sum
  intro i hi
  obtain ⟨sp,t,z,eq,supp⟩ := tr i hi
  obtain ⟨u,v⟩ := mem_Ico.mp hi
  obtain ⟨a,x,l,p⟩ := half_ready c h (j:=i-1) (by omega) (by omega)
  obtain ⟨b,y,r,q⟩ := half_ready c h (j:=i+1) (by omega) (by omega)
  have hn : 2 ≤ periodN c := by
    have := l.1
    have := l.2
    rw [period_eq]
    omega
  rw [probeAt,costAt,eq,x,y,mul_assoc]
  exact mul_le_mul_of_nonneg_left
    (affine_le c.beta (period_eq c) l r p q hn (D i) sp t z supp) (U_nn (by omega))

theorem necessary {g : ℕ → Obs G (periodN c)} (tr : uses c D g m) (hm : 3 ≤ m)
    (big : 72*signal (sample c G) (2^m) ≤ measured (probeAt c g) (2^m)) :
    72 * H 8 * entry c G 3 3 ≤ traceCost c D m * entry c G 0 0 := by
  have b : 8 ≤ 2^m := pow_le_pow_right₀ (by decide : (1:ℕ) ≤ 2) hm
  have f := falling c ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide))
    h (n:=2^m) (by omega) (by omega)
  have t : H 8 * sample c G 8 ≤ signal (sample c G) (2^m) := by
    apply single_le_sum (f:=fun i => H i * sample c G i) _ (mem_Ico.mpr (by omega : 5 ≤ 8 ∧ 8 < 2^m+1))
    intro i hi
    obtain ⟨l,u⟩ := mem_Ico.mp hi
    exact mul_nonneg (le_trans (by norm_num) (weight (by decide : 4 ≤ 4) (by omega : 4 < i)))
      (f.1.trans (f.2 i _ (by omega) (by omega) le_rfl))
  rw [← match_entry,← match_entry,mul_assoc]
  exact (mul_le_mul_of_nonneg_left t (by norm_num : (0:ℝ) ≤ 72)).trans
    (big.trans (price_list c D h tr))

#print axioms half_ready
#print axioms price_list
#print axioms necessary
end ObliqueWilson.Time.Curvature
