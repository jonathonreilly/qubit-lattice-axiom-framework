import OffsetMean

/-!
The change of an angular pair a fixed distance away from the normal.
Distances are measured in units d. The physical normal displacement
is d*j and the tangent vector is a*(5,-5,6,8)*d/√50.
-/
noncomputable section
open Filter Topology MeasureTheory Real FaceRay FaceEdge
namespace Offset

def rad (d a j : ℝ) := d * sqrt (j^2 + 3*a^2)
def small (a j : ℝ) := (a*j⁻¹)^2

variable {d a j m : ℝ}

theorem rad_pos (hd : 0 < d) (a : ℝ) (hj : 0 < j) : 0 < rad d a j := by
  unfold rad
  positivity

theorem grow (hd : 0 < d) (a : ℝ) : Tendsto (rad d a) atTop atTop := by
  apply tendsto_atTop.mpr
  intro b
  filter_upwards [eventually_ge_atTop (b/d)] with j hj
  have l : j ≤ sqrt (j^2+3*a^2) := by
    nlinarith [sq_sqrt (by positivity : 0 ≤ j^2+3*a^2), sqrt_nonneg (j^2+3*a^2),sq_nonneg a]
  exact ((div_le_iff₀ hd).mp hj).trans (by rw [mul_comm]; exact mul_le_mul_of_nonneg_left l hd.le)

theorem relative (d a : ℝ) : Tendsto (fun j => rad d a j * j⁻¹) atTop (𝓝 d) := by
  have H : Tendsto (fun j : ℝ => d * sqrt (1+3*a^2*(j⁻¹)^2)) atTop (𝓝 d) := by
    simpa using (((tendsto_inv_atTop_zero (𝕜 := ℝ)).pow 2).const_mul
      (3*a^2) |>.const_add 1 |>.sqrt |>.const_mul d)
  apply H.congr'
  filter_upwards [eventually_gt_atTop 0] with j hj
  rw [show 1+3*a^2*(j⁻¹)^2 = (j^2+3*a^2)*(j⁻¹)^2 by field_simp,
    sqrt_mul (by positivity), sqrt_sq (by positivity), rad, mul_assoc]

theorem normalized (u : Shell) (hv : 0 < u.V) {k z L : ℝ}
    (hk : 0 < k) (hj : 0 < j) (hz : z*k^2 = 1) (hl : L*u.V = j*z*u.D) :
    L ≤ (1+3*z)^2 * (j*(1+pair u k/u.V)) ∧
    (1+3*z)^2 * (j*(1+pair u k/u.V)) ≤ (1+2*z)*L + 6*(1+z)*(j*z) := by
  have zp : 0 < z := pos_of_mul_pos_left (by rw [hz]; norm_num : 0 < z*k^2) (sq_nonneg _)
  have w : (1+3*z)^2 * (j*(1+pair u k/u.V)) * u.V =
      j*(1+3*z)^2*u.V + j*z^2 * ((k^2+3)^2 * pair u k) := by
    rw [show (1+3*z)^2 = (z*(k^2+3))^2 by rw [mul_add,hz]; ring]
    field_simp
  have lo := mul_le_mul_of_nonneg_left (sides u k).1 (show 0 ≤ j*z^2 by positivity)
  have hi := mul_le_mul_of_nonneg_left (sides u k).2 (show 0 ≤ j*z^2 by positivity)
  have eq : z^2 * k^2 = z := by rw [sq z,mul_assoc,hz,mul_one]
  have eq' : z^2*k^4 = 1 := by rw [show k^4 = (k^2)^2 by ring,← mul_pow,hz,one_pow]
  have low : j*z*u.D+(2+6*z)*(j*z)*u.V ≤ (1+3*z)^2 * (j*(1+pair u k/u.V)) * u.V := by
    rw [w]
    linarith only [lo,congrArg (fun r => j*r*(u.D-4*u.V)) eq,congrArg (fun r => j*r*u.V) eq']
  have high : (1+3*z)^2 * (j*(1+pair u k/u.V)) * u.V ≤
      (1+2*z)*(j*z*u.D)+6*(1+z)*(j*z)*u.V := by
    rw [w]
    linarith only [hi,congrArg (fun r => j*r*u.D) eq,congrArg (fun r => j*r*u.V) eq']
  constructor <;> apply le_of_mul_le_mul_right _ hv
  · rw [hl]
    exact (le_add_of_nonneg_right (by positivity)).trans low
  · rw [add_mul,mul_assoc (1+2*z),hl]
    exact high

variable {α : Type*} [MeasurableSpace α] (p : Data α)
def corr (d a j : ℝ) := pair (p.u (rad d a j)) (j/a)
def V (d a j : ℝ) := (p.u (rad d a j)).V
def change (d a j : ℝ) := j*(1 + corr p d a j / V p d a j)
def lead (d a j : ℝ) := a^2 * (rad d a j * j⁻¹) * mean p (rad d a j)

theorem angular (h : Live p) (hd : 0 < d) (ha : 0 < a)
    (lim : Tendsto (mean p) atTop (𝓝 m)) :
    Tendsto (change p d a) atTop (𝓝 (a^2*d*m)) := by
  have L : Tendsto (lead p d a) atTop (𝓝 (a^2*d*m)) :=
    ((relative d a).const_mul _).mul (lim.comp (grow hd a))
  have z : Tendsto (small a) atTop (𝓝 0) := by
    unfold small
    simpa using ((tendsto_inv_atTop_zero (𝕜 := ℝ)).const_mul a).pow 2
  have U := (((z.const_mul 2).const_add 1).mul L).add
    (((z.const_add 1).const_mul 6).mul ((tendsto_inv_atTop_zero (𝕜 := ℝ)).const_mul (a^2)))
  simp only [mul_zero,add_zero,one_mul] at U
  have b : Tendsto (fun j => (1+3*small a j)^2 * change p d a j) atTop (𝓝 (a^2*d*m)) := by
    have e : ∀ᶠ j : ℝ in atTop,
        lead p d a j ≤ (1+3*small a j)^2 * change p d a j ∧
        (1+3*small a j)^2 * change p d a j ≤
          (1+2*small a j)*lead p d a j + 6*(1+small a j)*(a^2*j⁻¹) := by
      filter_upwards [eventually_gt_atTop 0] with j hj
      have ht := rad_pos hd a hj
      rw [show a^2*j⁻¹ = j*small a j by unfold small; field_simp]
      apply normalized _ (h _ ht) (div_pos hj ha) hj
      · unfold small
        field_simp
      · rw [first p h ht]
        unfold lead small
        field_simp
    exact tendsto_of_tendsto_of_tendsto_of_le_of_le' L U
      (e.mono fun _ w => w.1) (e.mono fun _ w => w.2)
  have g := b.div (((z.const_mul 3).const_add 1).pow 2) (by norm_num)
  simp only [mul_zero,add_zero,one_pow,div_one] at g
  apply g.congr'
  apply Eventually.of_forall
  intro j
  exact mul_div_cancel_left₀ _ (by unfold small; positivity)

#print axioms normalized
#print axioms angular
end Offset
