import RecoveryMoment
import WilsonShearAligned

/-! A two-sided inequality on one periodic Wilson lattice. The
two long lags are 1+k and 1+2k in units of the anchor lag. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery
open Moments

variable (L : Mesh) (Y : Block L)

theorem offsets {j n l : ℕ} (e : step L n = 2*before j*l) (k : ℕ) :
    Moments.row L Y n (step L n) l (2*steps j k) = lag L Y n (k+1) := by
  rw [Moments.row,lag,steps,e]
  congr 1
  ring

theorem finite {j k n : ℕ} {J : ℝ} (hJ : 1 ≤ J) (hk : 1 ≤ k) (fit : k ≤ 2^j)
    (ok : aligned L n j) (low : 4 ≤ step L n) (far : Probe.room L Y n (2*k)) :
    |lag L Y n (k+1) - estimate j k (table L Y n j)| ≤
      cost j k J * second (table L Y n j) + (1/J)*lag L Y n (2*k+1) := by
  obtain ⟨l,a,b⟩ := ok
  let g := Moments.row L Y n (step L n) l
  have r : step L n+2*steps j k*l = (2*k+1)*step L n := by rw [steps,a]; ring
  have t := compare hJ hk fit g (predicted L Y low (by rw [r]; exact far))
  have u : (fun i => g (2*i)) = table L Y n j := by
    funext i
    rw [table,dist,b]
    unfold g Moments.row
    congr 1
    ring
  have v : g (2*(2*steps j k)) = lag L Y n (2*k+1) := by
    rw [show 2*steps j k = steps j (2*k) by unfold steps; ring]
    exact offsets L Y a (2*k)
  rwa [u,v,show g (2*steps j k) = _ from offsets L Y a k] at t

#print axioms offsets
#print axioms finite
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
