import Rows

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation SpatialRank

namespace Paired
noncomputable section

variable {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}
    {S : CumulantFamily} {A : DecompositionData} {ι : Type} [Fintype ι]

def gramAt (σ : TupleFunctional) (Y : ι → PositiveSpan) (k : ℕ) (i j : ι) :=
  σ.spanExtension (raw (Y i) (Y j) k)

def replica (σ : TupleFunctional) (Y : ι → PositiveSpan) (k : ℕ) (z : Vec ι) :=
  quad (fun i j => gramAt σ Y k i j ^ 2) z

def products (Y : ι → PositiveSpan) (n : ℕ) (i : ι) :=
  Phase.times (space n) (Y i) (Y i)

omit [Fintype ι] in
theorem gram_pair (hr : HasReconstruction σ p) (Y : ι → PositiveSpan) (k : ℕ) (i j : ι) :
    gramAt σ Y k i j = Phase.elem σ p (k+k) (Y i) (Y j) := by
  have he := hr.2.2.2 (Y i) (Y j) ((k:ℝ≥0)+k) 0
  have hz : embedSpatial 0 = 0 := by ext i; fin_cases i <;> rfl
  rw [hr.2.2.1.2.2.2.1.map_zero,one_apply_eq_self,hz,add_zero,
    NNReal.coe_add,NNReal.coe_natCast] at he
  exact he.symm

theorem energy_quad (σ : TupleFunctional) (Y : ι → PositiveSpan) (z : Vec ι) (k : ℕ) :
    Phase.energy σ (mix Y z) k = quad (gramAt σ Y k) z := by
  exact congrArg Complex.re (raw_sum Y k σ.spanExtension z)

/-- For each fixed array the separation is uniform in the coefficient
sphere and over all components, including measure-zero components. -/
theorem product_error (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    (Y : ι → PositiveSpan) (k : ℕ) {δ : ℝ} (hd : 0 < δ) :
    ∀ᶠ n : ℕ in atTop, ∀ x, ∀ z : Vec ι, ‖z‖ = 1 →
      |Phase.energy (A.comp x) (mix (products Y n) z) k - replica (A.comp x) Y k z| < δ := by
  have := ha.compact
  have := ha.metrizable
  obtain ⟨_,_,hb⟩ := hs.2.2
  obtain ⟨_,_,_,_,_,hp⟩ := hb 1 ⟨zero_lt_one,le_rfl⟩
  choose p hr _ using fun x => Excitation.unique hs A ha x
  by_contra h
  rw [eventually_atTop] at h
  push Not at h
  choose l hl x z hz hbad using h
  obtain ⟨u,_,m,hm,hx⟩ := isCompact_univ.tendsto_subseq (x := x) (fun _ => Set.mem_univ _)
  have hl' : Tendsto l atTop atTop := tendsto_atTop_mono hl tendsto_id
  let a n := gramAt (A.comp (x (m n))) (products Y (l (m n))) k
  let b n i j := gramAt (A.comp (x (m n))) Y k i j ^ 2
  let g i j := gramAt (A.comp u) Y k i j ^ 2
  have ht (i j) : Tendsto (fun n => a n i j) atTop (𝓝 (g i j)) := by
    simp only [a,g,gram_pair (hr _),sq]
    exact Phase.product_seq (τ := fun n => A.comp (x (m n))) (b := fun n => p (x (m n)))
      (hr u) (fun n => hr (x (m n))) (fun n => ha.comp_permInvariant (x (m n)))
      (fun n => (hp A ha (x (m n))).clustering)
      (fun W => ((ha.continuous_comp W).tendsto u).comp hx)
      (hl'.comp hm.tendsto_atTop) (k+k) (Y i) (Y i) (Y j) (Y j)
  have ht' (i j) : Tendsto (fun n => b n i j) atTop (𝓝 (g i j)) :=
    (((barycenter ha (raw (Y i) (Y j) k)).1.tendsto u).comp hx).pow 2
  obtain ⟨n,hn,hn'⟩ := ((uniform_quad ht (half_pos hd)).and
    (uniform_quad ht' (half_pos hd))).exists
  have hbad' := hbad (m n)
  rw [energy_quad] at hbad'
  exact hbad'.not_gt ((abs_sub_le _ (quad g (z (m n))) _).trans_lt
    ((add_lt_add (hn _ (hz (m n))) (by rw [abs_sub_comm]; exact hn' _ (hz (m n)))).trans_eq
      (add_halves δ)))

theorem replica_error (hs : Rich S) (ha : A.IsCanonical (centredOf S))
    (X : PositiveSpan) {δ : ℝ} (hd : 0 < δ) :
    ∀ᶠ D : ℝ in atTop, ∀ (I : Type) [Fintype I] (s : I → Site), Function.Injective s →
      ∀ x k, ∀ z : Vec I, ‖z‖ = 1 →
        |replica (A.comp x) (array s D (moved X)) k z - sqLag (A.comp x) X k| < δ := by
  obtain ⟨C,_,hb⟩ := hs.2.2
  obtain ⟨_,_,_,_,_,hp⟩ := hb 1 ⟨zero_lt_one,le_rfl⟩
  obtain ⟨R,B,h⟩ := entries C X
  have hm := mesh hd zero_lt_one B
  rw [one_pow,mul_one] at hm
  filter_upwards [eventually_gt_atTop (0:ℝ),eventually_ge_atTop R,hm] with D hD hR hm'
  intro I inst s hi x k z hz
  obtain ⟨p,hr,_⟩ := Excitation.unique hs A ha x
  apply lt_of_le_of_lt _ hm'
  apply deviation_sq hi (a := gramAt (A.comp x) (array s D (moved X)) k)
    (fun i => entry_diag hr X _ k) _ z hz
  intro i j hij
  obtain ⟨hl,he⟩ := apart (hi.ne hij) hD
  have hc := h _ p hr (hp A ha x).clustering _ _ (hD.trans_le hl) (hR.trans hl) k
  rw [he,← mul_assoc] at hc
  exact hc

#print axioms gram_pair
#print axioms energy_quad
#print axioms product_error
#print axioms replica_error
end
end Paired
