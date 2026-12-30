import Thermal.Exclusion

/-! Per-cutoff prefactors and degrees may be unbounded along the extraction. -/

namespace GapChain.Thermal
open ShortSteps Filter Topology
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section

def Tail (L M : ℕ) (g₀ : ℝ) (K : ℕ → ℕ+) (m : ℝ) : Prop :=
  ∃ᶠ j in atTop, ∃ (C : ℝ) (p : ℕ), ∃ᶠ n : ℕ in atTop,
    pressure n (betaAt L M (K j) g₀) ≤
      C * (n:ℝ)^p * Real.exp (-(m * mesh L K j)*n)

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem absorb {u : ℝ} (hu : 0 < u) (C : ℝ) (p : ℕ) :
    ∀ᶠ n : ℕ in atTop, 10082 * (C * (n:ℝ)^p) * Real.exp (-u*n) ≤ 1 := by
  have ht := (tendsto_pow_const_mul_const_pow_of_lt_one p (Real.exp_pos (-u)).le
    (Real.exp_lt_one_iff.mpr (by linarith : -u < 0))).const_mul (10082*C)
  rw [mul_zero] at ht
  filter_upwards [ht.eventually (gt_mem_nhds (by norm_num : (0:ℝ) < 1))] with n hn
  rw [mul_comm (-u),Real.exp_nat_mul]
  change 10082*C*((n:ℝ)^p*Real.exp (-u)^n) < 1 at hn
  simpa only [mul_assoc] using hn.le

theorem upper_of_tail (hL : 0 < L) {m r : ℝ} (hr : r < m)
    (h : Tail L M g₀ K m) : Upper L M g₀ K r := by
  unfold Tail at h
  refine h.mono ?_
  rintro j ⟨C,p,hp⟩
  have hd := mul_pos (sub_pos.mpr hr) (mesh_pos hL K j)
  obtain ⟨n,hs,hn,hu⟩ := (hp.and_eventually
    ((eventually_ge_atTop 800).and (absorb hd C p))).exists
  refine ⟨n,hn,(mul_le_mul_of_nonneg_left hs (by norm_num : (0:ℝ) ≤ 10082)).trans ?_⟩
  rw [show -(m * mesh L K j) * n =
      -((m-r) * mesh L K j)*n + -(r * mesh L K j)*n by ring, Real.exp_add]
  convert mul_le_of_le_one_left (Real.exp_pos (-(r * mesh L K j)*n)).le hu using 1
  ring

theorem tail_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {m r : ℝ} (hr : 0 < r) (hlt : r < m)
    (hp : Tail L M g₀ K m) :
    HasMassGap (centredOf S) r ∧ HasUniqueVacuum (centredOf S) :=
  upper_gap hL h hr (upper_of_tail (by have := hL.2; omega) hlt hp)

-- Close the rate on a single Hilbert space. The proof of positivity of
-- the reflection form is irrelevant to the definition of the space.
theorem exact_tail_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {m : ℝ} (hm : 0 < m) (hp : Tail L M g₀ K m) :
    HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S) := by
  suffices hg : HasMassGap (centredOf S) m from ⟨hg,hg.uniqueVacuum hm⟩
  obtain ⟨pos,hr⟩ := Stage2.reconstruction hL h
  refine ⟨pos,hr,fun v hv t => ?_⟩
  have hc : Continuous (fun r : ℝ => Real.exp (-r * (t:ℝ)) * ‖v‖) := by fun_prop
  apply ge_of_tendsto (hc.continuousWithinAt (s := Set.Iio m) (x := m))
  filter_upwards [self_mem_nhdsWithin,mem_nhdsWithin_of_mem_nhds (lt_mem_nhds hm)]
    with r hr' hr₀
  obtain ⟨_,_,hg⟩ := (tail_gap hL h (show 0 < r from hr₀) (show r < m from hr') hp).1
  exact hg v hv t

/-- This pressure bound is sufficient on the fixed-observable extraction,
including when the tested time has no upper bound in physical units. -/
def Target (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
    Excitation.Rich S ∧ (∃ D : ℝ, 0 < D ∧ Lower L M g₀ K D) ∧
    ∀ m, 0 < m → Tail L M g₀ K m →
      HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S)

theorem su2_tail : FixedObservableLimit Target := by
  obtain ⟨L₀,h⟩ := su2_bounds
  refine ⟨max L₀ 13, fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd ((le_max_left ..).trans hL)
  have hadm : Conventions.IsAdmissibleBlockingFactor L := ⟨hodd,(le_max_right ..).trans hL⟩
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg₀ => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hr,hl,_⟩ := hlim g₀ hg₀
  exact ⟨K,v,ν,S,X₂,X₄,hw,hr,hl,fun _ => exact_tail_gap hadm hw.inputs⟩

#print axioms absorb
#print axioms upper_of_tail
#print axioms tail_gap
#print axioms exact_tail_gap
#print axioms su2_tail
end
end GapChain.Thermal
