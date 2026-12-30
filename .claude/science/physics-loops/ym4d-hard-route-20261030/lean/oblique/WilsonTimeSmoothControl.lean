import WilsonTimeSmoothEquiv
import WilsonTimeBoundary

/-!
The numerical gapless continuum control saturates the factor
256 for every one of the new smooth tests. This gives no
lattice realization of that control.
-/
noncomputable section
open MeasureTheory Real StressCharge
namespace ObliqueWilson.Time.Angular

def safe (x : X) := max (1/4) (S x)

theorem above (x : X) : 0 < safe x :=
  lt_of_lt_of_le (by norm_num) (le_max_left _ _)

def extension (k : ℕ) (x : X) :=
  (Control.column (R (k+7) * sqrt (safe x))).pair (u x 0 / safe x) (w x 0 / safe x)

theorem continuous_extension (k : ℕ) : Continuous (extension k) := by
  have c : Continuous safe := continuous_const.max smooth.continuous
  have nz (x : X) := (above x).ne'
  have tp (x : X) : 0 < R (k+7) * sqrt (safe x) := mul_pos (R_pos _) (sqrt_pos.2 (above _))
  unfold extension FaceRay.Shell.pair FaceRay.Shell.P FaceRay.Shell.Z FaceRay.Shell.V
  simp only [Control.column,u,w]
  fun_prop (disch := intros; first | exact nz _ | exact (tp _).ne' |
    apply ne_of_gt; apply mul_pos (by norm_num); exact pow_pos (tp _) _)

variable (L : Window)

theorem control_defined (k : ℕ) : Defined L Control.data k := by
  intro i
  have e : (fun x => piece L i x * field Control.data k x) = piece L i * extension k := by
    funext x
    by_cases t : piece L i x = 0
    · simp [t]
    have a : safe x = S x := max_eq_right ((smooth_piece L i).2.2 x t).1.le
    rw [Pi.mul_apply,extension,a]
    rfl
  rw [e]
  exact ((smooth_piece L i).1.continuous.mul (continuous_extension k)).integrable_of_hasCompactSupport
    (smooth_piece L i).2.1.mul_right

theorem critical (k : ℕ) :
    0 < value Control.data L k ∧
      256 * value Control.data L (k+1) = value Control.data L k := by
  have h (j : ℕ) := (integrate L Control.data (control_defined L j)).1
  have v (t : ℝ) : (Control.data.u t).V = 1/(3*t^8) := Control.value _
  constructor
  · apply lt_of_lt_of_le _ (bounds _ _ (h k)).1
    rw [v]
    have := R_pos (k+7)
    exact mul_pos (positive L) (by positivity)
  rw [(combined _ _ (h (k+1))).2,(combined _ _ (h k)).2,← integral_const_mul]
  apply integral_congr_ae
  exact ae_of_all _ fun x => by
    change (256:ℝ)*density Control.data L (k+1) x = density Control.data L k x
    simp only [density,v]
    rw [show radius (k+1) x = 2 * radius k x by
      rw [radius,radius,show R (k+1+7)=2*R (k+7) by rw [show k+1+7=k+7+1 by omega,R_succ],mul_assoc]]
    rw [mul_pow]
    ring

#print axioms continuous_extension
#print axioms control_defined
#print axioms critical
end ObliqueWilson.Time.Angular
