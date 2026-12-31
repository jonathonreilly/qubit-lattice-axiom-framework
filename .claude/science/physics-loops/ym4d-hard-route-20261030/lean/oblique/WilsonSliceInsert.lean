import WilsonSliceBulk
import WilsonSliceAmplified

/-!
Insert either the mark at zero or the constant one in the lower
path. The insertion agrees with the unmarked kernel times the
Wilson prediction on the closed slab.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split Information
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ) (I : Slab N)

def ends : Region N := ⟨I.depth,Split.wall⟩

theorem onEnds (x : Site N) :
    (ends I).has x ↔ (x 2).val = I.a ∨ (x 2).val = I.b := by
  simp only [ends,Region.has,Split.wall,decide_eq_true_eq,I.wall]

def markAt (q : Bool) : Obs G N := if q then src ct N else 1

omit [SecondCountableTopology G.Carrier] in
theorem local_at (q : Bool) {U V : Field G N}
    (e : ∀ x, I.depth.r x ≤ 3 → U x = V x) :
    markAt ct q U = markAt ct q V := by
  cases q
  · rfl
  apply local_mark I.depth
  intro y _ h
  rw [Depth.origin] at h
  exact e y (by omega)

def below (q : Bool) := part I.depth ct β false * markAt ct q
def insertAt (q : Bool) := (ends I).avg (below ct β I q)

theorem insert_one : insertAt ct β I false = path I.depth β ct false := by
  simp only [insertAt,below,markAt,Bool.false_eq_true,↓reduceIte,mul_one]
  rfl

omit [SecondCountableTopology G.Carrier] in
theorem below_eq (q : Bool) {U V : Field G N}
    (e : ∀ x, I.depth.r x ≤ 3 → U x = V x) :
    below ct β I q U = below ct β I q V := by
  change piece I.depth β false U * markAt ct q U = piece I.depth β false V * markAt ct q V
  rw [localize I.depth β (up:=false) e,local_at ct I q e]

theorem numerator (q : Bool) (U : Field G N) :
    marginal I.depth (tailMask 3) (fun V => weight β V * markAt ct q V) U =
      piece I.depth β true U * insertAt ct β I q U := by
  change (∫ V, weight β (I.closed.join U V) * markAt ct q (I.closed.join U V) ∂base G N) =
    piece I.depth β true U * ∫ V, below ct β I q ((ends I).join U V) ∂base G N
  rw [← integral_const_mul]
  apply integral_congr_ae
  filter_upwards with V
  have a : piece I.depth β true (I.closed.join U V) = piece I.depth β true U := by
    apply localize
    intro x hx
    simp [Slab.closed,Region.join,sew,tailMask,show 3 ≤ I.depth.r x from hx]
  have b : below ct β I q (I.closed.join U V) = below ct β I q ((ends I).join U V) := by
    apply below_eq
    intro x hx
    rcases hx.eq_or_lt with h|h
    · simp [Slab.closed,Region.join,ends,sew,tailMask,Split.wall,h]
    · simp [Slab.closed,Region.join,ends,sew,tailMask,Split.wall,not_le.mpr h,h.ne]
  rw [← pieces I.depth,a,mul_assoc,← b]
  rfl

theorem insert_mark : insertAt ct β I true = path I.depth β ct false * pred ct β I := by
  ext U
  have a := numerator ct β I true U
  have b := numerator ct β I false U
  rw [insert_one] at b
  simp only [markAt,Bool.false_eq_true,↓reduceIte,ContinuousMap.one_apply,mul_one] at b
  change _ = _ * (marginal I.depth (tailMask 3) (fun V => weight β V * markAt ct true V) U /
    marginal I.depth (tailMask 3) (weight β) U)
  rw [a,b]
  have z : 0 < piece I.depth β true U := Real.exp_pos _
  have p := path_pos I.depth β ct false U
  field_simp

#print axioms insert_one
#print axioms numerator
#print axioms insert_mark
end ObliqueWilson.Time.Transfer
