import WilsonTransport

/-!
Moving the cut by one wall changes the pushforward only on
tests that see that wall. Differences crossing odd walls are
orthogonal in the Wilson inner product for any even-wall source.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  (K : ℕ → Bool) (b : ℕ)

structure Grid (K : ℕ → Bool) (b : ℕ) : Prop where
  pos : 0 < b
  keep : ∀ j, K (j*b)

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem Grid.sub {K : ℕ → Bool} {b : ℕ} (h : Grid K b) (a r : ℕ)
    (hr : walls b a r) : K r := by
  classical
  obtain ⟨j,rfl⟩ := of_decide_eq_true (p := ∃ j : ℕ, r = (a+2*j)*b) hr
  exact h.keep _

def send (f : Obs G N) (j : ℕ) := move d ct β K (j*b) f

def edge (f : Obs G N) (j : ℕ) :=
  send d ct β K b f (2*j+1) - send d ct β K b f (2*j)

def flow (f : Obs G N) (n : ℕ) :=
  (2:ℝ) • f + ∑ j ∈ range n, edge d ct β K b f j

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem same_flips (bp : 0 < b) {a j k : ℕ} {g : Obs G N}
    (hg : Kept d (walls b a) g) (eq : ∀ l, a+2*l ≤ j ↔ a+2*l ≤ k)
    (U : Field G N) : g (flip d (j*b) U) = g (flip d (k*b) U) := by
  rw [← hg (flip d (j*b) U) U,← hg (flip d (k*b) U) U]
  congr 1
  funext x
  by_cases h : walls b a (d.r x)
  · classical
    obtain ⟨l,hl⟩ := of_decide_eq_true (p := ∃ l : ℕ, d.r x = (a+2*l)*b) h
    simp only [sew,h,↓reduceIte]
    simp only [Fold.flip,hl,mul_le_mul_iff_of_pos_right bp,eq]
  · simp [sew,h]

variable [IsProbabilityMeasure (law G N β)] {K b} (h : Grid K b)
  {f : Obs G N} (hf : Kept d (walls b 0) f)
include h hf

theorem edge_test (j : ℕ) {g : Obs G N} (hg : Kept d K g)
    (eq : ∀ U, g (flip d ((2*j+1)*b) U) = g (flip d (2*j*b) U)) :
    test (law G N β) g (edge d ct β K b f j) = 0 := by
  have hk := Kept.mono d hf (h.sub 0)
  rw [edge,map_sub,send,send,move_test d ct β K (h.keep _) hk hg,
    move_test d ct β K (h.keep _) hk hg]
  simp only [eq,sub_self]

theorem edge_even (j : ℕ) {g : Obs G N} (hg : Kept d (walls b 0) g) :
    test (law G N β) g (edge d ct β K b f j) = 0 :=
  edge_test d ct β h hf j (Kept.mono d hg (h.sub 0))
    (same_flips d b h.pos hg (fun _ => by omega))

variable (symm : SymmTrace G)
include symm

theorem edge_cross {j k : ℕ} (ne : j ≠ k) :
    test (law G N β) (edge d ct β K b f k) (edge d ct β K b f j) = 0 := by
  have hk := Kept.mono d hf (h.sub 0)
  have a (l : ℕ) (e : 2*k ≤ l) (e' : l ≤ 2*k+1) :
      test (law G N β) (send d ct β K b f l) (edge d ct β K b f j) = 0 := by
    apply edge_test d ct β h hf j (move_keep d ct β K (h.keep l) hk)
    intro U
    have neq (z : ℕ) (a₁ : 2*j ≤ z) (a₂ : z ≤ 2*j+1) : l*b ≠ z*b :=
      fun e₁ => (show l ≠ z by omega) (Nat.eq_of_mul_eq_mul_right h.pos e₁)
    have same := same_flips d b h.pos (j := 2*j+1) (k := 2*j) hf (fun _ => by omega)
      (flip d (l*b) U)
    simp only [move,ContinuousMap.mul_apply,ContinuousMap.comp_apply,ContinuousMap.coe_mk,
      ratio_other d ct β K symm (h.keep l) (h.keep _) (neq (2*j+1) (by omega) le_rfl),
      ratio_other d ct β K symm (h.keep l) (h.keep _) (neq (2*j) le_rfl (by omega))]
    rw [flip_comm d (l*b),flip_comm d (l*b),same]
  let μ := law G N β
  let E := edge d ct β K b f j
  let t := send d ct β K b f
  change test μ (t (2*k+1)-t (2*k)) E = 0
  rw [symmetry,map_sub,symmetry μ E (t (2*k+1)),symmetry μ E (t (2*k)),
    a (2*k+1) (by omega) le_rfl,a (2*k) le_rfl (by omega),sub_zero]

#print axioms edge_even
#print axioms edge_cross
end ObliqueWilson.Wave
