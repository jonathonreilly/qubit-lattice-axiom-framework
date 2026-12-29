import WilsonGauge

/-!
An SU(2) link move with a prescribed chord length. Evaluation of
the normalized real trace on four signed frames gives the four
real coordinates of a unit vector after multiplying by β.
-/
noncomputable section
open YangMills.Wilson Matrix Finset
namespace ObliqueWilson.Overlap
open Fold

structure Frame (G : GaugeModel) (β : ℝ) where
  R : G.Carrier
  H : Fin 4 → Bool → G.Carrier
  one : H 0 true = 1
  chord : ∀ t, ∃ u : Fin 4 → ℝ, ∑ j, (u j)^2 = 1 ∧ ∀ j s,
    β * (G.normalizedRealTrace (H j s * (R * t)) - G.normalizedRealTrace (H j s * t)) =
      if s then u j else -u j

theorem Frame.small {G : GaugeModel} {β : ℝ} (w : Frame G β) (t : G.Carrier) :
    |β * (G.normalizedRealTrace (w.R * t) - G.normalizedRealTrace t)| ≤ 1 := by
  obtain ⟨u,h,eq⟩ := w.chord t
  have e := eq 0 true
  simp only [w.one,one_mul,↓reduceIte] at e
  rw [e,abs_le]
  have a : (u 0)^2 ≤ 1 :=
    (single_le_sum (f := fun i => (u i)^2) (fun _ _ => sq_nonneg _) (mem_univ 0)).trans_eq h
  constructor <;> nlinarith only [a]

namespace Two
abbrev SU := Matrix.specialUnitaryGroup (Fin 2) ℂ

theorem reTrace (t : SU) : selectedGauge.normalizedRealTrace t = (t.val 0 0).re := by
  have l : star t.val * t.val = 1 := t.property.1.1
  have d : t.val.det = 1 := t.property.2
  have a := mul_adjugate t.val
  rw [d,one_smul] at a
  have e : star t.val = adjugate t.val := by
    calc
      _ = star t.val * (t.val * adjugate t.val) := by rw [a,mul_one]
      _ = _ := by rw [← mul_assoc,l,one_mul]
  have p := congrArg (fun M : Matrix (Fin 2) (Fin 2) ℂ => (M 0 0).re) e
  simp [adjugate_fin_two] at p
  change t.val.trace.re / (↑(2:ℕ) : ℝ) = _
  rw [Matrix.trace_fin_two,Complex.add_re,← p]
  push_cast
  ring

theorem unit (t : SU) : (t.val 0 0).re^2 + (t.val 0 0).im^2 +
    (t.val 1 0).re^2 + (t.val 1 0).im^2 = 1 := by
  have l : star t.val * t.val = 1 := t.property.1.1
  have p := congrArg (fun M : Matrix (Fin 2) (Fin 2) ℂ => (M 0 0).re) l
  simp [star_eq_conjTranspose,Matrix.mul_apply,Fin.sum_univ_two,Complex.mul_re] at p
  linarith only [p]

def make (a b : ℂ) (h : a.re^2 + a.im^2 + b.re^2 + b.im^2 = 1) : SU := by
  refine ⟨!![a,b; -star b,star a], mem_specialUnitaryGroup_iff.mpr ⟨?_,?_⟩⟩
  · apply mem_unitaryGroup_iff.mpr
    ext i j; fin_cases i <;> fin_cases j <;> apply Complex.ext <;>
      simp [Matrix.mul_apply,star_eq_conjTranspose,Fin.sum_univ_two,Complex.mul_re,Complex.mul_im] <;>
      linarith only [h]
  · rw [det_fin_two_of]
    apply Complex.ext <;> simp [Complex.mul_re,Complex.mul_im] <;> linarith only [h]

def axes (j : Fin 4) (s : Bool) : SU :=
  if s then
    ![make 1 0 (by simp),make Complex.I 0 (by simp),make 0 1 (by simp),make 0 Complex.I (by simp)] j
  else
    ![make (-1) 0 (by simp),make (-Complex.I) 0 (by simp),
      make 0 (-1) (by simp),make 0 (-Complex.I) (by simp)] j

def coord (t : SU) : Fin 4 → ℝ :=
  ![(t.val 0 0).re,-(t.val 0 0).im,(t.val 1 0).re,-(t.val 1 0).im]

theorem evaluate (t : SU) (j : Fin 4) (s : Bool) :
    selectedGauge.normalizedRealTrace (axes j s * t) =
      if s then coord t j else -coord t j := by
  rw [reTrace]
  change (((axes j s).val * t.val) 0 0).re = _
  cases s <;> fin_cases j <;>
    simp [axes,make,Matrix.mul_apply,Fin.sum_univ_two,coord,Complex.mul_re]

def rotate (x y : ℝ) (h : x^2 + y^2 = 1) := make x y (by simpa using h)

theorem length (x y β : ℝ) (h : x^2+y^2 = 1) (e : β^2*((x-1)^2+y^2) = 1)
    (t : SU) :
    ∑ j, (β * (coord (rotate x y h * t) j - coord t j))^2 = 1 := by
  rw [Fin.sum_univ_four]
  simp [coord,rotate,make,Matrix.mul_apply,Fin.sum_univ_two,Complex.mul_re,Complex.mul_im]
  convert! congrArg₂ (· * ·) e (unit t) using 1 <;> ring

theorem frame (β : ℝ) (hβ : 1 ≤ β) : Nonempty (Frame selectedGauge β) := by
  let x := 1 - 1/(2*β^2)
  let y := Real.sqrt (1-x^2)
  have p : 0 < β := by linarith
  have a : 0 ≤ x := sub_nonneg.mpr ((div_le_iff₀ (by positivity)).mpr (by nlinarith))
  have b : x ≤ 1 := sub_le_self _ (by positivity)
  have c : x^2+y^2 = 1 := by
    rw [show y^2 = 1-x^2 from Real.sq_sqrt (by nlinarith)]
    ring
  have e : β^2*((x-1)^2+y^2) = 1 := by
    have t : 2*β^2*(1-x) = 1 := by unfold x; field_simp; ring
    linear_combination β^2 * c + t
  refine ⟨⟨rotate x y c,axes,?_,?_⟩⟩
  · apply Subtype.ext
    change (axes 0 true).val = (1 : Matrix (Fin 2) (Fin 2) ℂ)
    ext i j; fin_cases i <;> fin_cases j <;> simp [axes,make]
  · intro raw
    let t : SU := raw
    refine ⟨_,length x y β c e t,?_⟩
    intro j s
    change β * (selectedGauge.normalizedRealTrace (axes j s * (rotate x y c * t)) -
      selectedGauge.normalizedRealTrace (axes j s * t)) = _
    rw [evaluate,evaluate]
    cases s <;> simp
    ring
end Two

#print axioms Frame.small
#print axioms Two.reTrace
#print axioms Two.length
#print axioms Two.frame
end ObliqueWilson.Overlap
