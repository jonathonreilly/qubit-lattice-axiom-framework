import Repeat
import Telescope

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {S : CumulantFamily} {A : DecompositionData} {q c : ℝ}

theorem pulse_small (h : Rich S) (ha : A.IsCanonical (centredOf S)) (x : A.space)
    (Z : PositiveSpan) {ε : ℝ} (he : 0 < ε) : ∃ k, obs (A.comp x) Z k ≤ ε := by
  obtain ⟨C,_,hc⟩ := h.2.2
  obtain ⟨_,_,_,_,_,hp⟩ := hc 1 ⟨zero_lt_one,le_rfl⟩
  have hs := Excitation.unique h A ha
  obtain ⟨B,_,hb⟩ := bounded ha hs (fun y => (hp A ha y).clustering) Z
  have hr := Real.sqrt_pos.mpr he
  obtain ⟨k,hk⟩ := exists_nat_gt (B / Real.sqrt ε)
  refine ⟨k,?_⟩
  have hl : (k:ℝ) ≤ ((k:ℝ)+1)^2 := by nlinarith [Nat.cast_nonneg (α := ℝ) k]
  have hu : sizeAt (A.comp x) Z k ≤ Real.sqrt ε := by
    apply le_of_mul_le_mul_left _ (show 0 < ((k:ℝ)+1)^2 by positivity)
    exact (hb x k).trans (((div_lt_iff₀ hr).mp hk).le.trans (mul_le_mul_of_nonneg_right hl hr.le))
  rw [← square (hs x)]
  exact (pow_le_pow_left₀ (Real.sqrt_nonneg _) hu 2).trans_eq (Real.sq_sqrt he.le)

theorem interior_gap (h : Rich S) (ha : A.IsCanonical (centredOf S)) (x : A.space)
    (hq : 0 < q) (hq' : q < 1) (hc : 0 < c) (hcq : c ≤ (1-q)^2)
    (hh : Avoids (A.comp x) q c) : HasMassGap (A.comp x) (c/4) := by
  obtain ⟨_,_,hw⟩ := h.2.2
  obtain ⟨_,_,_,_,_,hp⟩ := hw 1 ⟨zero_lt_one,le_rfl⟩
  have hs := Excitation.unique h A ha x
  apply (step_iff hs (by positivity)).mpr
  intro Z
  have hd : Antitone (obs (A.comp x) Z) := by
    intro i j hij
    obtain ⟨_,hr,_⟩ := hs
    rw [readout hr,readout hr]
    exact decreasing (dynamics hr) _ hij
  have hn (k) : 0 ≤ obs (A.comp x) Z k := by rw [← square hs]; exact sq_nonneg _
  have he := Real.add_one_le_exp (-(c/4) + -(c/4))
  rw [Real.exp_add,← sq] at he
  apply sub_nonpos.mpr
  apply le_trans _ (mul_le_mul_of_nonneg_right
    (show 1-c/2 ≤ Real.exp (-(c/4))^2 by linarith only [he]) (hn 0))
  apply telescope_drop (half_pos hc) _ hd (fun _ he' => pulse_small h ha x Z he')
  intro k
  obtain ⟨_,hr,_⟩ := hs
  apply scaled_drop (hn (k+2)) (hd (Nat.le_succ (k+1))) (hd (Nat.le_succ k)) hc hq hq'
  · exact fun r => obs_curved (Excitation.unique h A ha x) Z r k
  exact pulse_copies hr (ha.comp_permInvariant x) (hp A ha x).clustering hh hcq Z k

theorem energy_distance {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}
    (hr : HasReconstruction σ p) (Z : PositiveSpan) (q : ℝ) :
    energy σ Z 2 - 2*q*energy σ Z 1 + q^2*energy σ Z 0 =
      ‖timeShift σ p (1+1) (posClass σ p Z) - (q : ℂ) • posClass σ p Z‖^2 := by
  let T := timeShift σ p
  let z := posClass σ p Z
  have d := dynamics hr
  have he : (⟪z,T (1+1) z⟫_ℂ).re = ‖T 1 z‖^2 := by
    rw [show T (1+1) z = T 1 (T 1 z) from d.add _ _ _,← d.symm]
    exact inner_self_eq_norm_sq (𝕜 := ℂ) _
  rw [norm_sub_rev,square_shift]
  simp only [energy,pairing hr,orbit,Nat.cast_zero,Nat.cast_one,Nat.cast_ofNat,d.zero]
  change ‖T 2 z‖^2 - 2*q*‖T 1 z‖^2 + q^2*‖z‖^2 =
    q^2 * ‖z‖^2 - 2*q * (⟪z,T (1+1) z⟫_ℂ).re + ‖T (1+1) z‖^2
  rw [he,one_add_one_eq_two]
  ring

#print axioms pulse_small
#print axioms interior_gap
#print axioms energy_distance
end
end Phase
