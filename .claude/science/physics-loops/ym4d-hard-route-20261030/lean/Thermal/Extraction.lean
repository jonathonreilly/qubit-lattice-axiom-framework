import Thermal.PressureLimit
import Thermal.Sparse
import Thermal.Comparison

namespace GapChain.Thermal
open Filter ShortSteps Wilson.Assembly
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section

def ThermalAtCutoff (T : TorusData) (β a D : ℝ) : Prop :=
  BddAbove (rates T) ∧ 0 ≤ best T ∧ best T ≤ D*a ∧
  Tendsto (fun n : ℕ => -Real.log (pressure n β) / n) atTop (nhds (best T)) ∧
  (0 < best T → Tendsto (fun n : ℕ => largest (T.spectrum (cube (2*n)))) atTop
      (nhds (Real.exp (-best T))))

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

def boxData (h : Inputs L M g₀ K ν S) (j : ℕ) : TorusData :=
  torusData _ (h.beta_pos j)

theorem calibrated_limit (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) (hr : Excitation.Rich S) :
    ∃ D : ℝ, 0 < D ∧ ∀ᶠ j in atTop, ThermalAtCutoff (boxData h j)
      (betaAt L M (K j) g₀) (mesh L K j) D := by
  obtain ⟨D,hd,hl⟩ := lower_pressure hL h hr
  refine ⟨D,hd,?_⟩
  filter_upwards [hl] with j hj
  have hu := mul_pos hd (mesh_pos (by have := hL.2; omega : 0 < L) K j)
  have hs : ∀ n : ℕ, 800 ≤ n →
      Real.exp (-(D*mesh L K j)*n) < 20164*(boxData h j).seed n := by
    intro n hn
    have hh := (pressure_bounds (h.beta_pos j) (by omega : 3 ≤ n)).2
    unfold boxData
    linarith [hj n hn]
  obtain ⟨hb,hz,hc⟩ := lower_best hu hs
  exact ⟨hb,hz,hc,pressure_limit (h.beta_pos j) hu hj,ratio_limit hb⟩

theorem best_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {m : ℝ} (hm : 0 < m)
    (hp : ∀ r, 0 < r → r < m → ∃ᶠ j in atTop, r*mesh L K j < best (boxData h j)) :
    HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S) := by
  have ha := mesh_pos (by have := hL.2; omega : 0 < L) K
  have hh : ∀ r, 0 < r → r < m → HasMassGap (centredOf S) r := by
    intro r hr hu
    apply rate_gap hL h hr
    refine (hp r hr hu).mono ?_
    intro j hj
    obtain ⟨n,hn,hf⟩ := fit_below (mul_pos hr (ha j)) hj
    refine ⟨n,hn,?_⟩
    change 5041*(boxData h j).seed n ≤ Real.exp (-(r*mesh L K j)*n)
    linarith [seed_nonneg (boxData h j) n]
  suffices hg : HasMassGap (centredOf S) m from ⟨hg,hg.uniqueVacuum hm⟩
  obtain ⟨pos,hr⟩ := Stage2.reconstruction hL h
  refine ⟨pos,hr,fun v hv t => ?_⟩
  have hc : Continuous (fun r : ℝ => Real.exp (-r * (t:ℝ)) * ‖v‖) := by fun_prop
  apply ge_of_tendsto (hc.continuousWithinAt (s := Set.Iio m) (x := m))
  filter_upwards [self_mem_nhdsWithin,mem_nhdsWithin_of_mem_nhds (lt_mem_nhds hm)]
    with r hr' hr₀
  obtain ⟨_,_,hg⟩ := hh r hr₀ hr'
  exact hg v hv t

theorem sparse_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) (hr : Excitation.Rich S) {m : ℝ} (hm : 0 < m)
    (hp : ∃ᶠ j in atTop, Sparse (boxData h j) (m*mesh L K j)) :
    HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S) := by
  obtain ⟨_,_,hc⟩ := calibrated_limit hL h hr
  apply best_gap hL h hm
  intro r _ hu
  refine (hp.and_eventually hc).mono ?_
  rintro j ⟨hs,hj⟩
  have ha := mesh_pos (by have := hL.2; omega : 0 < L) K j
  exact lt_of_lt_of_le (mul_lt_mul_of_pos_right hu ha)
    (best_of_sparse hj.1 (mul_pos hm ha) hs)

def ThermalLimit (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, ∃ hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄,
    Excitation.Rich S ∧
    (∃ D : ℝ, 0 < D ∧ ∀ᶠ j in atTop, ThermalAtCutoff (boxData hw.inputs j)
      (betaAt L M (K j) g₀) (mesh L K j) D) ∧
    (∀ m, 0 < m → (∀ r, 0 < r → r < m →
      ∃ᶠ j in atTop, r*mesh L K j < best (boxData hw.inputs j)) →
      HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S)) ∧
    (∀ m, 0 < m → (∃ᶠ j in atTop, Sparse (boxData hw.inputs j) (m*mesh L K j)) →
      HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S))

theorem su2_limit : FixedObservableLimit ThermalLimit := by
  obtain ⟨L₀,h⟩ := su2_comparison
  refine ⟨max L₀ 13, fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd ((le_max_left ..).trans hL)
  have hadm : Conventions.IsAdmissibleBlockingFactor L := ⟨hodd,(le_max_right ..).trans hL⟩
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg₀ => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hr,_⟩ := hlim g₀ hg₀
  exact ⟨K,v,ν,S,X₂,X₄,hw,hr,calibrated_limit hadm hw.inputs hr,
    fun _ => best_gap hadm hw.inputs,fun _ => sparse_gap hadm hw.inputs hr⟩

#print axioms calibrated_limit
#print axioms best_gap
#print axioms sparse_gap
#print axioms su2_limit
end
end GapChain.Thermal
