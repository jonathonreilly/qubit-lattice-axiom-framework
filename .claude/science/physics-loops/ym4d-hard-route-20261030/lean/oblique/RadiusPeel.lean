import RadiusPlateau

/-! Move one wall while holding the other wall fixed.
The resampling cost is paid by the drop on the smaller interval. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace CloverPath
open Sweep

variable {B s a b t r j y i m : ℕ} {δ q ε : ℝ}

def pairQ (N : ℕ) [NeZero N] (a b : ℕ) := seen β {a,b} (clover N)
def pinQ (N : ℕ) [NeZero N] (b : ℕ) := seen β {b} (clover N)
def lossAt (N : ℕ) [NeZero N] (a b j : ℕ) :=
  innovation β j (readAt β a b (clover N))

theorem either_pin (a b : ℕ) :
    pinQ β N a ≤ pairQ β N a b ∧ pinQ β N b ≤ pairQ β N a b := by
  refine ⟨fewer β a b _,?_⟩
  rw [pairQ,show ({a,b}: Finset ℕ) = {b,a} by ext; simp [or_comm]]
  exact fewer β b a _

theorem compare {x : ℕ} (lo : 3 ≤ a) (width : a+2 ≤ b) (hi : b+3 ≤ N)
    (l : a ≤ x) (mid : x ≤ y) (u : y ≤ b) :
    pairQ β N x y ≤ pairQ β N a b := by
  have sub (k) (h : k ∈ ({x,y} : Finset ℕ)) : a ≤ k ∧ k ≤ b := by
    simp only [mem_insert,mem_singleton] at h
    omega
  rw [pairQ,← Radius.inside β lo width hi Shear.odd sub]
  exact Strip.ceiling β _ _

theorem peel {x : ℕ} (lo : 3 ≤ a) (width : a+2 ≤ b) (hi : b+3 ≤ N)
    (l : a ≤ x) (mid : x ≤ y) (u : y ≤ b) (jx : j ≠ x) (jy : j ≠ y) :
    lossAt β N a b j ≤ pairQ β N a b - pairQ β N x y := by
  have sub (k) (h : k ∈ ({x,y} : Finset ℕ)) : a ≤ k ∧ k ≤ b := by
    simp only [mem_insert,mem_singleton] at h
    omega
  let v := readAt β a b (clover N)
  have e : (planes N {x,y}).sub (rest N j) := by
    intro z m
    rw [Strip.off]
    simp only [Strip.has,mem_insert,mem_singleton] at m
    omega
  have d := Strip.ceiling β (planes N {x,y}) ((rest N j).given ct β v)
  rw [Region.given_tower _ _ ct β e] at d
  refine sub_le_sub le_rfl ?_
  rw [pairQ,← Radius.inside β lo width hi Shear.odd sub]
  exact d

#print axioms either_pin
#print axioms compare
#print axioms peel
end CloverPath
end ObliqueWilson.Time.Staple.Radius
