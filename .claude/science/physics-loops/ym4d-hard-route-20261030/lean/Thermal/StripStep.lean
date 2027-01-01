import Thermal.StripWeights

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box} {β q : ℝ}

/-- A transfer in temporal gauge, omitting both outer magnetic factors. -/
def stepLog (β : ℝ) (f : C(Slice R × Slice R,ℝ)) : C(Slice R × Slice R,ℝ) :=
  ⟨fun z => middleAverage (stripLog β f) (z.1,1,z.2),by fun_prop⟩

theorem step_control (hb : 0 ≤ β) (hq : 0 ≤ q)
    (h : (β*q+12*β)*q + β ≤ q) {t : ℕ} {f : C(Slice R × Slice R,ℝ)}
    (hf : rowControl f (β*q) (β*q^t)) :
    rowControl (stepLog β f) (β*q) (β*q^(t+1)) := by
  obtain ⟨hr,c,hc,hs,he⟩ := hf
  let D := stripCost β (β*q^t) c
  let u : StripIndex R → ℝ := stripWeight q 1 0
  let v : StripIndex R → ℝ := stripWeight (q^(t+1)) 0 1
  have hu : ∀ i, 0 ≤ u i := by rintro (i|i|_) <;> simp [u,stripWeight,hq]
  have hv : ∀ i, 0 ≤ v i := by
    rintro (i|i|_) <;> simp [v,stripWeight,pow_nonneg hq]
  have hu₁ : ∀ k ∈ middleList R, rowSum D u k ≤ u k :=
    middle_valid hb hq hs (by simpa using h)
  have hv₁ : ∀ k ∈ middleList R, rowSum D v k ≤ v k := by
    apply middle_valid hb (pow_nonneg hq _) hs
    rw [pow_succ]
    linarith only [mul_le_mul_of_nonneg_right h (pow_nonneg hq t)]
  have hm := strip_mixed hb he hr
  obtain ⟨e,hp,hm',hu',hv'⟩ := collapse_bounds (sliceHaar R) (strip_pos hb
    (mul_nonneg hb (pow_nonneg hq t)) hc) hm hu hv
    (show budget D u (rowSum D u) from fun _ => le_rfl)
    (show budget D v (rowSum D v) from fun _ => le_rfl)
    (s := middleList R) (fun k hk => ⟨hu₁ k hk,hv₁ k hk⟩)
  constructor
  · intro i g x y w
    let a : StripIndex R := .inr (.inl i)
    let b : StripIndex R := .inr (.inr ())
    have hh : e a b ≤ β*q^(t+1) := by
      exact ((strip_visible (b := 0) (pow_nonneg hq (t+1)) hp a).2.trans (hv' a)).trans_eq
        (strip_end ..)
    have hh' := hm' a b (by simp [a,b]) g (y*x⁻¹) (y,1,w)
    change stepLog β f ((y*x⁻¹)⁻¹*y,turn i g w) - stepLog β f ((y*x⁻¹)⁻¹*y,w) -
      (stepLog β f (y,turn i g w) - stepLog β f (y,w)) ≤ 4*e a b at hh'
    rw [show (y*x⁻¹)⁻¹*y = x by simp [mul_assoc]] at hh'
    exact hh'.trans (mul_le_mul_of_nonneg_left hh (by norm_num))
  refine ⟨fun i j => e (.inr (.inl i)) (.inr (.inl j)),fun i j => hp ..,?_,?_⟩
  · intro i
    have hh := ((strip_visible (b := 1) hq hp (.inr (.inl i))).1.trans
      (hu' _)).trans_eq (strip_end β q 1 0 (β*q^t) c i)
    rwa [mul_one] at hh
  · intro i j hij g l x w
    exact hm' (.inr (.inl i)) (.inr (.inl j)) (by simpa using hij) g l (x,1,w)

def slabLog (β : ℝ) (R : Box) : ℕ → C(Slice R × Slice R,ℝ)
  | 0 => electricLog β R
  | t+1 => stepLog β (slabLog β R t)

theorem slab_control (hb : 0 ≤ β) (hq : 0 ≤ q) (h : (β*q+12*β)*q + β ≤ q)
    (R : Box) (t : ℕ) : rowControl (slabLog β R t) (β*q) (β*q^t) := by
  induction t with
  | zero =>
    rw [slabLog,pow_zero,mul_one]
    exact ⟨electric_through hb R,fun _ _ => 0,fun _ _ => le_rfl,
      fun i => by simpa using mul_nonneg hb hq,electric_horiz β R⟩
  | succ t ih => exact step_control hb hq h ih

#print axioms step_control
#print axioms slab_control
end
end GapChain.Thermal
