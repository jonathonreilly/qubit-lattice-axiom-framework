import Positive

/-! Put a pair from the test class on opposite sides of the reflection plane.
Start with one bump at the given scale. Only translations are needed. -/

open Set MeasureTheory
open scoped ContDiff ENNReal
open YangMills YangMills.Construction
open TestFunctions SeparatedTuples LimitTheorem

namespace Excitation
noncomputable section

abbrev Bump (d θ : ℝ) (x : InfiniteLattice.AmbientSpace) (f : InfiniteLattice.AmbientSpace → ℝ) :=
  IsShapedBump euclidDistR4 closedBallR4 (fun u => ∫ z, u z) d θ x f

def slide (a : InfiniteLattice.AmbientSpace) (f : InfiniteLattice.AmbientSpace → ℝ) := fun y => f (y+a)

theorem slide_bump {d θ : ℝ} {x : InfiniteLattice.AmbientSpace} {f : InfiniteLattice.AmbientSpace → ℝ}
    (h : Bump d θ x f) (a : InfiniteLattice.AmbientSpace) : Bump d θ (x-a) (slide a f) := by
  have he : uniformNorm (slide a f) = uniformNorm f :=
    (Equiv.addRight a).iSup_comp (g := fun y => ‖f y‖)
  have he' : (∫ z, slide a f z) = ∫ z, f z := integral_add_right_eq_self f a
  have hl (C : ℝ) :
      (∀ y z, ‖slide a f y - slide a f z‖ ≤ C * euclidDistR4 y z) ↔
        ∀ y z, ‖f y - f z‖ ≤ C * euclidDistR4 y z := by
    constructor
    · intro H y z
      simpa only [slide,sub_add_cancel,euclidDistR4,sub_sub_sub_cancel_right] using H (y-a) (z-a)
    · intro H y z
      simpa only [slide,euclidDistR4,add_sub_add_right_eq_sub] using H (y+a) (z+a)
  have he'' : bestLipschitzConstant euclidDistR4 (slide a f) =
      bestLipschitzConstant euclidDistR4 f := by
    unfold bestLipschitzConstant
    congr 1
    ext C
    exact and_congr_right fun _ => hl C
  obtain ⟨⟨C,hC,hf⟩,h₀,⟨y,hy⟩,hs,hi,hb⟩ := h
  refine ⟨⟨C,hC,(hl C).mpr hf⟩,fun _ => h₀ _,⟨y-a,by simpa [slide] using hy⟩,?_,?_,?_⟩
  · intro z hz
    have hh := hs (show z+a ∈ tsupport f from
      tsupport_comp_subset_preimage f (continuous_id.add continuous_const) hz)
    change TorusMetric.euclidNormVec (z - (x - a)) ≤ d
    rw [show z - (x - a) = z+a-x by abel]
    exact hh
  · change θ * uniformNorm (slide a f) * d ^ 4 ≤ ∫ y, slide a f y
    rw [he,he']; exact hi
  · rw [he,he'']; exact hb

def axis (a : ℝ) : InfiniteLattice.AmbientSpace := fun i => if i = TimeAxis.timeIdx then a else 0

theorem coord (x : InfiniteLattice.AmbientSpace) : |x TimeAxis.timeIdx| ≤ TorusMetric.euclidNormVec x := by
  rw [TorusMetric.euclidNormVec, ← Real.sqrt_sq_eq_abs]
  exact Real.sqrt_le_sqrt (Finset.single_le_sum (f := fun i => x i ^ 2)
    (fun _ _ => sq_nonneg _) (Finset.mem_univ _))

def oriented (d : ℝ) (x : InfiniteLattice.AmbientSpace) (f : InfiniteLattice.AmbientSpace → ℝ) :=
  slide (x - axis d) f

theorem split {d θ : ℝ} (hd : 0 < d) {x : InfiniteLattice.AmbientSpace} {f : InfiniteLattice.AmbientSpace → ℝ}
    (h : Bump d θ x f) :
    (oriented (-2*d) x f, oriented (2*d) x f) ∈ separatedPairsR4 d θ ∧
    (∀ y ∈ tsupport (oriented (-2*d) x f), y TimeAxis.timeIdx < 0) ∧
    (∀ z ∈ tsupport (oriented (2*d) x f), 0 < z TimeAxis.timeIdx) := by
  have hb (a) : Bump d θ (axis a) (oriented a x f) := by
    simpa only [sub_sub_cancel,oriented] using slide_bump h (x-axis a)
  have hh (a) (y) (hy : y ∈ tsupport (oriented a x f)) :
      |y TimeAxis.timeIdx - a| ≤ d := by
    have he := (coord (y-axis a)).trans ((hb a).2.2.2.1 hy)
    simpa only [Pi.sub_apply,axis,if_true] using he
  have neg (y) (hy : y ∈ tsupport (oriented (-2*d) x f)) :
      y TimeAxis.timeIdx ≤ -d := by linarith [(abs_le.mp (hh _ _ hy)).2]
  have pos (z) (hz : z ∈ tsupport (oriented (2*d) x f)) :
      d ≤ z TimeAxis.timeIdx := by linarith [(abs_le.mp (hh _ _ hz)).1]
  refine ⟨⟨_,_,hb _,hb _,?_,?_⟩,fun y hy => (neg y hy).trans_lt (neg_neg_of_pos hd),
    fun z hz => hd.trans_le (pos z hz)⟩
  · refine le_iInf fun y => le_iInf fun hy => le_iInf fun z => le_iInf fun hz => ?_
    apply ENNReal.ofReal_le_ofReal
    apply le_trans _ (coord _)
    rw [Pi.sub_apply]
    exact le_trans (by linarith [neg y hy,pos z hz]) (neg_le_abs _)
  · obtain ⟨w,hw⟩ := h.2.2.1
    let u (a : ℝ) := w - (x - axis a)
    have hu (a) : u a ∈ tsupport (oriented a x f) := by
      apply subset_tsupport
      show f (w - (x - axis a) + (x - axis a)) ≠ 0
      rwa [sub_add_cancel]
    refine iInf_le_of_le (u (-2*d)) (iInf_le_of_le (hu _) (iInf_le_of_le
      (u (2*d)) (iInf_le_of_le (hu _) (ENNReal.ofReal_le_ofReal ?_))))
    rw [show u (-2*d) - u (2*d) = axis (-4*d) by
      ext i; simp only [u,Pi.sub_apply,axis]; split <;> ring]
    have normAxis (a : ℝ) : TorusMetric.euclidNormVec (axis a) = |a| := by
      rw [TorusMetric.euclidNormVec,Finset.sum_eq_single_of_mem TimeAxis.timeIdx
        (Finset.mem_univ _)]
      · simp [axis,Real.sqrt_sq_eq_abs]
      · intro i _ hi
        simp [axis,hi]
    rw [normAxis]
    exact abs_le.mpr ⟨by linarith,by linarith⟩

/-- One fixed time-separated test, common to all canonical phases. -/
def Cross (X : TestSpaces.SepTupleOfCard 2) : Prop :=
  (∀ y ∈ tsupport (X.val 0), y TimeAxis.timeIdx < 0) ∧
    ∀ z ∈ tsupport (X.val 1), 0 < z TimeAxis.timeIdx

theorem positive_cross {S : CumulantFamily} (h : Rich S) :
    ∃ X : TestSpaces.SepTupleOfCard 2, Cross X ∧ 0 < S 2 le_rfl X ∧
      ∀ A : DecompositionData, A.IsCanonical (centredOf S) →
        ∀ ξ, S 2 le_rfl X ≤ 48 * connectedFn (A.comp ξ) X := by
  obtain ⟨_,θ,hθ,hclasses⟩ := TheStatementsProvedTogether.testClasses_nonempty_all_scales
  obtain ⟨d₁,h₁,hpos⟩ := positive_pairs h hθ
  obtain ⟨C,_,hc⟩ := h.2.2
  obtain ⟨d₂,η,h₂,_,hl,_⟩ := hc θ hθ
  let d := min d₁ d₂
  have hd : 0 < d := lt_min h₁ h₂
  obtain ⟨Y,⟨x,_,hf,_,_⟩,_⟩ := (hclasses θ ⟨hθ.1,le_rfl⟩ d hd).1.1
  have hcd (a) : ContDiff ℝ 1 (oriented a x (Y.val 0)) :=
    (Y.property.1 0).1.comp (contDiff_id.add contDiff_const)
  obtain ⟨hpair,hn,hq⟩ := split hd hf
  obtain ⟨X,he,_⟩ := hl.twoPointLaw d ⟨hd,min_le_right _ _⟩ _ _ hpair (hcd _) (hcd _)
  refine ⟨X,?_,hpos d ⟨hd,min_le_left _ _⟩ X ?_ ?_⟩
  · unfold Cross
    rw [he]
    exact ⟨hn,hq⟩
  · rw [he]
    intro i
    fin_cases i
    · exact hcd (-2*d)
    · exact hcd (2*d)
  · rw [he]
    exact hpair

#print axioms coord
#print axioms positive_cross
#print axioms slide_bump
#print axioms split
end
end Excitation
