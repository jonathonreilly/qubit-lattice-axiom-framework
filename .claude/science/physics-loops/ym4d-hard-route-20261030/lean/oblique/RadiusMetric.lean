import RadiusSites

/-! An L² distance along a path of deterministic translations.
All subpaths are measured in the same Wilson law. -/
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

variable {D : Finset (Site N)} {x : Site N} {k : Fin 4} {M : ℝ}

def dist (v : Obs G N) (R S : Field G N) := Q β (left R v - left S v)

theorem add {X Y Z : Field G N} {u w : ℝ} (p : 0 ≤ u) (q : 0 ≤ w) (m : 0 ≤ M)
    (a : dist β v X Y ≤ u^2*M) (b : dist β v Y Z ≤ w^2*M) :
    dist β v X Z ≤ (u+w)^2*M := by
  let g := left X v - left Y v
  let h := left Y v - left Z v
  have t : dist β v X Z = Q β (g+h) := by rw [dist,show g+h = _ from sub_add_sub_cancel _ _ _]
  have e : Q β (g+h) = Q β g + 2*bil β g h + Q β h := by
    rw [Q,map_add,Columns.sym β _ g,Columns.sym β _ h,map_add,map_add,Columns.sym β h g]
    unfold Q
    ring
  change Q β g ≤ _ at a
  change Q β h ≤ _ at b
  have r := (Orbit.cs β g h).trans
    (mul_le_mul a b (Columns.nonneg _ _) (by positivity))
  change bil β g h ^ 2 ≤ _ at r
  have z : bil β g h ≤ u*w*M := le_of_sq_le_sq
    (by linarith only [r]) (by positivity)
  rw [t,e]
  linarith only [a,b,z]

omit [NeZero N] in
theorem on_link (e : x ∈ D) (k : Fin 4) (g : G.Carrier) : onSet D (changeOne x k g) := by
  intro y h
  have c : y ≠ x := by rintro rfl; exact h e
  funext l
  simp [changeOne,c]

def response (v : Obs G N) (j : ℕ) (M : ℝ) :=
  ∀ p : Face N, (p.val.1 2).val = j → ∀ i : Move, Q β (Screen.jump β p i v) ≤ M

variable (ne : a ≠ j) (g : neutral j v) (h : spatialTest a j v)
  (u : x ∈ D) (e : (x 2).val = j) (nn : 0 ≤ M) (r : response β v j M)
include ne g h u e nn r

theorem segment (k : Fin 4) {n : ℕ} {s : SU} (z : Spin.reach (Response.choose β).x n s)
    {R : Field G N} (start : onSet D R) :
    dist β v R (changeOne x k s * R) ≤ (4:ℝ)^n * (price β D * M) := by
  induction n generalizing s R with
  | zero =>
    have b : cost β v (changeOne x k s) ≤ M := by
      by_cases t : k = 2
      · subst k
        exact (temporal β e ne h s).le.trans nn
      obtain ⟨p,i,l,d⟩ := from_spin β e ne g h k t (g:=s) z
      exact d.le.trans (r p l i)
    have c : left R v - left (changeOne x k s * R) v =
        left R (v-left (changeOne x k s) v) := by ext; simp [left,mul_assoc]
    rw [dist,c,pow_zero,one_mul]
    exact (shift β start _).trans (mul_le_mul_of_nonneg_left b (price_pos β).le)
  | succ n ih =>
    obtain ⟨s,t,b,d,rfl⟩ := z
    have l := ih d start
    have m := ih b (on_mul (on_link u k t) start)
    erw [one_prod x k s t]
    rw [mul_assoc,pow_succ]
    have q := (Response.two (law G N β)
      (left R v - left (changeOne x k t * R) v)
      (left (changeOne x k t * R) v - left (changeOne x k s * (changeOne x k t * R)) v)
      l m).1
    rw [sub_add_sub_cancel] at q
    unfold dist
    linarith only [show Q β _ ≤ _ from q]

#print axioms add
#print axioms on_link
#print axioms segment
end Links
end Spatial
end ObliqueWilson.Time.Staple.Radius
