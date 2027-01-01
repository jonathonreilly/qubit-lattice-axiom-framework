import Thermal.PinWitness
import Thermal.SpatialSecond

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Kernel Wilson.Periodic
variable {R : Box} {β : ℝ} {n t : ℕ}

def pinError (β : ℝ) (R : Box) (t d : ℕ) :=
  8 * (stripKeys (sides (t+t+2) R)).card * stripToll β 4 4 d

/-- Opposite-slice information is bounded by a variational estimate on
the retained fields in two disjoint collars and an explicit error. -/
theorem pin_transfer {d r l : ℕ} {b : ℝ} (hb : 0 < β) (hd : 0 < d)
    (hv : R.Valid) (h₂ : R.y % 2 = 0) (h₃ : R.z % 2 = 0)
    (hsep : r+d < l) (ht : l+d ≤ t+1)
    (hi : pinInfoBound (N := sides (t+t+2) R) β (pinMid t t) r l d b)
    (s : List (Edge R)) : boundaryInfo β t s ≤ b + pinError β R t d := by
  by_contra! hn
  let δ := (boundaryInfo β t s - (b + pinError β R t d))/4
  have hd' : 0 < δ := div_pos (sub_pos.mpr hn) (by norm_num)
  obtain ⟨u,hu,f,g,pf,pg,h⟩ := pin_approx _ (pin_likelihood_pos (cylinder_strict β R t)) hd'
  have hw := pin_witness hb t s δ pf pg h
  have he := pin_info_grid hb hd (spatial_period hv t) h₂ h₃ hsep hi
    (fun i => pin_left_test t r (f i) (pf i))
    (fun i => pin_right_test t ht (g i) (pg i))
  change _ ≤ b + pinError β R t d at he
  dsimp only [δ] at hw
  linarith only [hw,he,hn]

def pinWindow (β : ℝ) (t : ℕ) :=
  ∃ (r l d : ℕ) (b : ℝ), 0 < d ∧ r+d < l ∧ l+d ≤ t+1 ∧
    pinInfoBound (N := sides (t+t+2) (testCube t)) β (pinMid t t) r l d b ∧
    b + pinError β (testCube t) t d ≤ Real.log (1807/1765)/2

theorem pin_window_bound (hb : 0 < β) (h : pinWindow β t) (s : List (Edge (testCube t))) :
    boundaryInfo β t s ≤ Real.log (1807/1765)/2 := by
  obtain ⟨r,l,d,b,hd,hsep,ht,hi,he⟩ := h
  have hv : (testCube t).Valid := by
    unfold testCube period
    exact ⟨by change 3 ≤ 2*(2*(t+1)); omega,by change 3 ≤ 2*(2*(t+1)); omega,
      by change 3 ≤ 2*(2*(t+1)); omega⟩
  exact (pin_transfer hb hd hv (by change 2*period t % 2 = 0; omega)
    (by change 2*period t % 2 = 0; omega) hsep ht hi s).trans he

#print axioms pin_transfer
#print axioms pin_window_bound
end
end GapChain.Thermal
