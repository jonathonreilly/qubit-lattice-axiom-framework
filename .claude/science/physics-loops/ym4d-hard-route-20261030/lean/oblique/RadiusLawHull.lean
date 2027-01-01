import RadiusLawCompact

/-! Extreme-point reduction for normalized, bounded positive Hankel kernels. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law

theorem convex_family : Convex ℝ family := by
  rintro f ⟨p,k⟩ g ⟨q,l⟩ a b ha hb h
  refine ⟨?_,by simp only [Pi.add_apply,Pi.smul_apply,smul_eq_mul,k,l,mul_one,h]⟩
  constructor
  · intro x
    simp only [Pi.add_apply,Pi.smul_apply,smul_eq_mul]
    exact ⟨add_nonneg (mul_nonneg ha (p.range x).1) (mul_nonneg hb (q.range x).1),
      (add_le_add (mul_le_of_le_one_right ha (p.range x).2)
        (mul_le_of_le_one_right hb (q.range x).2)).trans h.le⟩
  · intro x d
    simp [p.neg x d,q.neg x d]
  intro ι inst c s hs t ht
  have u : form c (a • f + b • g) s t = form c (a • f) s t + form c (b • g) s t := by
    simp only [form,Pi.add_apply,mul_add,sum_add_distrib]
  rw [u,form_smul,form_smul]
  exact add_nonneg (mul_nonneg ha (p.gram _ c s hs _ ht))
    (mul_nonneg hb (q.gram _ c s hs _ ht))

theorem contains_family {S : Set (ℝ → ℝ)} (h : IsClosed S) (c : Convex ℝ S)
    (e : ∀ f ∈ family.extremePoints ℝ, f ∈ S) : family ⊆ S := by
  have a := closure_minimal (convexHull_min (show family.extremePoints ℝ ⊆ S from
    fun f p => e f p) c) h
  rwa [closure_convexHull_extremePoints compact_family convex_family] at a

#print axioms convex_family
#print axioms contains_family
end ObliqueWilson.Time.Staple.Radius.Channel.Law
