import WilsonPlaneLocal

/-! Pay for the unused end of the half-period by its own entropy
increment. It can have any length at least two. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Junction
open Fold Wave Split Strip

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

theorem room_left (p : Partition N) {q : ℕ} (hq : 1 ≤ q) (fit : 4*q+2 ≤ p.H)
    {z : ℝ} (d : earns (N:=N) ct β 2 z) (g : Obs G N) (hg : (one N p.L.b).reads g)
    (pg : ∀ U, 0 < g U) :
    fee ct β p.L g + q*z ≤ rise ct β N p.H := by
  have := p.L.left
  have := p.L.right
  have := p.opp
  let A : Slab N := ⟨p.L.a,p.L.a+4*q,p.L.left,by omega,by omega⟩
  let B : Slab N := ⟨p.L.a+4*q,p.L.b,by omega,by omega,p.L.right⟩
  have a := strips ct β (by decide) d q hq A (by simp only [A]; omega)
    (send ct β B g) ((one N B.a).reads_avg _) (positive ct β B pg)
  have b : fee ct β B g ≤ rise ct β N (p.H-4*q) := by
    have y := small ct β B hg pg
    rw [show B.b-B.a=p.H-4*q by simp only [B]; omega] at y
    exact y
  let j := p.H-4*q
  have w : j+2*q*2+1=p.H+1 := by unfold j; omega
  have x := repeat_le ct β (2*q) j 2 (by omega : j+2*q*2+1 < N)
  rw [w,Nat.cast_mul,Nat.cast_ofNat] at x
  have y := Information.convex ct β (N:=N) (l:=1) (n:=j+1) (s:=2)
    (by omega) (by omega)
  have v := mul_le_mul_of_nonneg_left y (show 0 ≤ 2*(q:ℝ) by positivity)
  rw [fee_join ct β p.L A B rfl rfl rfl hg]
  change fee ct β B g ≤ rise ct β N j at b
  unfold rise at *
  linarith only [a,b,x,v]

theorem spare_area (s : SymmTrace G) (cy : Cyclic G) (p : Partition N)
    {q : ℕ} {z : ℝ} (d : earns (N:=N) ct β 2 z) (hq : 0 < q) (fit : 4*q+2 ≤ p.H) :
    q*z ≤ 2 * rate ct β p := by
  let := probability (N := N) G ct β
  have op : p.L.opposed := by
    unfold Slab.opposed
    have := p.per
    have := p.opp
    omega
  have a := terminal ct β p.L op s cy
  have b := initial (N:=N) ct β p.L.b (by have := p.L.right; omega)
  have k := room_left ct β p hq fit d _ (root_kept ct β _) (root_pos ct β _)
  refine le_trans ?_ (surface ct β p)
  unfold fee at k
  unfold slack
  linarith only [a,b,k,full ct β p,half ct β p]

#print axioms room_left
#print axioms spare_area
end ObliqueWilson.Time.Information.Junction
