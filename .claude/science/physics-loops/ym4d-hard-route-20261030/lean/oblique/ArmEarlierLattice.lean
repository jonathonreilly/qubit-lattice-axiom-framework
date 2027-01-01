import ArmEarlierTime

/-! A one-sided Wilson estimate with no spectral or continuum
hypothesis. The early time need not be in the measured table. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial Moments
namespace Earlier

variable (L : Mesh) (Y : Block L)

def early (n k : ℕ) := Probe.pair (L.β n) (Y.f n) (Y.f n) (L.t n (tick k))

theorem lattice {n k i : ℕ} (target : aligned L n k) (ok : aligned L n (k+i))
    (low : 8 ≤ L.t n (tick k))
    (fit : pos L n (k+i) (width (k+i)) + Y.depth n + 4 ≤ L.B n+1) :
    collect (offset k i) i (table L Y n (k+i)) ≤ early L Y n k := by
  obtain ⟨r,t,z⟩ := target
  obtain ⟨l,a,b⟩ := ok
  have d : r = before i*l := by
    have u : 0 < 2*before k := by unfold before; positivity
    apply Nat.eq_of_mul_eq_mul_left u
    rw [← t,a,show before (k+i)=before k*before i by unfold before; rw [pow_add,mul_pow]]
    ring
  have v : r + offset k i*l = step L n := by
    rw [d,← add_mul,split,a]
  have m : r+(offset k i+lengthAt i)*l + Y.depth n + 4 ≤ L.B n+1 := by
    rw [add_mul,← add_assoc,v]
    rw [pos,b,← mul_assoc,mul_comm (width _)] at fit
    have := Nat.mul_le_mul_right l (available k i)
    omega
  have h := apply_order _ _ _ (predicted L Y (a:=r) (by omega) m)
  have w : (fun s => Moments.row L Y n r l (2*offset k i+2*s)) = table L Y n (k+i) := by
    funext s
    rw [Moments.row,table,dist,b,← v]
    congr 1
    ring
  rw [w] at h
  simpa only [early,Moments.row,zero_mul,add_zero,z] using h

#print axioms lattice
end Earlier
end ObliqueWilson.Time.Shear.Probe.LocalTime
