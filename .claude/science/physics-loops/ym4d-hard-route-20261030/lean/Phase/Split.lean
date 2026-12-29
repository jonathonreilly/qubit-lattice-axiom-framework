import Insert

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {I : Type*} [Fintype I] {σ : TupleFunctional}
    {p : IsPosSemidef (reflectionForm σ)} {C : SystemsWithFiveBounds.LimitConstants}
    {F : I → PositiveSpan} {o : I} {r : ℝ} {X : PositiveSpan}

def splitEnergy (σ : TupleFunctional) (F : I → PositiveSpan) (X : PositiveSpan)
    (k : ℕ) (z : Bool × I → ℂ) :=
  blockEnergy σ F k (corner false z) + blockEnergy σ F k (corner true z) * energy σ X k

theorem split_limit {S : CumulantFamily} {A : DecompositionData}
    {b : ∀ x, IsPosSemidef (reflectionForm (A.comp x))}
    (ha : A.IsCanonical (centredOf S)) (hr : ∀ x, HasReconstruction (A.comp x) (b x))
    (hc : ∀ x, SystemsWithFiveBounds.InverseSquareClustering C (A.comp x))
    (hX : ∀ x, ⟪vacuum (A.comp x) (b x),posClass (A.comp x) (b x) X⟫_ℂ = 0)
    (F : I → PositiveSpan) (k : ℕ) {m : ℕ → ℕ} (hm : Tendsto m atTop atTop)
    {y : ℕ → A.space} {ξ : A.space} (hy : Tendsto y atTop (𝓝 ξ))
    {z : ℕ → Bool × I → ℂ} {x : Bool × I → ℂ} (hz : Tendsto z atTop (𝓝 x)) :
    Tendsto (fun n => blockEnergy (A.comp (y n)) (extendFamily F X (m n)) k (z n))
      atTop (𝓝 (splitEnergy (A.comp ξ) F X k x)) := by
  have he := gram_limit
    (A := fun n => entry (A.comp (y n)) (b (y n)) k (extendFamily F X (m n)))
    (entry_limit (τ := fun n => A.comp (y n)) (b := fun n => b (y n))
      (hr ξ) (fun n => hr (y n)) (fun n => ha.comp_permInvariant (y n)) (fun n => hc (y n))
      (fun W => ((ha.continuous_comp W).tendsto ξ).comp hy) hm (hX ξ) F k) tendsto_id hz
  rw [double_form] at he
  unfold splitEnergy
  have eq (n) := gram_read (hr (y n)) (extendFamily F X (m n)) k (z n)
  simp_rw [eq,gram_read (hr ξ)]
  exact he

theorem split_positive (hr : HasReconstruction σ p) (hb : BlockBound σ F o r)
    (hp : 0 < energy σ X 0) {z : Bool × I → ℂ} (hz : z ≠ 0) :
    0 < splitEnergy σ F X 0 z := by
  unfold splitEnergy
  have hn (x) : 0 ≤ blockEnergy σ F 0 x := (block_order hr F x).1.trans (block_order hr F x).2
  rcases corner_ne hz with h | h
  · exact add_pos_of_pos_of_nonneg (hb.1 _ h) (mul_nonneg (hn _) hp.le)
  exact add_pos_of_nonneg_of_pos (hn _) (mul_pos (hb.1 _ h) hp)

theorem split_drop (hr : HasReconstruction σ p) (hb : BlockBound σ F o r)
    (he : energy σ X 1 < r * energy σ X 0)
    {z : Bool × I → ℂ} (ho : z (false,o) = 0) (hz : z ≠ 0) :
    0 < r * splitEnergy σ F X 0 z - splitEnergy σ F X 1 z := by
  have hx : 0 ≤ energy σ X 1 := by rw [energy,pairing hr,orbit]; exact sq_nonneg _
  let a := corner false z
  let b := corner true z
  unfold splitEnergy
  by_cases h : b = 0
  · have ha : a ≠ 0 := (corner_ne hz).resolve_right (not_ne_iff.mpr h)
    have hg := hb.2 a ho ha
    change 0 < r * (blockEnergy σ F 0 a + blockEnergy σ F 0 b * _) -
      (blockEnergy σ F 1 a + blockEnergy σ F 1 b * _)
    rw [h,zero_block hr,zero_block hr,zero_mul,zero_mul,add_zero,add_zero]
    exact sub_pos.mpr hg
  have ha : blockEnergy σ F 1 a ≤ r * blockEnergy σ F 0 a := by
    by_cases hn : a = 0
    · rw [hn,zero_block hr,zero_block hr,mul_zero]
    exact (hb.2 a ho hn).le
  have hd := mul_le_mul_of_nonneg_right (block_order hr F b).2 hx
  have ht := mul_lt_mul_of_pos_left he (hb.1 b h)
  dsimp only [a,b] at ha hd ht
  linarith only [ha,hd,ht]

#print axioms split_limit
#print axioms split_positive
#print axioms split_drop
end
end Phase
