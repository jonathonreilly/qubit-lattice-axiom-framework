import WilsonBandDensity

/-!
In the direction e₂ both axes of the traceless diagonal mark
are transverse to the separation. Its continuum pair coefficient
is Z. The asserted match to Z will be a hypothesis.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge Filter
namespace ObliqueWilson.Wave.Band.Transverse
open Fold

theorem charge_le (u : FaceRay.Shell) : u.H ≤ 5*u.pair 0 0 := by
  obtain ⟨a,_,_,b,_,c⟩ := u.pos
  unfold FaceRay.Shell.pair FaceRay.Shell.Z FaceRay.Shell.H
  linarith only [a,b,c]

variable (c : Cutoff)

def location (k : ℕ) : Site (periodN c) :=
  Pi.single 2 (↑(2 * shell c k : ℕ) : ZMod (periodN c))

theorem reach (k : ℕ) (ok : room c k) :
    radius (location c k 2) = 2 * shell c k := by
  have h : 2 * (2 * shell c k) ≤ periodN c := by
    unfold periodN siteCount shell
    rw [pow_add,Nat.mul_comm (c.L^c.m),← Nat.mul_assoc 2 (c.L^c.K),
      Nat.mul_comm 2 (c.L^c.K),Nat.mul_assoc (c.L^c.K)]
    exact Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ (by unfold room at ok; omega))
  have := NeZero.pos (periodN c)
  rw [location,Pi.single_eq_same,radius,ZMod.val_natCast,
    Nat.mod_eq_of_lt (by omega),min_eq_left (by omega)]

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace)

include ct in
theorem lattice (k : ℕ) (ok : room c k) :
    |pair G c.beta (location c k)| ≤ power c G k := by
  let y := location c k
  have sep : 2 * shell c k ≤ radius (y 2) := (reach c k ok).ge
  have t := (start c).trans_le ((growing c).monotone (Nat.zero_le k))
  apply pair_bound y ct c.beta (box (periodN c)) t
  · exact (show shell c k + 2 ≤ radius (y 2) by omega).trans (component y 2)
  intro x hx
  have a : radius (x 2) ≤ shell c k := (component x 2).trans hx.le
  have b := radius_sub (x 2) ((-y+x) 2)
  rw [show x 2 - (-y+x) 2 = y 2 by simp only [Pi.add_apply,Pi.neg_apply]; abel] at b
  exact (show shell c k ≤ radius ((-y+x) 2) by omega).trans (component _ _)

variable {α ι : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (G : GaugeModel) (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)

def matched : Prop :=
  ∀ k, Tendsto (fun i => w i ^ 2 * pair G (u i).beta (location (u i) k))
    l (nhds ((p.u (R (k+8))).pair 0 0))

#print axioms charge_le
#print axioms reach
#print axioms lattice
end ObliqueWilson.Wave.Band.Transverse
