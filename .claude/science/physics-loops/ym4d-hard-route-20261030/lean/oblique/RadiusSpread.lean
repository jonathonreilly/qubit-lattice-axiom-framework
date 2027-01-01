import RadiusLocality

/-! Resampling loss versus approximation by a local function.
The support may be any set of sites on the moving plane and
the function may additionally use all of the pin. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
open Sweep

namespace Links
open Overlap.Two
variable {a j : ℕ} {v : Obs G N}

variable {D : Finset (Site N)} {u : Obs G N} (ne : a ≠ j)
    (hn : 2 ≤ N) (d : ∀ x ∈ D, (x 2).val = j) (l : localTo D a u)
include ne hn d l

theorem approximate (m : neutral j v) (h : spatialTest a j v) :
    spread β a v ≤ 2*chargeFor β D * innovation β j v + 2*price β D * Q β (v-u) := by
  obtain ⟨w,k,_,t⟩ := Links.compare β h hn ne m
  have c := (t D d).trans (mul_le_mul_of_nonneg_left
    (w.lower β hn k.1 v) (chargeFor_pos β D).le)
  have b := avg_bound β D (v-u)
  rw [avg_sub] at b
  let f := v - avg D v
  let g := avg D v - avg D u
  have p : Q β (f-g) + Q β (f+g) = 2*Q β f + 2*Q β g :=
    (Wave.square (law G N β)).para f g
  have e : spread β a v ≤ Q β (f+g) := by
    rw [show f+g = v - avg D u from sub_add_sub_cancel _ _ _]
    exact Strip.optimal β _ v _ (pin D l)
  change Q β f ≤ _ at c
  change Q β g ≤ _ at b
  linarith only [e,p,c,b,Columns.nonneg β (f-g)]

theorem resists {δ r : ℝ} (z : 0 ≤ δ) (q : Quiet β a j r δ v)
    (small : 4*chargeFor β D * r ≤ 1) :
    spread β a v < 4*price β D * Q β (v-u) := by
  obtain ⟨m,h,_,p,w⟩ := q
  have t := Links.approximate β ne hn d l m h
  have a := mul_lt_mul_of_pos_left w (chargeFor_pos β D)
  have b := mul_le_mul_of_nonneg_right small (sub_nonneg.mpr p.le)
  linarith only [t,a,b,z]

#print axioms approximate
#print axioms resists
end Links
end Spatial
end ObliqueWilson.Time.Staple.Radius
