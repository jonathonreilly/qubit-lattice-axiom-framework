import Convolve
import Threshold

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation SpatialRank

namespace Paired
noncomputable section

variable {I J K L : Type} [Fintype I] [Fintype J] [Fintype K] [Fintype L]
    {σ : TupleFunctional} {b : IsPosSemidef (reflectionForm σ)}
    {X Y : PositiveSpan} {D r : ℝ} {C : SystemsWithFiveBounds.LimitConstants}

theorem translate_bound (hb : HasReconstruction σ b) (w : Vec J) (t : J → Point)
    (he : posClass σ b Y = ∑ j, (w j : ℂ) • spaceShift σ b (t j) (posClass σ b X))
    (k : ℕ) : obs σ Y k ≤ (∑ j, ‖w j‖)^2 * obs σ X k := by
  have h : Phase.pulse σ b Y k =
      ∑ j, (w j : ℂ) • spaceShift σ b (t j) (Phase.pulse σ b X k) := by
    simp only [Phase.pulse,he,map_sum,map_smul,moves hb,time_space hb]
  have hp (W) : obs σ W k = ‖Phase.pulse σ b W k‖^2 := readout hb W k
  rw [hp,hp,h,← mul_pow]
  apply pow_le_pow_left₀ (norm_nonneg _)
  apply (norm_sum_le _ _).trans
  simp only [norm_smul,shift_norm hb,Finset.sum_mul,le_refl]

theorem translate_fast (hs : HasUniqueVacuum σ) (hb : HasReconstruction σ b)
    (hr : 0 < r) (w : Vec J) (t : J → Point)
    (he : posClass σ b Y = ∑ j, (w j : ℂ) • spaceShift σ b (t j) (posClass σ b X))
    (h : ∀ k, Phase.defect σ r X k ≤ 0) : ∀ k, Phase.defect σ r Y k ≤ 0 := by
  obtain ⟨B,hB⟩ := (bound_iff hs hr).mp h
  apply (bound_iff hs hr).mpr
  refine ⟨(∑ j, ‖w j‖)^2 * B,fun k => ?_⟩
  rw [mul_assoc]
  exact (translate_bound hb w t he k).trans (mul_le_mul_of_nonneg_left (hB k) (sq_nonneg _))

theorem class_array (hb : HasReconstruction σ b) (s : I → Site) (D : ℝ)
    (X : PositiveSpan) (z : Vec I) :
    posClass σ b (mix (array s D X) z) =
      ∑ i, (z i : ℂ) • spaceShift σ b (place D (s i)) (posClass σ b X) := by
  simp only [mix,array,map_sum,map_smul,shift_class hb]

theorem coarse (hs : HasUniqueVacuum σ) (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    (hd : 0 < D) {k : ℕ} (hp : 0 < Phase.defect σ r X k) :
    ∃ m : ℕ, 0 < m ∧ ∀ (L : Type) [Fintype L] (a : L → Site), Function.Injective a →
      ∃ V : Submodule ℂ (Vec L), Large (1/2) V ∧
        ∀ v ∈ V, ‖v‖ = 1 → 0 < Phase.defect σ r (mix (array a (m*D) X) v) k := by
  obtain ⟨b,hb,_⟩ := hs
  obtain ⟨R,B,h⟩ := size_exists C r X
  obtain ⟨T,hT⟩ := eventually_atTop.mp
    ((mesh (show (0:ℝ) < 1/2 by norm_num) hp B).and (eventually_ge_atTop R))
  obtain ⟨m,hm⟩ := exists_nat_gt (max 0 (T/D))
  have hm' : 0 < m := by exact_mod_cast (lt_of_le_of_lt (le_max_left _ _) hm)
  have hT' := hT (m*D) ((div_lt_iff₀ hd).mp ((le_max_right _ _).trans_lt hm)).le
  refine ⟨m,hm',fun L _ a ha => ?_⟩
  obtain ⟨V,hV,hv⟩ := near_of_total hp (phase_bound ha h (by positivity) hT'.2 hT'.1 hb hc k)
  refine ⟨V,hV,fun v hmem hu => ?_⟩
  have he := hv v hmem hu
  rw [continuum]
  linarith only [(abs_lt.mp he).1]

theorem replicate (hb : HasReconstruction σ b) {s : I → Site} {t : J → Site}
    {p : K → Site} {a : L → Site} {m : ℕ} {f : J → I → K} {g : L → K}
    (hf : ∀ j i, p (f j i) = t j + s i) (hg : ∀ l, p (g l) = m • a l)
    [DecidableEq K] (z : Vec I) (w : Vec J) (v : Vec L)
    (h : plant f z w = plant (fun l (_ : Unit) => g l) (WithLp.toLp 2 fun _ => (1:ℂ)) v)
    (X : PositiveSpan) (D : ℝ) :
    posClass σ b (mix (array a (m*D) X) v) =
      ∑ j, (w j : ℂ) • spaceShift σ b (place D (t j)) (posClass σ b (mix (array s D X) z)) := by
  let P (u : K) := spaceShift σ b (place D (p u)) (posClass σ b X)
  have he := congrArg (fun c : Vec K => ∑ u, (c u : ℂ) • P u) h
  dsimp only at he
  rw [plant_sum,plant_sum] at he
  have add (j i) : place D (p (f j i)) = place D (t j) + place D (s i) := by
    rw [hf]
    ext d
    simp [place,point,mul_add]
  have mul (l) : place D (p (g l)) = place (m*D) (a l) := by
    rw [hg]
    ext d
    simp [place,point,nsmul_eq_mul]
    ring
  simp only [P,add,mul,Fintype.sum_unique,one_smul,
    hb.2.2.1.2.2.2.1.map_add,mul_apply_eq_comp] at he
  simp only [class_array hb,map_sum,map_smul]
  exact he.symm

/-- Every nonzero finite spatial stencil on any positive cubic mesh
has exactly the same exponential threshold as the original test. -/
theorem stencil_iff (hs : HasUniqueVacuum σ) (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    (hd : 0 < D) (hr : 0 < r) {s : I → Site} (hi : Function.Injective s)
    {z : Vec I} (hz : z ≠ 0) (X : PositiveSpan) :
    (∀ k, Phase.defect σ r (mix (array s D X) z) k ≤ 0) ↔
      ∀ k, Phase.defect σ r X k ≤ 0 := by
  classical
  obtain ⟨b,hb,_⟩ := id hs
  constructor
  · intro h k
    by_contra! hpos
    obtain ⟨m,hm,hV⟩ := coarse hs hc hd hpos
    obtain ⟨n,d,N,t,p,a,f,g,ht,ha,hf,hg,hcard⟩ := cubes s hm
    obtain ⟨V,hlarge,hv⟩ := hV _ a ha
    obtain ⟨w,v,hmem,hunit,he⟩ := collision (plant f z)
      (plant (fun l (_ : Unit) => g l) (WithLp.toLp 2 fun _ => (1:ℂ)))
      (no_cancellation hi ht hf hz) hlarge hcard
    exact (hv v hmem hunit).not_ge (translate_fast hs hb hr w (fun j => place D (t j))
      (replicate hb hf hg z w v he X D) h k)
  · exact translate_fast hs hb hr z (fun i => place D (s i)) (class_array hb s D X z)

#print axioms translate_bound
#print axioms translate_fast
#print axioms class_array
#print axioms coarse
#print axioms replicate
#print axioms stencil_iff
end
end Paired
