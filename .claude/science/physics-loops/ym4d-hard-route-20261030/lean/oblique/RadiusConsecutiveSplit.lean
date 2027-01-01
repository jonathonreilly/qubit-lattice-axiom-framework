import RadiusPredictDrop

/-! Split the clover by the orientation of the temporal edge. Each signed half only uses the base time and one neighboring time. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Columns

open Tangent

def leaf (U : Field G N) (b : Fin 4) (s t : Bool) :=
  alt fun u v => contraction (plaquette U 2 b s t) (plaquette U 0 b u v)

def orientedAt (U : Field G N) (b : Fin 4) (s : Bool) :=
  ((if s then (1:ℝ) else -1)/4) * (leaf U b s true - leaf U b s false)

omit [NeZero N] in
theorem oriented_cont (b : Fin 4) (s : Bool) :
    Continuous (fun U : Field G N => orientedAt U b s) := by
  have c (t u v : Bool) : Continuous (fun U : Field G N =>
      contraction (plaquette U 2 b s t) (plaquette U 0 b u v)) := by
    have p := plaquette_cont (N:=N) 2 b s t
    have q := plaquette_cont (N:=N) 0 b u v
    exact (ct.comp (p.inv.mul q)).sub ((ct.comp p).mul (ct.comp q))
  have a (t) : Continuous (fun U : Field G N => leaf U b s t) :=
    (((c t true true).sub (c t false true)).sub
      ((c t true false).sub (c t false false))).div_const _
  exact continuous_const.mul ((a true).sub (a false))

def petal (N : ℕ) (s : Bool) : Obs G N :=
  ⟨fun U => orientedAt U 1 s + orientedAt U 3 s, (oriented_cont _ _).add (oriented_cont _ _)⟩

omit [NeZero N] in
theorem petals : clover N = petal N true + petal N false := by
  ext U
  have a (b : Fin 4) : term U b = orientedAt U b true + orientedAt U b false := by
    change alt (leaf U b) = _
    simp only [orientedAt,alt,Bool.false_eq_true,↓reduceIte]
    ring
  change term U 1 + term U 3 = (_ + _) + (_ + _)
  rw [a,a]
  ring

#print axioms oriented_cont
#print axioms petals
end Noise
end ObliqueWilson.Time.Staple.Radius
