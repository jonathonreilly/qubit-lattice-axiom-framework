import CurlRay
import StressCharge

/-!
The same real traceless diagonal at the ends of a ray with four
nonzero coordinates. The physical inputs are the stress shell table,
the radial integration by parts and the identification of the V measure.
-/
noncomputable section
open Real MeasureTheory StressCharge
namespace FaceRay

/-- Columns 0 and 2 of (32), integrated with heat. In each column
a,b,c stand for the integrals of q², s q and s² respectively. -/
structure Shell where
  a : ℝ
  b : ℝ
  c : ℝ
  A : ℝ
  B : ℝ
  C : ℝ
  pos : 0 ≤ a ∧ 0 ≤ b ∧ 0 ≤ c ∧ 0 ≤ A ∧ 0 ≤ B ∧ 0 ≤ C

namespace Shell
variable (u : Shell)

def V := 4*(u.a+u.b)/3 + (8*u.A+20*u.B)/9
def P := u.c + 8*u.b/3 + 28*u.a/15 + 2*u.C/3 + 4*u.B/9 + 56*u.A/45
def Z := 4*u.a/15 + 2*u.C + 4*u.B/3 + 8*u.A/45
def H := 5*u.C + 20*u.B/3

/-- Apply (33) to the two columns of V. -/
def D := 4*((6*u.a+5*u.b)+(4*u.b+3*u.c))/3 +
  (8*(6*u.A+5*u.B)+20*(4*u.B+3*u.C))/9

theorem radial : u.D = u.V + 4*u.P - 3*u.Z + 2*u.H := by
  unfold D V P Z H
  ring

theorem bounds : 0 ≤ u.V ∧ 0 ≤ u.Z ∧ 0 ≤ u.H ∧ u.H ≤ u.D := by
  obtain ⟨a,b,c,d,e,f⟩ := u.pos
  unfold V Z H D
  refine ⟨by positivity, by positivity, by positivity, ?_⟩
  linarith

/-- Normal component x of the traceless test, w the squared norm
of its action on the normal. Frobenius square of the test is two. -/
def pair (x w : ℝ) :=
  x^2*(u.P-u.Z/3) - (w-x^2)*u.V +
    (2-2*w+2*x^2/3)*u.Z/2

def ray (k : ℝ) := u.pair (2*k/(k^2+2)) ((k^2+1)/(k^2+2))

theorem direction (k : ℝ) :
    (k+1)^2+(k-1)^2+1+1 = 2*(k^2+2) ∧
    ((k+1)^2-(k-1)^2)/(2*(k^2+2)) = 2*k/(k^2+2) ∧
    ((k+1)^2+(k-1)^2)/(2*(k^2+2)) = (k^2+1)/(k^2+2) := by
  refine ⟨by ring, ?_, ?_⟩ <;> field_simp <;> ring

theorem identity (k : ℝ) :
    (k^2+2)^2*u.ray k =
    k^2*u.D - (k^4+2)*u.V + (4*k^2+2)*u.Z - 2*k^2*u.H := by
  rw [radial]
  unfold ray pair
  field_simp
  ring

theorem cost : 5*u.Z ≤ u.V + 2*u.H := by
  obtain ⟨a,b,c,d,e,f⟩ := u.pos
  unfold Z V H
  linarith

theorem slope (k : ℝ) (hk : 2 ≤ k) (sign : 0 ≤ u.ray k) :
    (k^2-1)*u.V ≤ u.D := by
  obtain ⟨v,z,h,_⟩ := u.bounds
  have good := mul_nonneg (sq_nonneg (k^2+2)) sign
  rw [identity] at good
  apply le_of_mul_le_mul_left _ (show 0 < k^2 by nlinarith)
  have coeff : 0 ≤ k^2-2 := by nlinarith
  linarith only [good, v, mul_nonneg coeff z,
    mul_le_mul_of_nonneg_left u.cost (sq_nonneg k)]

theorem six : 722*u.ray 6 = 72*u.P + 19*u.Z - 631*u.V := by
  unfold ray pair
  ring
end Shell

/-- No hypothesis about renormalisation or the vacuum energy of
individual plaquette orientations enters this polynomial identity. -/
theorem faces (p01 p02 p03 p12 p13 p23 : ℝ) :
    (1-1)*p01+(1+0)*p02+(1+0)*p03+(-1+0)*p12+(-1+0)*p13+(0+0)*p23 =
    p02+p03-p12-p13 := by ring

variable {α : Type*} [MeasurableSpace α]

/-- Only V and its first moment are related to the spectral law here.
The other entries are used in the sign and the final curl reading. -/
structure Data (α : Type*) [MeasurableSpace α] where
  law : CurlRay.Spectrum α
  u : ℝ → Shell
  heat : ∀ t : ℝ, 0 < t → (u t).V = CurlRay.heat law (log t)
  derivative : ∀ t : ℝ, 0 < t → (u t).D = t * CurlRay.moment law (log t)

variable (p : Data α)

theorem support {x y a : ℝ} (hx : 0 < x) (hy : 0 < y) :
    exp a * ((y-x) * CurlRay.moment p.law (log y) + (1-a)*(p.u y).V) ≤ (p.u x).V := by
  rw [p.heat x hx, p.heat y hy]
  simpa only [exp_log hx, exp_log hy] using CurlRay.support p.law (log x) (log y) a

theorem jump {t k : ℝ} (ht : 0 < t) (hk : 2 ≤ k) (good : 0 ≤ (p.u (2*t)).ray k) :
    exp ((k^2-1)/2) * (p.u (2*t)).V ≤ (p.u t).V := by
  have slope := (p.u (2*t)).slope k hk good
  rw [p.derivative _ (by positivity)] at slope
  refine le_trans ?_ (support (a := (k^2-1)/2) p ht (by positivity : 0 < 2*t))
  apply mul_le_mul_of_nonneg_left _ (exp_pos _).le
  linarith only [slope]

def time (j : ℕ) := sqrt 76 * R j

theorem time_pos (j : ℕ) : 0 < time j := mul_pos (by positivity) (R_pos j)

/-- Price the curl at 16*R using only the V heat at sqrt(76)*R. -/
theorem later (j : ℕ) :
    R (j+4)^8 * (p.u (R (j+4))).H ≤
      4 * 16^8 * (R j ^ 8 * (p.u (time j)).V) := by
  have h := R_pos j
  have r := R_pos (j+4)
  have e : R (j+4) = 16 * R j := by unfold R; rw [pow_add]; ring
  have root : sqrt 76 ≤ 9 := by nlinarith [sq_sqrt (by norm_num : (0:ℝ) ≤ 76)]
  have dst : R (j+4) ≤ 4 * (R (j+4) - time j) := by
    rw [e, time]
    nlinarith [mul_le_mul_of_nonneg_right root h.le]
  have l := support (a := 0) p (time_pos j) r
  rw [exp_zero, one_mul, sub_zero, one_mul] at l
  have b := (p.u (R (j+4))).bounds
  have m : 0 ≤ CurlRay.moment p.law (log (R (j+4))) :=
    integral_nonneg fun z => mul_nonneg (p.law.positive z) (exp_pos _).le
  have d := b.2.2.2
  rw [p.derivative _ r] at d
  have c : (p.u (R (j+4))).H ≤ 4 * (p.u (time j)).V := by
    linarith only [l, b.1, d, mul_le_mul_of_nonneg_right dst m]
  refine (mul_le_mul_of_nonneg_left c (show 0 ≤ R (j+4) ^ 8 by positivity)).trans ?_
  rw [e]
  exact le_of_eq (by ring)

#print axioms Shell.identity
#print axioms Shell.slope
#print axioms jump
#print axioms later
end FaceRay
