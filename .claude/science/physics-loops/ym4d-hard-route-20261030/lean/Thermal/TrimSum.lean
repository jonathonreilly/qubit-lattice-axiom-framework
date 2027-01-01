import Thermal.TrimPatch
import Thermal.TurnWindow

/-! The score threshold pays for both lists of links. No disjointness
between patches for different positions is required. -/

namespace GapChain.Thermal
open Wilson
noncomputable section
variable {R : Box} {β : ℝ} {t : ℕ}

theorem along_offset (s : List (Edge R)) (a : List (Edge R) → Edge R → ℝ) (c : ℝ) :
    along s (fun u e => a u e + c) = along s a + s.length * c := by
  induction s generalizing a with
  | nil => simp [along]
  | cons e s ih =>
    rw [along,along,ih (fun u f => a (e::u) f),List.length_cons]
    push_cast
    ring

def trimLevel (s : List (Edge R)) := 1 + 33600 * (s.length:ℝ)^2

/-- For a given pair one may replace the entire cylinder amplitude by
any positive minorant that agrees on the indicated set. -/
def TrimFit (β : ℝ) (t : ℕ) (s : List (Edge R)) :=
  ∃ d : Edge R → Edge R → ℝ,
    5600 * (along s fun _ e => along s fun _ f => d f e) ≤ Z β (period t) R ∧
    ∀ u f r, s = u ++ f :: r → ∀ v e w, s = v ++ e :: w →
      ∃ (a b : SlicePatch R) (x : ℝ) (p : PairFn (Slice R)) (hp : StrictAmp p),
        0 < x ∧ x ≤ 1 ∧ (∀ z, p z ≤ cylinder β R t z) ∧
        (∀ z, patchPair a b β x z ≤ trimLevel s → p z = cylinder β R t z) ∧
        pairSquare _ (twoEnds_pos hp u v) f e ≤ d f e

theorem trim_sum (hb : 0 < β) (hv : R.Valid) {s : List (Edge R)} (h : TrimFit β t s) :
    2800 * squareSum s s _ (cylinder_strict β R t) ≤ Z β (period t) R := by
  obtain ⟨d,hd,hh⟩ := h
  let C := Z β (period t) R
  let B := trimLevel s
  have hC : 0 ≤ C := (partition_pos _ _).le
  have hB : 0 < B := by unfold B trimLevel; positivity
  let c := 6*C/B
  let D := along s fun _ e => along s fun _ f => d f e
  have hsum : squareSum s s _ (cylinder_strict β R t) ≤
      along s (fun _ e => along s (fun _ f => d f e + c)) := by
    refine along_le _ _ _ fun v e w he => ?_
    refine along_le _ _ _ fun u f r hf => ?_
    obtain ⟨a,b,x,p,hp,hx,h1,hle,heq,hpair⟩ := hh u f r hf v e w he
    refine (trim_square u v f e hp (cylinder_strict _ _ _) hle).trans (add_le_add hpair ?_)
    have hm := (trim_mass hp hle (patchPair_nonneg a b β x hx) heq).trans
      (patchPair_cost a b hb hx h1 hv t)
    apply (le_div_iff₀ hB).mpr
    change B * _ ≤ 2 * C at hm
    linarith only [hm]
  have ht : squareSum s s _ (cylinder_strict β R t) ≤ D + (s.length:ℝ)^2*c := by
    have he (e : Edge R) := along_offset s (fun _ f => d f e) c
    simp_rw [he] at hsum
    rw [along_offset s (fun _ e => along s fun _ f => d f e)] at hsum
    exact hsum.trans_eq (by unfold D; ring)
  have hc : 5600 * ((s.length:ℝ)^2*c) ≤ C := by
    unfold c
    rw [← mul_div_assoc,← mul_div_assoc,div_le_iff₀ hB]
    unfold B trimLevel
    linarith only [hC]
  change 5600 * D ≤ C at hd
  change _ ≤ C
  linarith only [ht,hc,hd]

open YangMills YangMills.Construction SeparatedTuples LimitTheorem Filter ShortSteps

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem trim_window (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    {δ T : ℝ} (hd : 0 < δ) (hT : 0 < T)
    (hp : ∃ᶠ j in atTop, ∃ t : ℕ, 800 ≤ period t ∧ δ ≤ mesh L K j * period t ∧
      mesh L K j * ((period t:ℝ)+4) ≤ T ∧ ∃ hv : (testCube t).Valid,
      TrimFit (betaAt L M (K j) g₀) t (localOrder hv)) :
    HasMassGap (centredOf S) (Real.log 2 / T) ∧ HasUniqueVacuum (centredOf S) := by
  apply window_gap hL hw hd hT
  refine hp.mono ?_
  rintro j ⟨t,hn,hl,ht,hv,h⟩
  exact ⟨t,hn,hl,ht,hv,trim_sum (hw.inputs.beta_pos j) hv h⟩

#print axioms along_offset
#print axioms trim_sum
#print axioms trim_window
end
end GapChain.Thermal
