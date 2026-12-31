import WilsonShearOdd
import WilsonPlaneContract

/-! Holonomy starting at the origin, for both orientations of
each of two edges. Reflection through a site reverses the edge
and changes its base when the positive link variable is used. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

open Overlap.Two

def offset (a : Fin 4) (s : Bool) : Site N := Pi.single a (if s then 1 else -1)

def edge (U : Field G N) (x : Site N) (a : Fin 4) (s : Bool) : G.Carrier :=
  if s then U x a else (U (x - Pi.single a 1) a)⁻¹

def plaquette (U : Field G N) (a b : Fin 4) (s t : Bool) : G.Carrier :=
  edge U 0 a s * edge U (offset a s) b t *
    (edge U (offset b t) a s)⁻¹ * (edge U 0 b t)⁻¹

omit [NeZero N] in
theorem plaquette_cont (a b : Fin 4) (s t : Bool) :
    Continuous (fun U : Field G N => plaquette U a b s t) := by
  cases s <;> cases t <;> simp only [plaquette,edge,Bool.false_eq_true,↓reduceIte] <;> fun_prop

omit [NeZero N] in
theorem based (h : Site N → G.Carrier) (U : Field G N) (a b : Fin 4) (s t : Bool) :
    plaquette (Fold.gauge (G:=G) h U) a b s t =
      h 0 * plaquette U a b s t * (h 0)⁻¹ := by
  have e (x : Site N) (i : Fin 4) (v : Bool) :
      edge (Fold.gauge (G:=G) h U) x i v = h x * edge U x i v * (h (x+offset i v))⁻¹ := by
    cases v <;> simp [edge,offset,Fold.gauge,Pi.single_neg,sub_eq_add_neg,mul_assoc]
  unfold plaquette
  simp only [e,zero_add,add_comm (offset b t) (offset a s)]
  group

omit [NeZero N] in
theorem swap_square (U : Field G N) (j a b : Fin 4) (s t : Bool) :
    plaquette (field j U) a b s t = plaquette U (swap j a) (swap j b) s t := by
  have e (x : Site N) (i : Fin 4) (v : Bool) :
      edge (field j U) x i v = edge U (Columns.site j x) (swap j i) v := by
    have se (y : Site N) : Columns.site j (x-y) = Columns.site j x - Columns.site j y := rfl
    simp [edge,field,se]
  simp only [plaquette,e,offset,site_single]
  rfl

def turn (a : Fin 4) (s : Bool) := if a = 2 then !s else s

omit [NeZero N] in
theorem flip_square (U : Field G N) (r : ZMod N) (a b : Fin 4) (s t : Bool) :
    plaquette (Time.reflect r U) a b s t =
      plaquette (Fold.move (Pi.single 2 (2*r)) U) a b (turn a s) (turn b t) := by
  have e (x : Site N) (i : Fin 4) (v : Bool) :
      edge (Time.reflect r U) x i v = edge U (rev r x) i (turn i v) := by
    by_cases h : i = 2
    · subst i
      cases v <;> simp [edge,Time.reflect,invert,perm,turn,back]
    cases v <;> simp [edge,Time.reflect,invert,perm,turn,h,across_sub r _ h]
  let z : Site N := Pi.single 2 (2*r)
  have p (i : Fin 4) (v : Bool) : rev r (offset i v) = z + offset i (turn i v) := by
    funext k
    by_cases hi : i = 2
    · subst i
      by_cases h : k = 2 <;> cases v <;> simp [rev,z,offset,turn,h,two_mul,sub_eq_add_neg]
    by_cases h : k = 2 <;> simp [rev,z,offset,turn,h,hi,Ne.symm hi,two_mul]
  have q : rev r 0 = z := by
    funext i
    by_cases h : i = 2 <;> simp [rev,z,h,two_mul]
  have m (x : Site N) (i : Fin 4) (v : Bool) :
      edge (Fold.move z U) x i v = edge U (z+x) i v := by
    simp [edge,Fold.move,← add_sub_assoc]
  simp only [plaquette,e,p,q,show Pi.single 2 (2*r) = z from rfl,m,add_zero]

#print axioms based
#print axioms swap_square
#print axioms flip_square
end ObliqueWilson.Time.Shear
