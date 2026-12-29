import FaceRay

/-!
A moving integer direction for the same four plaquette mark.
A sign bounds the V energy mean up to a fixed additive error in tE.
Unbounded positive signs at one calibration force a spectral edge.
-/
noncomputable section
open Filter Topology MeasureTheory Real StressCharge FaceRay
namespace FaceEdge

def pair (u : Shell) (j : ℝ) := u.pair (2*j/(j^2+3)) ((j^2+1)/(j^2+3))

theorem direction (j : ℝ) :
    (5*j+5)^2+(5*j-5)^2+6^2+8^2 = 50*(j^2+3) ∧
    ((5*j+5)^2-(5*j-5)^2)/(50*(j^2+3)) = 2*j/(j^2+3) ∧
    ((5*j+5)^2+(5*j-5)^2)/(50*(j^2+3)) = (j^2+1)/(j^2+3) := by
  refine ⟨by ring, ?_, ?_⟩ <;> field_simp <;> ring

theorem identity (u : Shell) (j : ℝ) :
    (j^2+3)^2 * pair u j =
    j^2 * (4*u.P + 2*u.Z) + 6*u.Z - (j^4+3)*u.V := by
  unfold pair Shell.pair
  field_simp
  ring

theorem costs (u : Shell) :
    0 ≤ u.D - (4*u.P+2*u.Z) ∧ u.D - (4*u.P+2*u.Z) ≤ 4*u.V ∧
    3*u.Z ≤ u.D := by
  obtain ⟨a,b,c,d,e,f⟩ := u.pos
  unfold Shell.P Shell.Z Shell.D Shell.V
  constructor
  · linarith
  constructor <;> linarith

theorem sides (u : Shell) (j : ℝ) :
    j^2 * (u.D - 4*u.V) - (j^4+3)*u.V ≤ (j^2+3)^2 * pair u j ∧
    (j^2+3)^2 * pair u j ≤ (j^2+2)*u.D - (j^4+3)*u.V := by
  rw [identity]
  obtain ⟨a,b,c⟩ := costs u
  constructor
  · linarith only [mul_le_mul_of_nonneg_left b (sq_nonneg j), u.bounds.2.1]
  · linarith only [mul_nonneg (sq_nonneg j) a, c]

theorem lower (u : Shell) (j : ℝ) (sign : 0 ≤ pair u j) :
    (j^2-2)*u.V ≤ u.D := by
  apply le_of_mul_le_mul_left _ (show 0 < j^2+2 by positivity)
  linarith only [(sides u j).2, mul_nonneg (sq_nonneg (j^2+3)) sign, u.bounds.1]

theorem upper (u : Shell) {j : ℝ} (hj : 2 ≤ j) (big : (j^2+5)*u.V < u.D) :
    0 < pair u j := by
  have a : 0 < j^2 := by nlinarith
  have b : 0 ≤ (j^2-3)*u.V := mul_nonneg (by nlinarith) u.bounds.1
  apply pos_of_mul_pos_right _ (sq_nonneg (j^2+3))
  linarith only [mul_lt_mul_of_pos_left big a, b, (sides u j).1]

/-- c is the candidate lower energy. In physical units multiply the
integer direction by j/(sqrt 50 * c). -/
def radius (c : ℝ) (j : ℕ) := (j:ℝ) * sqrt ((j:ℝ)^2+3) / c

variable {c : ℝ}

theorem window (hc : 0 < c) (j : ℕ) :
    (j:ℝ)^2 ≤ c * radius c j ∧ c * radius c j ≤ (j:ℝ)^2+2 := by
  have a := sq_sqrt (by positivity : 0 ≤ (j:ℝ)^2+3)
  have b : (j:ℝ) ≤ sqrt ((j:ℝ)^2+3) := by nlinarith [sqrt_nonneg ((j:ℝ)^2+3)]
  unfold radius
  rw [mul_div_cancel₀ _ hc.ne']
  constructor
  · nlinarith [mul_le_mul_of_nonneg_left b (Nat.cast_nonneg j : (0:ℝ) ≤ j)]
  · nlinarith [sq_nonneg (sqrt ((j:ℝ)^2+3) - j)]

theorem large (hc : 0 < c) (b : ℝ) : ∀ᶠ j in atTop, b < radius c j := by
  obtain ⟨n,hn⟩ := exists_nat_gt (c*b)
  filter_upwards [eventually_ge_atTop (n+1)] with j hj
  have e : (n:ℝ)+1 ≤ j := by exact_mod_cast hj
  apply lt_of_mul_lt_mul_left _ hc.le
  exact lt_of_lt_of_le (by nlinarith) (window hc j).1

variable {α : Type*} [MeasurableSpace α] (p : Data α)

def Edge (c : ℝ) : Prop := ∀ᵐ z ∂p.law.μ, c ≤ p.law.E z

theorem floor_mean {m t : ℝ} (edge : Edge p m) (ht : 0 < t) :
    (m*t)*(p.u t).V ≤ (p.u t).D := by
  rw [p.heat t ht, p.derivative t ht, mul_comm m, mul_assoc]
  apply mul_le_mul_of_nonneg_left _ ht.le
  unfold CurlRay.heat CurlRay.moment
  rw [exp_log ht, ← integral_const_mul]
  refine integral_mono_ae ((p.law.finite _ ht).const_mul m) (p.law.first _ ht) ?_
  filter_upwards [edge] with z hz
  exact mul_le_mul_of_nonneg_right hz (exp_pos _).le

theorem budget {t : ℝ} (ht : 1 < t) (d : (c*t-4)*(p.u t).V ≤ (p.u t).D) :
    exp ((t-1)*c) * (p.u t).V ≤ exp 4 * (p.u 1).V := by
  have pos : 0 < t := by linarith
  rw [p.derivative _ pos] at d
  have b := support (a := (t-1)*c-4) p one_pos pos
  have g : ((t-1)*c-4)*(p.u t).V ≤ (t-1)*CurlRay.moment p.law (log t) := by
    apply le_of_mul_le_mul_left _ pos
    linarith only [mul_le_mul_of_nonneg_left d (sub_nonneg.mpr ht.le), (p.u t).bounds.1]
  rw [show (t-1)*c = 4+((t-1)*c-4) by ring, exp_add, mul_assoc]
  refine mul_le_mul_of_nonneg_left (le_trans ?_ b) (exp_pos _).le
  apply mul_le_mul_of_nonneg_left _ (exp_pos _).le
  linarith only [g]

/-- Positive part of the spectral deficit, with one unit of heat. -/
def deficit (c : ℝ) (z : α) := max
  (c * exp (-1 * p.law.E z) - p.law.E z * exp (-1 * p.law.E z)) 0

theorem finite (c : ℝ) : Integrable (deficit p c) p.law.μ :=
  (((p.law.finite 1 one_pos).const_mul c).sub (p.law.first 1 one_pos)).pos_part

theorem restrict {t : ℝ} (ht : 1 < t) :
    (t-1) * (∫ z, deficit p c z ∂p.law.μ) ≤ exp ((t-1)*c) * (p.u t).V := by
  have pos : 0 < t := by linarith
  rw [p.heat t pos, CurlRay.heat, exp_log pos, ← integral_const_mul, ← integral_const_mul]
  apply integral_mono ((finite p c).const_mul _) ((p.law.finite t pos).const_mul _)
  intro z
  dsimp only [deficit]
  rw [mul_max_of_nonneg _ _ (sub_nonneg.mpr ht.le), mul_zero]
  apply max_le _ (by positivity)
  calc
    _ = ((t-1)*(c-p.law.E z)) * exp (-1*p.law.E z) := by ring
    _ ≤ exp ((t-1)*(c-p.law.E z)) * exp (-1*p.law.E z) :=
      mul_le_mul_of_nonneg_right (by linarith [add_one_le_exp ((t-1)*(c-p.law.E z))])
        (exp_pos _).le
    _ = _ := by rw [← exp_add, ← exp_add]; congr 1; ring

def reading (c : ℝ) (j : ℕ) := pair (p.u (radius c j)) j

theorem exclude (hc : 0 < c) (hits : ∃ᶠ j in atTop, 0 ≤ reading p c j) :
    Edge p c := by
  let a := ∫ z, deficit p c z ∂p.law.μ
  have nn : 0 ≤ᵐ[p.law.μ] deficit p c := ae_of_all _ fun _ => le_max_right _ _
  have zero : a = 0 := by
    apply le_antisymm _ (integral_nonneg_of_ae nn)
    by_contra! ap
    let B := exp 4 * (p.u 1).V
    obtain ⟨j,hj,ht,hb⟩ := (hits.and_eventually
      ((large hc 1).and (large hc (1+B/a)))).exists
    have d : (c*radius c j-4)*(p.u (radius c j)).V ≤ (p.u (radius c j)).D := by
      apply le_trans _ (lower _ j hj)
      exact mul_le_mul_of_nonneg_right (by linarith [(window hc j).2]) (p.u _).bounds.1
    have l : (radius c j-1)*a ≤ B := (restrict p ht).trans (budget p ht d)
    exact (not_lt.mpr l) ((div_lt_iff₀ ap).mp (by linarith only [hb]))
  have eq := (integral_eq_zero_iff_of_nonneg_ae nn (finite p c)).mp zero
  filter_upwards [eq] with z hz
  change max _ 0 = (0:ℝ) at hz
  have h := le_trans (le_max_left _ _) hz.le
  exact le_of_mul_le_mul_right (sub_nonpos.mp h) (exp_pos _)

theorem positive (hc : 0 < c) {m : ℝ} (mc : c < m) (edge : Edge p m)
    (nz : ∀ t, 0 < t → 0 < (p.u t).V) :
    ∀ᶠ j in atTop, 0 < reading p c j := by
  filter_upwards [large hc 0, large hc (5/(m-c)), eventually_ge_atTop 2] with j hj ht h
  apply upper _ (by exact_mod_cast h : (2:ℝ) ≤ j)
  refine lt_of_lt_of_le (mul_lt_mul_of_pos_right ?_ (nz _ hj)) (floor_mean p edge hj)
  linarith only [(window hc j).1, (div_lt_iff₀ (sub_pos.mpr mc)).mp ht]

#print axioms sides
#print axioms window
#print axioms budget
#print axioms restrict
#print axioms exclude
#print axioms positive
end FaceEdge
