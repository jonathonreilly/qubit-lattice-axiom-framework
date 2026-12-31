import WilsonShearLocalError

/-! Long time decay can be tested on a countable set with only
one accumulation time. No interchange of the order of the grid
and the order of lattice refinement is required. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear

variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p) (P : Shape)

def error (p : FaceRay.Data α) (j : ℕ) := exp (-(1/2*R j)) * (p.u (1/2)).V

theorem bracket (j : ℕ) :
    signal K P (R (j+2)) ≤ value K P j + error p j ∧
    value K P j ≤ signal K P (R j) + error p j := by
  have a : (∫ z, cost j (p.law.E z) ∂p.law.μ) = error p j := by
    rw [error,p.heat _ (by norm_num),CurlRay.heat,Real.exp_log (by norm_num : (0:ℝ)<1/2)]
    exact integral_const_mul _ _
  have e : Integrable (fun z => cost j (p.law.E z)) p.law.μ :=
    (p.law.finite (1/2) (by norm_num)).const_mul _
  have q (z : α) := compare j (p.law.positive z) (sq_nonneg (amplitude K P z))
    (show amplitude K P z ^ 2 ≤ 1 by nlinarith [abs_le.mp (amp_le K P z)])
  have i := allowed K P j
  have m := (visible K P (R_pos j)).1
  have n := (visible K P (R_pos (j+2))).1
  rw [integral,← a,signal,signal,← integral_add i e,← integral_add m e]
  exact ⟨integral_mono n (i.add e) fun z => (q z).1,
    integral_mono i (m.add e) fun z => (q z).2⟩

def Faint : Prop := ∀ ε : ℝ, 0 < ε → ∀ᶠ j in atTop, R j ^ 8 * value K P j ≤ ε

theorem equivalent : Faint K P ↔ Fades K P := by
  have t := transient (by norm_num : (0:ℝ)<1/2) (p.u (1/2)).V
  have e (x : ℝ) (h : 0 < x) : ∀ᶠ j in atTop, R j ^ 8 * error p j ≤ x :=
    (t.eventually (gt_mem_nhds h)).mono fun _ a => a.le
  constructor
  · intro h ε he
    obtain ⟨m,hm⟩ := eventually_atTop.1 ((h (ε/(2*4^8)) (by positivity)).and
      (e (ε/(2*4^8)) (by positivity)))
    filter_upwards [eventually_ge_atTop (m+2)] with k hk
    obtain ⟨j,hj,rfl⟩ : ∃ j, m ≤ j ∧ k = j+2 := ⟨k-2,by omega,by omega⟩
    have b := mul_le_mul_of_nonneg_left (bracket K P j).1
      (show 0 ≤ (R j)^8 by positivity)
    rw [show R (j+2) = 4*R j by unfold R; rw [pow_add]; ring] at b ⊢
    linarith only [b,(hm j hj).1,(hm j hj).2]
  · intro h ε he
    filter_upwards [h (ε/2) (by positivity),e (ε/2) (by positivity)] with j a b
    linarith only [a,b,mul_le_mul_of_nonneg_left (bracket K P j).2
      (show 0 ≤ (R j)^8 by positivity)]

#print axioms bracket
#print axioms equivalent
end ObliqueWilson.Time.Shear.Probe.LocalTime
