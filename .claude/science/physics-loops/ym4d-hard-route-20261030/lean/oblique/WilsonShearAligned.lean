import WilsonShearHankel

/-! Exact offsets in units of the lattice separation used in lag.
No matching or continuum data enter this estimate. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear

variable (L : Mesh) (X : Block L)

open Moments

def aligned (n j : ℕ) : Prop :=
  ∃ l, step L n = 2*before j*l ∧ L.t n (tick j) = 2*l

def half (n : ℕ) := Probe.pair (L.β n) (X.f n) (X.f n) (step L n)

theorem ordinary {n j : ℕ} (ok : aligned L n j) (low : 8 ≤ step L n)
    (fit : room L X n (2^j)) :
    test L X n j ≤ lag L X n (2^j+1) + fee j * half L X n := by
  obtain ⟨l,a,b⟩ := ok
  let z := before j*l
  have e : step L n = 2*z := by unfold z; rw [a,mul_assoc]
  have h : z + spanDegree j*l = (2^j+1)*step L n := by
    unfold z spanDegree
    rw [a]
    unfold before after
    ring
  have v := Moments.finite L X (n:=n) (a:=z) (j:=j) (l:=l) (by omega)
    (by rw [h]; exact fit)
  have u (i : ℕ) : Moments.row L X n z l (2*before j+2*i) = table L X n j i := by
    rw [Moments.row,table,dist]
    congr 1
    unfold z
    rw [a,b]
    ring
  have y : Moments.row L X n z l (2*spanDegree j) = lag L X n (2^j+1) := by
    rw [Moments.row,lag]
    congr 1
    rw [← h]
    ring
  have q : Moments.row L X n z l 0 = half L X n := by
    rw [Moments.row,half,zero_mul,add_zero,e]
  simp_rw [u,y,q] at v
  exact v

theorem large_step : ∀ᶠ n in atTop, 8 ≤ step L n := by
  have r : Tendsto (fun n => L.a n * 16) atTop (𝓝 0) := by simpa using L.fine.mul_const 16
  filter_upwards [r.eventually_lt (L.scale 1 one_pos) zero_lt_one] with n h
  have a : 16 < L.t n 1 := by exact_mod_cast lt_of_mul_lt_mul_left h (L.pos _).le
  unfold step
  omega

#print axioms ordinary
#print axioms large_step
end ObliqueWilson.Time.Shear.Probe.LocalTime
