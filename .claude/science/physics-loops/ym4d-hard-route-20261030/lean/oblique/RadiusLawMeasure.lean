import RadiusLawMixture

/-! Every bounded positive Hankel kernel has a probability representation after filling out its value at zero. Extra mass sits at base zero. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law

theorem point (x : Base) : (fun t => kernel t x) ∈ Set.range moments := by
  refine ⟨⟨Measure.dirac x,inferInstance⟩,?_⟩
  funext t
  exact integral_dirac _ _

theorem represented : family ⊆ Set.range moments := by
  apply contains_family closed_moments convex_moments
  intro f p
  have h := (mem_extremePoints.mp p).1.1
  let x : Base := ⟨f 1,h.range _⟩
  have e : f = fun t => kernel t x := by
    funext t
    rcases lt_or_ge t 0 with a|a
    · rw [h.neg _ a,kernel,dif_neg a.not_ge]
      rfl
    rw [kernel_at a]
    exact character p a
  rw [e]
  exact point x

def fill (f : ℝ → ℝ) (x : ℝ) := if x = 0 then 1 else f x

theorem instant (x : ℝ) : kernel x (0 : Base) = if x = 0 then 1 else 0 := by
  rcases lt_trichotomy x 0 with a|a|a
  · rw [kernel,dif_neg a.not_ge,if_neg a.ne]
    rfl
  · subst x
    rw [kernel_at le_rfl,Real.rpow_zero,if_pos rfl]
  rw [kernel_at a.le,if_neg a.ne']
  exact Real.zero_rpow a.ne'

theorem fill_good {f : ℝ → ℝ} (p : Good f) : fill f ∈ Set.range moments := by
  have z := point (0:Base)
  rcases (p.range 0).1.eq_or_lt with d|d
  · have e : fill f = fun t => kernel t (0:Base) := by
      funext t
      rw [instant,fill,vanish p d.symm]
    exact e.symm ▸ z
  have r := convex_moments (represented (divide p d)) z d.le
    (sub_nonneg.mpr (p.range 0).2) (by ring)
  have e : f 0 • ((f 0)⁻¹ • f) + (1-f 0) • (fun t => kernel t (0:Base)) = fill f := by
    rw [smul_smul,mul_inv_cancel₀ d.ne',one_smul]
    funext t
    rw [Pi.add_apply,Pi.smul_apply,smul_eq_mul,instant,fill]
    split
    · subst t
      ring
    ring
  exact e ▸ r

#print axioms point
#print axioms represented
#print axioms instant
#print axioms fill_good
end ObliqueWilson.Time.Staple.Radius.Channel.Law
