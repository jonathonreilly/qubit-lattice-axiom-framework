import WilsonPlaneMove
import WilsonPlaneGrid

/-!
At fine spacing and large beta the loss is small relative to the
sum of the first signal and the thermal cost per repetition.
The thresholds work at every grid size.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Curvature
open Fold Wave ObliqueWilson.Time.Dyadic
open SlabEnergy

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) (unit : G.normalizedRealTrace 1 = 1)

def allowance (c : Cutoff) {m : ℕ} (h : room c (m+1)) :=
  (quarter c (available c h)).cost ct c.beta / multiples c m + sample c G 1

include s cy tr unit

theorem fine {ε : ℝ} (ep : 0 < ε) :
    ∃ (B : ℝ) (J : ℕ), ∀ (c : Cutoff) {m : ℕ} (h : room c (m+1)),
    B ≤ c.beta → J ≤ shell c 0 → ∀ i, 2 ≤ i → i ≤ 2^m+1 →
    singleLoss ct c.beta (periodN c) (Dyadic.half c) (atTime c i) ≤ ε * allowance ct c h := by
  obtain ⟨L,B,O,δ,lo,o,e,patch,dp,y⟩ := thresholds ct unit (show 0 < ε/256 by positivity)
  obtain ⟨J,big⟩ := exists_nat_gt (2*L/ε)
  refine ⟨B,max L J,?_⟩
  intro c m h hb hj i li hi
  obtain ⟨bp,r⟩ := y c.beta hb
  obtain ⟨lx,jx⟩ := max_le_iff.mp hj
  let p := quarter c (available c h)
  let q := multiples c m
  let u := shell c 0
  let a := atTime c i
  have up : 3 ≤ u := start c
  have um : u ≤ shell c m := (growing c).monotone (Nat.zero_le _)
  have la : 2*u ≤ a := order c li
  have ua : a ≤ 2*shell c m := by
    have : 1 ≤ (2:ℕ)^m := one_le_pow₀ (by decide)
    have z := order c (show i ≤ 2^(m+1) by rw [pow_succ]; omega)
    rw [multiple,double] at z
    exact z
  have f := space_half c h
  have lu : L ≤ u := lx
  obtain ⟨j,jl,ju,par,k⟩ := SlabEnergy.select ct c.beta s cy tr p
    (by omega : 3 ≤ Dyadic.half c) (many c h).1 (fits_grid c h)
    (by omega : 5 ≤ a) lo (by omega) dp o e patch bp (by positivity : 0 < ε/256) r
  have z := move_loss ct c.beta s cy (period_eq c) up la jl ju (by omega) par
  have c0 := corr_nn ct c.beta s cy (period_eq c) (a:=u) ⟨up,by omega⟩
  have d : 2*(L:ℝ) ≤ u*ε :=
    ((div_lt_iff₀ ep).mp big).le.trans (mul_le_mul_of_nonneg_right (by exact_mod_cast jx) ep.le)
  have uq : (0:ℝ) < u := Nat.cast_pos.mpr (by omega)
  have qp : (0:ℝ) < q := Nat.cast_pos.mpr (many c h).1
  have t : 2*singleLoss ct c.beta (periodN c) (Dyadic.half c) j ≤
      ε*(p.cost ct c.beta / q) := by
    rw [← mul_div_assoc,le_div_iff₀ qp]
    change (q:ℝ)*singleLoss ct c.beta (periodN c) (Dyadic.half c) j ≤ _ at k
    linarith only [k]
  rw [allowance,sample,show atTime c 1 = u by unfold atTime; rw [one_mul]]
  apply le_of_mul_le_mul_left _ uq
  change (u:ℝ) * singleLoss ct c.beta (periodN c) (Dyadic.half c) a ≤
    u*(ε*(p.cost ct c.beta/q+corr G (periodN c) c.beta (2*u)))
  linarith only [z,mul_le_mul_of_nonneg_right d c0,mul_le_mul_of_nonneg_left t uq.le]

#print axioms fine
end ObliqueWilson.Time.Curvature
