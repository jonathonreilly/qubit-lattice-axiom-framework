import WilsonSliceAppend

/-!
Measure displacements in pairs of sites. Use the original right
wall as reference time. No translation across a periodic seam is
needed in the iteration.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split

variable {G : GaugeModel} {N : ℕ} [NeZero N]
  [SecondCountableTopology G.Carrier] (ct : Continuous G.normalizedRealTrace)
  (s : SymmTrace G) (cy : Cyclic G) (β : ℝ) (I : Slab N)

def space (i : ℕ) := I.b+2*i+3 ≤ N

scoped instance (i : ℕ) : Decidable (space I i) := by unfold space; infer_instance

def extend (i : ℕ) (h : space I i) : Slab N :=
  ⟨I.a,I.b+2*i,I.left,by have := I.span; omega,h⟩

def strip (i k : ℕ) (kp : 0 < k) (h : space I (i+k)) : Slab N :=
  ⟨I.b+2*i,I.b+2*(i+k),by have := I.left; have := I.span; omega,by omega,h⟩

def raw (q : Bool) (i : ℕ) : Obs G N :=
  if h : space I i then lowerPath ct β I.b (extend I i h) q else 0

def segment (k : ℕ) : PairKernel G N :=
  if h : 0 < k ∧ space I (0+k) then kernel ct β I.b (strip I 0 k h.1 h.2) else 0

theorem raw_eq (q : Bool) {i : ℕ} (h : space I i) :
    raw ct β I q i = lowerPath ct β I.b (extend I i h) q := by rw [raw,dif_pos h]

omit [NeZero N] in
theorem zero : space I 0 := by
  simpa [space] using I.right

theorem raw_zero (q : Bool) : raw ct β I q 0 = insertAt ct β I q := by
  rw [raw_eq ct β I q (zero I),show extend I 0 _ = I by simp [extend],lower_here]

theorem segment_pos (k : ℕ) : 0 ≤ segment ct β I k := by
  unfold segment
  split
  · intro p
    exact (path_pos _ β ct true _).le
  · exact le_rfl

include s cy

theorem take {k i : ℕ} (kp : 0 < k) (h : space I (i+k)) (q : Bool) :
    operate I.b (segment ct β I k) (raw ct β I q (i+k)) = raw ct β I q i := by
  have z : 0 < k ∧ space I (0+k) := ⟨kp,by unfold space at *; omega⟩
  have fi : space I i := by unfold space at *; omega
  have e := same_kernel (strip I 0 k z.1 z.2) (strip I i k kp h) ct s cy β I.b k
    (by simp [strip]) (by simp only [strip]; omega) ⟨I.b+i,by simp only [strip]; omega⟩
  rw [segment,dif_pos z,e,raw_eq ct β I q h,raw_eq ct β I q fi]
  refine append ct β I.b (extend I i fi) (strip I i k kp h) (extend I (i+k) h)
    ⟨rfl,rfl,rfl⟩ ?_ ?_ q
  · change I.a < I.b
    have := I.span
    omega
  · have := I.right
    omega

theorem symmetric {k : ℕ} (f g : Obs G N) :
    dot β (operate I.b (segment ct β I k) f) g = dot β f (operate I.b (segment ct β I k) g) := by
  unfold segment
  split
  · apply Transfer.adjoint ct s cy β I.b _ (by have := I.right; omega) (k:=k)
    simp [strip]
  · have z (v : Obs G N) : operate I.b 0 v = 0 := by
      ext U
      change (∫ V, (0:ℝ) * v (changeAt I.b U V) ∂base G N) = 0
      simp
    rw [z,z,sym,map_zero,map_zero]

#print axioms segment_pos
#print axioms take
#print axioms symmetric
end ObliqueWilson.Time.Transfer
