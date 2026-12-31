import WilsonPlaneSpatial
import WilsonPlaneParity

/-!
Every sufficiently wide interval of insertions contains one with
small loss as a fraction of the unmarked information allowance.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.SlabEnergy
open Fold Wave Information

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
open Curvature

variable (s : SymmTrace G) (cy : Cyclic G) (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1)
include s cy tr

theorem select (p : Partition N) {q d t a L : ℕ} (hd : 3 ≤ d)
    (hq : 1 ≤ q) (fit : d+q*t+2*p.t ≤ N) (la : 5 ≤ a) (lo : 1 ≤ L)
    (hi : a+L+1 ≤ t) {O : Set G.Carrier} {δ ε : ℝ} (dp : 0 ≤ δ)
    (o : IsOpen O) (one : 1 ∈ O) (small : Pressure.small G O δ)
    (bp : 0 < β) (ep : 0 < ε)
    (pr : ∀ (l : 2 ≤ a) (h : a+L < N),
       price β (frame l h) O δ ≤ (slab N a L).card * ε) :
    ∃ j, a ≤ j ∧ j < a+L ∧ (∃ m, j = a+2*m) ∧
      q * singleLoss ct β N d j ≤ 2*(64*ε*p.cost ct β) := by
  let := probability (N:=N) G ct β
  have k := Nat.mul_le_mul_right t hq
  rw [one_mul] at k
  have := p.lengths
  have h : a+L < N := by omega
  have l : 2 ≤ a := by omega
  let F := frame l h
  let m := halves (by omega : d+t < N)
  have r : m.D.sub F.R := by
    intro x hx
    have y := (in_future _ _).mp hx
    rw [F.fixed,show F.S = slab N a L from rfl,mem,lag]
    omega
  let f := fun x : ↥(slab N a L) => localMark ct x.val
  have y (x : ↥(slab N a L)) : m.A.reads (f x) := by
    have z := mem.mp x.property
    exact reads_mark ct x.val (by omega) (by omega : lag x.val+2 ≤ t) (by omega)
  have u := array_cost ct β bp tr dp o one small F (by norm_num : (0:ℝ)<16)
    m r f y (fun V => all_marks V tr l h)
  have g : (q:ℝ)*m.info ct β ≤ p.cost ct β := by
    unfold m
    rw [info]
    exact Strip.bound ct β p s cy (by omega) hd hq fit
  have cost : (∑ x : ↥(slab N a L), (q:ℝ)*lostAt ct β d x.val) ≤
      (slab N a L).card * (64*ε*p.cost ct β) := by
    rw [← mul_sum]
    have v := (mul_le_mul_of_nonneg_left u (Nat.cast_nonneg q))
    refine v.trans ?_
    have e : price β F O δ ≤ (slab N a L).card * ε := pr l h
    linarith only [mul_le_mul_of_nonneg_left e (mul_nonneg (Nat.cast_nonneg q) (m.nonneg ct β)),
      mul_le_mul_of_nonneg_left g (mul_nonneg (Nat.cast_nonneg (slab N a L).card) ep.le)]
  simp only [spatial] at cost
  exact parity l h lo (fun j => (q:ℝ)*singleLoss ct β N d j)
    (fun _ => mul_nonneg (Nat.cast_nonneg q) ((Wave.square _).pos _)) cost

#print axioms select
end ObliqueWilson.Time.SlabEnergy
