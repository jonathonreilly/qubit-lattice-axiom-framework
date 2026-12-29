import Orbit

/-! Convert a different bad test at each point into a finite sum
with strictly positive excess at a single later age. -/

open Filter Excitation
open scoped Topology

namespace Phase
noncomputable section

def slope (r : ℝ) (a : ℕ → ℝ) (k : ℕ) := (a (k+1) - r * a k) / r^k

theorem increasing {r : ℝ} {a : ℕ → ℝ} (hr : 0 < r) (h : Curvature a r) :
    Monotone (slope r a) := by
  apply monotone_nat_of_le_succ
  intro k
  unfold slope
  rw [pow_succ, ← div_div, div_right_comm]
  apply div_le_div_of_nonneg_right _ (pow_pos hr _).le
  apply (le_div_iff₀ hr).mpr
  linarith only [h k]

theorem secant {r : ℝ} {a : ℕ → ℝ} (hr : 0 < r) (h : Curvature a r) (k : ℕ) :
    r * (a k / r^k) ≤ r * a 0 + k * slope r a k := by
  induction k with
  | zero => simp
  | succ k ih =>
    have he : r * (a (k+1) / r^(k+1)) = r * (a k / r^k) + slope r a k := by
      unfold slope
      rw [pow_succ]
      field_simp
      ring
    rw [he, Nat.cast_succ, add_mul, one_mul]
    have hm := increasing hr h (Nat.le_succ k)
    linarith only [ih,hm,mul_le_mul_of_nonneg_left hm (Nat.cast_nonneg (α := ℝ) k)]

variable {X I : Type*} [TopologicalSpace X] [CompactSpace X] [Nonempty X]

theorem amplify {r : ℝ} (hr : 0 < r) (a : I → X → ℕ → ℝ)
    (hc : ∀ i k, Continuous fun x => a i x k)
    (hn : ∀ i x k, 0 ≤ a i x k) (ht : ∀ i x, Curvature (a i x) r)
    (hb : ∀ x, ∃ i, r * a i x 0 < a i x 1) :
    ∃ (s : Finset I) (k : ℕ), ∀ x, 0 < ∑ i ∈ s, (a i x (k+1) - r * a i x k) := by
  classical
  let U (i : I) := {x | r * a i x 0 < a i x 1}
  have ho (i) : IsOpen (U i) := isOpen_lt (continuous_const.mul (hc i 0)) (hc i 1)
  obtain ⟨s,hs⟩ := isCompact_univ.elim_finite_subcover U ho
    (fun x _ => Set.mem_iUnion.mpr (hb x))
  let f (x : X) := ∑ i ∈ s, max (a i x 1 - r * a i x 0) 0
  let g (x : X) := ∑ i ∈ s, r * a i x 0
  have hf : Continuous f := continuous_finsetSum _ fun i _ =>
    ((hc i 1).sub (continuous_const.mul (hc i 0))).max continuous_const
  have hg : Continuous g := continuous_finsetSum _ fun i _ => continuous_const.mul (hc i 0)
  obtain ⟨u,_,hu⟩ := isCompact_univ.exists_isMinOn Set.univ_nonempty hf.continuousOn
  obtain ⟨v,_,hv⟩ := isCompact_univ.exists_isMaxOn Set.univ_nonempty hg.continuousOn
  have hfu : 0 < f u := by
    obtain ⟨i,hi⟩ := Set.mem_iUnion.mp (hs (Set.mem_univ u))
    obtain ⟨his,hui⟩ := Set.mem_iUnion.mp hi
    exact Finset.sum_pos' (fun _ _ => le_max_right _ _)
      ⟨i,his,lt_of_lt_of_le (sub_pos.mpr hui) (le_max_left _ _)⟩
  obtain ⟨k,hk⟩ := exists_nat_gt (g v / f u)
  refine ⟨s,k,fun x => ?_⟩
  have h₁ : g x < k * f x :=
    lt_of_le_of_lt (hv (Set.mem_univ x)) (((div_lt_iff₀ hfu).mp hk).trans_le
      (mul_le_mul_of_nonneg_left (hu (Set.mem_univ x)) (Nat.cast_nonneg k)))
  have h₂ : (k:ℝ) * f x ≤ g x + (k:ℝ) * ∑ i ∈ s, slope r (a i x) k := by
    unfold f g
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
    exact Finset.sum_le_sum fun i _ =>
      (tangent hr (hn i x) (ht i x) k).trans (secant hr (ht i x) k)
  have h₃ : 0 < ∑ i ∈ s, slope r (a i x) k :=
    pos_of_mul_pos_right (by linarith only [h₁,h₂] :
      0 < (k:ℝ) * ∑ i ∈ s, slope r (a i x) k) (Nat.cast_nonneg k)
  unfold slope at h₃
  rw [← Finset.sum_div] at h₃
  simpa only [zero_mul] using (lt_div_iff₀ (pow_pos hr k)).mp h₃

#print axioms increasing
#print axioms secant
#print axioms amplify
end
end Phase
