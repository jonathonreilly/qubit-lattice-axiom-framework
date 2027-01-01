import RadiusLawUnit

/-! Splitting a normalized extreme kernel into a translate and a difference forces the semigroup identity. -/
noncomputable section
open MeasureTheory Finset Filter Topology
namespace ObliqueWilson.Time.Staple.Radius.Channel.Law

variable {f : ℝ → ℝ} (p : f ∈ family.extremePoints ℝ)
include p

theorem mult {x h : ℝ} (b : 0 ≤ x) (a : 0 ≤ h) : f (x+h) = f x * f h := by
  obtain ⟨⟨q,r⟩,e⟩ := mem_extremePoints.mp p
  have u := translate q a
  have v := complement q a
  have i : roll h f 0 = f h := by rw [roll_at le_rfl,zero_add]
  have j : (f-roll h f) 0 = 1-f h := by rw [Pi.sub_apply,i,r]
  rw [← roll_at (h:=h) (f:=f) b]
  rcases (q.range h).1.eq_or_lt with z|z
  · rw [vanish u (i.trans z.symm),← z,mul_zero]
  rcases (q.range h).2.eq_or_lt with w|w
  · have k := vanish v (j.trans (sub_eq_zero.mpr w.symm)) x
    rw [Pi.sub_apply] at k
    rw [w,mul_one]
    exact (sub_eq_zero.mp k).symm
  have k : 0 < roll h f 0 := i.symm ▸ z
  have l : 0 < (f-roll h f) 0 := by rw [j]; exact sub_pos.mpr w
  have d := e _ (divide u k) _ (divide v l)
    ⟨_,_,k,l,by rw [i,j]; ring,by
      rw [smul_smul,smul_smul,mul_inv_cancel₀ k.ne',mul_inv_cancel₀ l.ne',one_smul,one_smul]
      abel⟩
  have g := congrFun d.1 x
  rw [Pi.smul_apply,smul_eq_mul,i,← div_eq_inv_mul] at g
  exact (div_eq_iff z.ne').mp g

#print axioms mult
end ObliqueWilson.Time.Staple.Radius.Channel.Law
