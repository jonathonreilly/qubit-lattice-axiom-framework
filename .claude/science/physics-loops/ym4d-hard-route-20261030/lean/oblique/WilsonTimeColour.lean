import WilsonTimeTest

/-!
Two alternating sets of retained time slices. Their intersection
is the original exterior, including both of its walls.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Slab
open Fold Wave

variable {N : ℕ} [NeZero N] (L : Slab N)

def paint (n : ℕ) (x : Site N) :=
  decide (3 ≤ L.depth.r x ∨ (x 2).val % 2 = n % 2)

def binary (n : ℕ) : Depth N where
  r x := if L.paint n x = L.paint n 0 then 0 else 1
  origin := by simp
  stable _ := rfl
  near x a := by split_ifs <;> omega
  face x a b := by split_ifs <;> omega

def mask (n i : ℕ) := if i = 0 then L.paint n 0 else !(L.paint n 0)

theorem colours (n : ℕ) (x : Site N) : L.mask n ((L.binary n).r x) = L.paint n x := by
  cases a : L.paint n 0 <;> cases b : L.paint n x <;> simp [binary,mask,a,b]

variable {G : GaugeModel}

theorem larger (n : ℕ) {f : Field G N → ℝ} (h : Kept L.depth (tailMask 3) f) :
    Kept (L.binary n) (L.mask n) f := by
  intro U V
  rw [← h (sew _ _ U V) V,← h U V]
  congr 1
  funext x
  by_cases a : 3 ≤ L.depth.r x <;> simp [sew,colours,paint,tailMask,a]

theorem meet (n : ℕ) {f : Field G N → ℝ} (h : Kept (L.binary n) (L.mask n) f)
    (U V W : Field G N) :
    f (sew (L.binary (n+1)) (L.mask (n+1)) (sew L.depth (tailMask 3) U V) W) =
    f (sew (L.binary (n+1)) (L.mask (n+1)) U W) := by
  rw [← h (sew _ _ _ _) W,← h (sew _ _ U W) W]
  congr 1
  funext x
  simp only [sew,colours,paint,tailMask,decide_eq_true_eq]
  split_ifs <;> first | rfl | omega

variable [SecondCountableTopology G.Carrier] (ct : Continuous G.normalizedRealTrace) (β : ℝ)

def update (n : ℕ) := project (L.binary n) (L.mask n) ct β

theorem erase (n : ℕ) {f : Obs G N} (h : Kept (L.binary n) (L.mask n) f) :
    Kept L.depth (tailMask 3) (L.update ct 0 (n+1) f) := by
  intro U V
  have w (Z : Field G N) : weight 0 Z = 1 := by simp [weight]
  let d := L.binary (n+1)
  let K := L.mask (n+1)
  change marginal d K (fun Z => weight 0 Z * f Z) (sew L.depth (tailMask 3) U V) /
    marginal d K (weight 0) (sew L.depth (tailMask 3) U V) =
    marginal d K (fun Z => weight 0 Z * f Z) U / marginal d K (weight 0) U
  simp only [marginal,d,K,w,L.meet n h]

#print axioms colours
#print axioms larger
#print axioms meet
#print axioms erase
end ObliqueWilson.Time.Slab
