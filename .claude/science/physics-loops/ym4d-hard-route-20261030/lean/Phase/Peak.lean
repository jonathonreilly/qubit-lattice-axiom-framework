import Quartic
import Tail

/-! Bound a positive mass from a uniform bound on the location of
a maximum of the polynomially weighted correlation. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {S : CumulantFamily} {A : DecompositionData} {σ : TupleFunctional} {r m : ℝ}

def envelope (τ : TupleFunctional) (Z : PositiveSpan) (k : ℕ) :=
  ((k:ℝ)+1)^4 * obs τ Z k

def Peaks (A : DecompositionData) (N : ℕ) : Prop :=
  ∀ Z : PositiveSpan, ∃ ξ, ∃ i ≤ N, ∀ j, envelope (A.comp ξ) Z j ≤ envelope (A.comp ξ) Z i

def mass (N : ℕ) := Real.log 4 / (2*(N:ℝ)+1)

theorem mass_pos (N : ℕ) : 0 < mass N :=
  div_pos (Real.log_pos (by norm_num)) (by positivity)

theorem multiplier (N : ℕ) : (Real.exp (-(mass N))^2)^(2*N+1) = 1/16 := by
  let t := 2*N+1
  have ht : (t:ℝ) * -(mass N) = -Real.log 4 := by
    unfold t mass
    push_cast
    rw [mul_neg,mul_comm,div_mul_cancel₀ _ (by positivity)]
  change (Real.exp (-(mass N))^2)^t = _
  rw [← pow_mul,Nat.mul_comm 2 t,pow_mul,← Real.exp_nat_mul,ht,Real.exp_neg,
    Real.exp_log (by norm_num : (0:ℝ) < 4)]
  norm_num

theorem increase (hs : HasUniqueVacuum σ) {Z : PositiveSpan} (hr : 0 < r)
    (he : 0 < defect σ r Z 0) (k : ℕ) : r^(k+1) * obs σ Z 0 < obs σ Z (k+1) := by
  induction k with
  | zero =>
    rw [zero_add,pow_one]
    exact sub_pos.mp he
  | succ k ih =>
    have hd := (mul_pos he (pow_pos hr (k+1))).trans_le
      (persistent hs hr (le_refl (defect σ r Z 0)) (k+1))
    rw [pow_succ' r (k+1),mul_assoc]
    exact (mul_lt_mul_of_pos_left ih hr).trans (sub_pos.mp hd)

theorem from_peaks (h : Rich S) (ha : A.IsCanonical (centredOf S)) {N : ℕ} (hp : Peaks A N) :
    ∃ ξ, HasMassGap (A.comp ξ) (mass N) := by
  apply (select h ha (mass_pos N)).mpr
  intro Z
  obtain ⟨ξ,i,hi,hu⟩ := hp Z
  refine ⟨ξ,le_of_not_gt fun he => ?_⟩
  have hs := Excitation.unique h A ha ξ
  have hl := increase hs (by positivity) he (2*N)
  rw [multiplier] at hl
  have ho : obs (A.comp ξ) Z i ≤ obs (A.comp ξ) Z 0 := by
    obtain ⟨_,hr,_⟩ := hs
    rw [readout hr,readout hr]
    exact decreasing (dynamics hr) _ (Nat.zero_le i)
  have hn : 0 ≤ obs (A.comp ξ) Z i := by rw [← square hs]; exact sq_nonneg _
  have hi' : (i:ℝ)+1 ≤ N+1 := by exact_mod_cast Nat.add_le_add_right hi 1
  have hb : envelope (A.comp ξ) Z i ≤ ((N:ℝ)+1)^4 * obs (A.comp ξ) Z 0 :=
    mul_le_mul (pow_le_pow_left₀ (by positivity) hi' _) ho hn (by positivity)
  have hh := (hu (2*N+1)).trans hb
  unfold envelope at hh
  push_cast at hh
  have hlt := mul_lt_mul_of_pos_left hl (show 0 < (2*(N:ℝ)+1+1)^4 by positivity)
  linarith only [hlt,hh]

theorem peak_bound (hm : 0 < m) (hg : HasMassGap σ m) :
    ∃ N : ℕ, ∀ Z, ∃ i ≤ N, ∀ j, envelope σ Z j ≤ envelope σ Z i := by
  let r := Real.exp (-m)^2
  have hp : 0 < r := by unfold r; positivity
  have hr : r < 1 := by
    unfold r
    rw [sq,← Real.exp_add,Real.exp_lt_one_iff]
    linarith
  have ht := tendsto_pow_const_div_const_pow_of_one_lt 4 ((one_lt_inv₀ hp).mpr hr)
  obtain ⟨N,hN⟩ := eventually_atTop.1 (ht.eventually_lt_const (show (0:ℝ) < 1/16 by norm_num))
  refine ⟨N,fun Z => ?_⟩
  obtain ⟨i,hi,hmax⟩ := Finset.exists_max_image (Finset.range (N+1)) (envelope σ Z)
    ⟨0,Finset.mem_range.mpr (Nat.succ_pos _)⟩
  refine ⟨i,Nat.le_of_lt_succ (Finset.mem_range.mp hi),fun j => ?_⟩
  by_cases hj : j ≤ N
  · exact hmax j (Finset.mem_range.mpr (Nat.lt_succ_of_le hj))
  apply le_trans _ (hmax 0 (Finset.mem_range.mpr (Nat.succ_pos _)))
  have h := hN j (by omega)
  rw [inv_pow,div_inv_eq_mul] at h
  have hj' : 1 ≤ (j:ℝ) := by exact_mod_cast (show 1 ≤ j by omega)
  have hw : ((j:ℝ)+1)^4 * r^j ≤ 1 := by
    have hl := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (by positivity)
      (show (j:ℝ)+1 ≤ 2*j by linarith only [hj']) 4) (pow_pos hp j).le
    linarith only [hl,h]
  have hn : 0 ≤ obs σ Z 0 := by
    obtain ⟨_,hz,_⟩ := hg
    rw [readout hz,orbit]
    exact sq_nonneg _
  have hupper : obs σ Z j ≤ r^j * obs σ Z 0 := exp_readout hg Z j
  unfold envelope
  apply le_trans (mul_le_mul_of_nonneg_left hupper (by positivity))
  rw [← mul_assoc,Nat.cast_zero,zero_add,one_pow]
  exact mul_le_mul_of_nonneg_right hw hn

theorem peaks_iff (h : Rich S) (ha : A.IsCanonical (centredOf S)) :
    (∃ N, Peaks A N) ↔ ∃ m : ℝ, 0 < m ∧ ∃ ξ, HasMassGap (A.comp ξ) m := by
  constructor
  · rintro ⟨N,hN⟩
    exact ⟨_,mass_pos N,from_peaks h ha hN⟩
  · rintro ⟨m,hm,ξ,hξ⟩
    obtain ⟨N,hN⟩ := peak_bound hm hξ
    exact ⟨N,fun Z => ⟨ξ,hN Z⟩⟩

/-- Test the inference from a bounded quartic envelope alone on
the scalar comparison in Excitation. -/
theorem comparison :
    (∀ k : ℕ, ((k:ℝ)+1)^4 * diff slow k ≤ 6) ∧
    StrictMono (fun k : ℕ => ((k:ℝ)+1)^4 * diff slow k) := by
  constructor
  · intro k
    rw [slow_diff,← mul_div_assoc]
    apply (div_le_iff₀ (by positivity)).mpr
    linarith only [Nat.cast_nonneg (α := ℝ) k, sq_nonneg (k:ℝ),
      pow_nonneg (Nat.cast_nonneg (α := ℝ) k) 3]
  · apply strictMono_nat_of_lt_succ
    intro k
    rw [slow_ratio,Nat.cast_succ,← mul_assoc]
    apply mul_lt_mul_of_pos_right _ (show 0 < diff slow k by rw [slow_diff]; positivity)
    rw [← mul_div_assoc]
    apply (lt_div_iff₀ (by positivity)).mpr
    linarith only [Nat.cast_nonneg (α := ℝ) k, sq_nonneg (k:ℝ),
      pow_nonneg (Nat.cast_nonneg (α := ℝ) k) 3]

#print axioms comparison
#print axioms mass_pos
#print axioms multiplier
#print axioms increase
#print axioms from_peaks
#print axioms peak_bound
#print axioms peaks_iff
end
end Phase
