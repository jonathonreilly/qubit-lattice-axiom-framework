import Thermal.RoomSparse
import Thermal.RoomLimit

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Filter Wilson.Assembly ShortSteps
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

/-- The two wall arrays occupy at most one column in m, counting
the support in space separately from the thickness in time. -/
def roomSparseAt (β a T D δ : ℝ) (m : ℕ) :=
  let k := 15*m
  let d := roomDepth β k
  a*d ≤ δ ∧ ∃ t l : ℕ, 800 ≤ period t ∧ a*((period t:ℝ)+4) ≤ T ∧
    d < l ∧ l+d = t+1 ∧ T/8 ≤ a*((l:ℝ)-d) ∧
    m*(roomWalls (RoomBox t) k).card ≤ Fintype.card (StripKey (RoomBox t)) ∧
    ∃ H : Config (RoomBox t) × Config (RoomBox t) → ℝ, roomTest H ∧
      Real.exp (-D*T)/200 < roomBias β (fun z =>
        H (roomPanel k t 0 d z.1,roomPanel k t l d z.2))

theorem room_sparse_survival (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) (hr : Excitation.Rich S) :
    ∃ D : ℝ, 0 < D ∧ ∀ T : ℝ, 0 < T → ∀ δ : ℝ, 0 < δ → ∀ m : ℕ,
      ∀ᶠ j in atTop, roomSparseAt (betaAt L M (K j) g₀) (mesh L K j) T D δ m := by
  have hl : 0 < L := by have := hL.2; omega
  obtain ⟨D,hD,h⟩ := room_survival hL hw hr
  refine ⟨D,hD,fun T hT δ hδ m => ?_⟩
  let k := 15*m
  filter_upwards [h T hT k,room_physical_depth hL hw k hδ,
    beta_fits hL hw (show 0 < (k:ℝ)+1 by positivity) (show 0 < T/8 by positivity),
    sign_scales (T := 1) hL hw hδ] with j hj hd ha hh
  obtain ⟨t,l,hn,ht,hs,he,hg,hv⟩ := hj
  refine ⟨hd,t,l,hn,ht,hs,he,hg,?_,?_⟩
  · have hm := mesh_pos hl K j
    have hb : 1 ≤ betaAt L M (K j) g₀ := by linarith only [hh.1,hh.2.1]
    have hu : mesh L K j * ((k:ℝ)+1) ≤ T/8 :=
      le_trans (mul_le_mul_of_nonneg_left
        (le_mul_of_one_le_right (by positivity) hb) hm.le) ha
    have hkl : (k:ℝ)+1 ≤ l := (le_of_mul_le_mul_left (hu.trans hg) hm).trans
      (sub_le_self _ (by positivity))
    have hn' : k+1 ≤ l := by exact_mod_cast hkl
    have ha' : k+1 ≤ 2*period t := by unfold period; omega
    have hw' : ∀ i : Dir, i ≠ 0 → k+1 ≤ RoomBox t i := by
      intro i hi
      fin_cases i
      · contradiction
      all_goals exact ha'
    have hi := room_sparse _ hw'
    dsimp only [k] at hi
    rw [Nat.add_mul,Nat.one_mul,Nat.mul_assoc] at hi
    omega
  obtain ⟨H,hc,hbias⟩ := room_wall_test (hw.inputs.beta_pos j) k (r := 0) (t := t) (l := l)
    (room_depth_pos (hw.inputs.beta_pos j) k) (by simpa using hs) he.le
  exact ⟨H,hc,hv.trans_eq hbias⟩

#print axioms room_sparse_survival
end
end GapChain.Thermal
