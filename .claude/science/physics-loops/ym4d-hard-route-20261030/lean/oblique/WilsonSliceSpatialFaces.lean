import WilsonSliceAffine

/-!
Bound the reading of every affine trial on a set of spatial
plaquettes by the sum of their connected autocorrelations.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Curvature
open Fold Wave Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] (β : ℝ)

def horizontal (p : Face N) :=
  p.val.1 2 = 0 ∧ p.val.2.1 ≠ 2 ∧ p.val.2.2 ≠ 2

omit [NeZero N] in
theorem face_spatial (p : Face N) (h : horizontal p) : spatialOnly (Response.face p) := by
  obtain ⟨⟨x,i,j⟩,ij⟩ := p
  obtain ⟨hx,hi,hj⟩ : x 2 = 0 ∧ i ≠ 2 ∧ j ≠ 2 := h
  intro U V e
  have a : (x + Pi.single i 1 : Site N) 2 = 0 := by simp [hx,Ne.symm hi]
  have b : (x + Pi.single j 1 : Site N) 2 = 0 := by simp [hx,Ne.symm hj]
  simp only [Response.face,ContinuousMap.coe_mk,YangMills.Wilson.energy,e x hx i hi,e x hx j hj,
    e _ a j hj,e _ b i hi]

theorem centered_spatial (p : Face N) (h : horizontal p) : spatialOnly (centered β p) := by
  intro U V e
  simp only [centered,ContinuousMap.sub_apply,ContinuousMap.const_apply,face_spatial p h U V e]

theorem affine_spatial (D : Finset (Face N)) (h : ∀ p ∈ D, horizontal p)
    (t : Face N → ℝ) (z : ℝ) (supp : ∀ p ∉ D, t p = 0) :
    spatialOnly (affine t z) := by
  intro U V e
  simp only [affine,ContinuousMap.sub_apply,ContinuousMap.const_apply,Response.source,
    ContinuousMap.sum_apply,ContinuousMap.smul_apply]
  apply congrArg (· - z)
  apply sum_congr rfl
  intro p _
  by_cases k : p ∈ D
  · rw [face_spatial p (h p k) U V e]
  rw [supp p k,zero_smul,zero_smul]

def priceOf (D : Finset (Face N)) (a b : ℕ) :=
  2 * penalty β * ∑ p ∈ D, (auto β (centered β p) a + auto β (centered β p) b)

variable {B a b : ℕ} (per : N = 2*B) (l : Ready B a) (r : Ready B b)
  {C : ℝ} (x : corr G N β (2*a) ≤ C) (y : corr G N β (2*b) ≤ C)
include per l r x y

theorem short (p : Face N) (h : horizontal p) :
    response β (2*a) (2*b) (centered β p)^2 ≤
      2*C*(auto β (centered β p) (2*a) + auto β (centered β p) (2*b)) := by
  let g := centered β p
  have hg : spatialOnly g := centered_spatial β p h
  have z (d : ℕ) (hd : Ready B d) : 0 ≤ auto β g (2*d) := by
    rw [autocorrelation ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) β per hd hg]
    exact (Wave.square _).pos _
  have u := (mixed ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) β per l hg).trans
    (mul_le_mul_of_nonneg_left x (z a l))
  have v := (mixed ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) β per r hg).trans
    (mul_le_mul_of_nonneg_left y (z b r))
  rw [respond]
  linarith only [u,v,sq_nonneg (read β g (2*a)+read β g (2*b))]

theorem affine_le (hn : 2 ≤ N) (D : Finset (Face N)) (h : ∀ p ∈ D, horizontal p)
    (t : Face N → ℝ) (z : ℝ) (supp : ∀ p ∉ D, t p = 0) :
    evidence β (affine t z) (2*a) (2*b) ≤ priceOf β D (2*a) (2*b) * C := by
  apply (coefficients β _ _ hn D t z supp).trans
  have e := sum_le_sum (s:=D) fun p hp => short β per l r x y p (h p hp)
  rw [← mul_sum] at e
  exact (mul_le_mul_of_nonneg_left e (by unfold penalty; positivity : 0 ≤ penalty β)).trans_eq
    (by unfold priceOf; ring)

#print axioms centered_spatial
#print axioms affine_spatial
#print axioms affine_le
end ObliqueWilson.Time.Curvature
