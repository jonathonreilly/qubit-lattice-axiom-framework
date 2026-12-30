import WilsonResponseGram

/-!
Uniform coercivity for the whole plaquette covariance matrix of the
periodic four-dimensional SU(2) Wilson measure, with arbitrary real
coupling. One can also subtract a continuous function of exterior links.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response
open Overlap.Two Fold Wave

def scale (β : ℝ) := 1+640*|β|

theorem scale_ge (β : ℝ) : 1 ≤ scale β := le_add_of_nonneg_right (by positivity)

theorem scale_pos (β : ℝ) : 0 < scale β := lt_of_lt_of_le one_pos (scale_ge _)

def choose (β : ℝ) : Step :=
  let x := 1-1/scale β
  have h := scale_pos β
  have a : 0 ≤ x := sub_nonneg.mpr ((div_le_iff₀ h).mpr (by simpa using scale_ge β))
  have b : x ≤ 1 := sub_le_self _ (by positivity)
  ⟨x,Real.sqrt (1-x^2),by rw [Real.sq_sqrt (by nlinarith)]; ring,a,b⟩

theorem calibrated (β : ℝ) : 1 ≤ scale β * (choose β).y^2 ∧ budget β (choose β) ≤ 307200 := by
  have h := scale_pos β
  let d := choose β
  have u : 1-d.x = 1/scale β := by change 1-(1-1/scale β) = _; ring
  have e : scale β * (1-d.x) = 1 := by rw [u,mul_div_cancel₀ _ h.ne']
  constructor
  · have l : 1-d.x ≤ d.y^2 := by nlinarith only [d.unit,d.pos,d.hi]
    exact e.ge.trans (mul_le_mul_of_nonneg_left l h.le)
  · have a : |β| * (640*(1-d.x)) ≤ 1 := by
      unfold scale at e
      linarith only [d.hi,e]
    have b : price β d ≤ 3 := (Real.exp_le_exp.mpr a).trans (by
      linarith only [Real.exp_one_lt_d9])
    change 400*(256*price β d) ≤ _
    linarith only [b]

variable {N : ℕ} [NeZero N] (β : ℝ) (d : Step) (p : Face N)
attribute [local instance] countable prob

def source (a : Face N → ℝ) : Obs G N := ∑ p, a p • face p

theorem apply_source (a : Face N → ℝ) (U : Field G N) :
    source a U = ∑ p, a p * energy G U p := by
  simp only [source,face,ContinuousMap.sum_apply,ContinuousMap.smul_apply,
    ContinuousMap.coe_mk,smul_eq_mul]

theorem read_source (hn : 2 ≤ N) (a : Face N → ℝ) :
    test (law G N β) (probe β d p) (source a) = a p * (4*d.y^2) := by
  simp only [source,map_sum,map_smul,smul_eq_mul,biorthogonal β d p hn,
    mul_ite,mul_zero,sum_ite_eq',mem_univ,↓reduceIte]

def penalty (β : ℝ) := 19200*scale β ^ 2

theorem regression (hn : 2 ≤ N) (a : Face N → ℝ) (b : Obs G N) (D : Finset (Face N))
    (off : ∀ p ∈ D, ∀ U V, Local.agreeOff p.val.1 U V → b U = b V) :
    ∑ p ∈ D, a p ^ 2 ≤ penalty β * test (law G N β) (source a - b) (source a - b) := by
  let μ := law G N β
  let f := source a - b
  let d := choose β
  have cal := calibrated β
  have t (p : Face N) (hp : p ∈ D) :
      16*a p ^ 2 ≤ scale β ^ 2 * test μ (probe β d p) f ^ 2 := by
    unfold f
    rw [map_sub,read_source β d p hn,blind β d p (off p hp),sub_zero]
    have h : 1^2 ≤ (scale β * d.y^2)^2 := pow_le_pow_left₀ zero_le_one cal.1 _
    linarith only [mul_le_mul_of_nonneg_left h (sq_nonneg (a p))]
  have u := sum_le_sum t
  rw [← mul_sum,← mul_sum] at u
  have z := sum_le_sum_of_subset_of_nonneg (f := fun p => test μ (probe β d p) f ^ 2)
    (subset_univ D) (fun _ _ _ => sq_nonneg _)
  have e : 0 ≤ test μ f f := (Wave.square μ).pos f
  have k := (z.trans (bessel β d hn f)).trans (mul_le_mul_of_nonneg_right cal.2 e)
  change _ ≤ 19200*scale β ^ 2 * test μ f f
  linarith only [u.trans (mul_le_mul_of_nonneg_left k (sq_nonneg (scale β)))]

theorem coercive (hn : 2 ≤ N) (a : Face N → ℝ) (b : ℝ) :
    ∑ p, a p ^ 2 ≤ penalty β *
      ∫ U, ((∑ p, a p * energy G U p) - b)^2 ∂law G N β := by
  have e := regression β hn a (ContinuousMap.const _ b) univ (fun _ _ _ _ _ => rfl)
  change _ ≤ penalty β * ∫ U, (source a U - b) *
    (source a U - b) ∂law G N β at e
  simpa only [apply_source,sq] using e

#print axioms calibrated
#print axioms read_source
#print axioms regression
#print axioms coercive
end ObliqueWilson.Response
