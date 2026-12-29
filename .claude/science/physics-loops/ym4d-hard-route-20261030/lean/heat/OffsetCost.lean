import OffsetAngle

/-!
A sharp cancellation at the homogeneous scalar value. The positive
remainder is the full shell curl H, including its s² term.
-/
noncomputable section
open MeasureTheory Real FaceRay FaceEdge
namespace Offset

def F (u : Shell) := 4*u.P+2*u.Z+6*u.V
def W (u : Shell) := 66/7*u.a+10*u.b+44/7*u.A+410/21*u.B
def DW (u : Shell) :=
  66/7*(6*u.a+5*u.b)+10*(4*u.b+3*u.c)+44/7*(6*u.A+5*u.B)+410/21*(4*u.B+3*u.C)
def critical : ℝ := 540/7

theorem cancel (u : Shell) :
    9/2*u.D + 3*F u - critical*u.V + 12/7*u.H = DW u - 8*W u := by
  unfold critical F DW W Shell.V Shell.P Shell.Z Shell.H Shell.D
  ring

theorem positive (u : Shell) : 0 ≤ W u ∧ 0 ≤ DW u ∧ 0 ≤ F u ∧
    6*u.Z+6*u.V ≤ 3*F u ∧ (6+critical)*F u ≤ 24*DW u := by
  obtain ⟨a,b,c,A,B,C⟩ := u.pos
  unfold critical F DW W Shell.V Shell.P Shell.Z
  refine ⟨by positivity,by positivity,by positivity,?_,?_⟩ <;> linarith

theorem bound_pair (u : Shell) {k : ℝ} (hk : 0 < k) :
    k^2*(pair u k+u.V) ≤ F u ∧
    F u - 6*F u/k^2 ≤ k^2*(pair u k+u.V) := by
  obtain ⟨_,_,h,hi,_⟩ := positive u
  have b : (k^2+3)^2 * (pair u k + u.V) = k^2*F u + (6*u.Z + 6*u.V) := by
    rw [mul_add,identity]
    unfold F
    ring
  have l : 0 ≤ 6*u.Z+6*u.V := by linarith only [u.bounds.1,u.bounds.2.1]
  constructor
  · apply le_of_mul_le_mul_left _ (show 0 < (k^2+3)^2 by positivity)
    rw [mul_left_comm, b]
    linarith only [mul_le_mul_of_nonneg_left hi (sq_nonneg k), mul_nonneg (sq_nonneg k) h,h]
  · rw [sub_le_iff_le_add,← sub_le_iff_le_add', le_div_iff₀ (by positivity)]
    apply le_of_mul_le_mul_left _ (show 0 < (k^2+3)^2 by positivity)
    have e := congrArg (fun x => k^4*x) b
    linarith only [e,mul_nonneg (show 0 ≤ k^4 by positivity) l,
      mul_nonneg (sq_nonneg k) h,h]

variable {α : Type*} [MeasurableSpace α] (p : Data α)

/-- Only these two consequences of heat representation for the
additional rows of the table enter the signed sum. -/
structure Channels : Prop where
  mono : ∀ x y, 0 < x → x ≤ y → F (p.u y) ≤ F (p.u x)
  support : ∀ x y, 0 < x → x ≤ y →
    (y-x)*DW (p.u y) ≤ y*(W (p.u x)-W (p.u y))

theorem channels {β γ : Type*} [MeasurableSpace β] [MeasurableSpace γ]
    (f : CurlRay.Spectrum β) (w : CurlRay.Spectrum γ)
    (fheat : ∀ t, 0 < t → F (p.u t) = CurlRay.heat f (log t))
    (wheat : ∀ t, 0 < t → W (p.u t) = CurlRay.heat w (log t))
    (wslope : ∀ t, 0 < t → DW (p.u t) = t * CurlRay.moment w (log t)) :
    Channels p := by
  constructor
  · intro x y hx xy
    rw [fheat x hx,fheat y (hx.trans_le xy)]
    exact CurlRay.decreasing f (log_le_log hx xy)
  · intro x y hx xy
    have hy := hx.trans_le xy
    have h := CurlRay.support w (log x) (log y) 0
    rw [exp_log hx, exp_log hy, exp_zero, one_mul, sub_zero, one_mul] at h
    rw [wslope y hy, wheat y hy, wheat x hx]
    linarith only [mul_le_mul_of_nonneg_left h hy.le]

variable {d j : ℝ}

theorem radial_cost (hd : 0 < d) (hj : 0 < j) :
    j^2*(V p d 1 j - V p d 2 j) ≤ 9/2*(p.u (rad d 1 j)).D := by
  let x := rad d 1 j
  let y := rad d 2 j
  have hx : 0 < x := rad_pos hd _ hj
  have hy : 0 < y := rad_pos hd _ hj
  have b := support p (a := 0) hy hx
  rw [exp_zero,one_mul,sub_zero,one_mul] at b
  have r : j^2*(y-x) ≤ 9/2*x := by
    have u : x^2 = d^2*(j^2+3) := by
      unfold x rad
      rw [mul_pow,sq_sqrt (by positivity),one_pow,mul_one]
    have v : y^2 = d^2*(j^2+12) := by
      unfold y rad
      rw [mul_pow,sq_sqrt (by positivity)]
      ring
    apply le_of_mul_le_mul_left _ hx
    linarith only [mul_nonneg (sq_nonneg j) (sq_nonneg (y-x)),sq_nonneg d,
      congrArg (fun a => j^2*a) u,congrArg (fun a => j^2*a) v,u]
  have s : 0 ≤ CurlRay.moment p.law (log x) :=
    integral_nonneg fun z => mul_nonneg (p.law.positive z) (exp_pos _).le
  unfold V
  rw [p.derivative _ hx]
  linarith only [mul_le_mul_of_nonneg_left b (sq_nonneg j),mul_le_mul_of_nonneg_right r s]

def score (d j : ℝ) :=
  j^2*(corr p d 2 j - corr p d 1 j) + critical*corr p d 1 j

theorem cost (ch : Channels p) (hd : 0 < d) (hj : 0 < j) :
    score p d j + 12/7*(p.u (rad d 1 j)).H ≤
      (1+24/j^2) * DW (p.u (rad d 1 j)) - 8 * W (p.u (rad d 1 j)) := by
  let u := p.u (rad d 1 j)
  let v := p.u (rad d 2 j)
  have m : F v ≤ F u := ch.mono _ _ (rad_pos hd 1 hj) (by unfold rad; gcongr; norm_num)
  have b := radial_cost p hd hj
  have a := bound_pair u hj
  have z := (bound_pair v (show 0 < j/2 by positivity)).1
  have g : critical * (pair u j + u.V) ≤ critical*F u/j^2 := by
    rw [le_div_iff₀ (by positivity)]
    linarith only [mul_le_mul_of_nonneg_left a.1 (show 0 ≤ critical by norm_num [critical])]
  have e := div_le_div_of_nonneg_right (positive u).2.2.2.2 (sq_nonneg j)
  rw [add_mul,add_div] at e
  unfold score corr
  rw [div_one]
  unfold V at b
  rw [show (1+24/j^2)*DW u = DW u + 24*DW u/j^2 by ring]
  linarith only [a.2,z,b,m,g,e,cancel u]

#print axioms cancel
#print axioms bound_pair
#print axioms channels
#print axioms radial_cost
#print axioms cost
end Offset
