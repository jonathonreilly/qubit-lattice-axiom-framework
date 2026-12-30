import WilsonResponseLaw

/-! One local dual observable for each plaquette. -/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ) (d : Step) (p : Face N)
attribute [local instance] countable prob

def atMove (j : Fin 4) (s u : Bool) (f : Obs G N) : Obs G N :=
  ⟨fun U => f (turn d p j s u U) * coord (loop p U) j,
    (f.continuous.comp (turn_cont d p j s u)).mul (comp_cont p j)⟩

def diff (f : Bool → Bool → Obs G N) :=
  f true true - f true false - (f false true - f false false)

def probe : Obs G N := -∑ j, diff (part β d p j)

def readout (f : Obs G N) : Obs G N := -∑ j, diff (fun s u => atMove d p j s u f)

theorem dual (f : Obs G N) :
    test (law G N β) (probe β d p) f = test (law G N β) 1 (readout d p f) := by
  let μ := law G N β
  have a (j : Fin 4) (s u : Bool) :
      test μ f (part β d p j s u) = test μ 1 (atMove d p j s u f) := by
    rw [symmetry,transfer]
    change _ = ∫ U, atMove d p j s u f U * (1 : Obs G N) U ∂μ
    simp only [atMove,ContinuousMap.coe_mk,ContinuousMap.one_apply,mul_one]
    rfl
  rw [symmetry]
  change test μ f _ = test μ 1 _
  simp only [probe,readout,diff,map_neg,map_sum,map_sub,a]

omit [NeZero N] in
theorem eval (f : Obs G N) (U : Field G N) :
    readout d p f U = -∑ j, (f (turn d p j true true U) - f (turn d p j true false U) -
      (f (turn d p j false true U) - f (turn d p j false false U))) * coord (loop p U) j := by
  simp only [readout,diff,ContinuousMap.neg_apply,ContinuousMap.sum_apply,
    ContinuousMap.sub_apply,atMove,ContinuousMap.coe_mk,sub_mul]

theorem blind {f : Obs G N}
    (h : ∀ U V, Local.agreeOff p.val.1 U V → f U = f V) :
    test (law G N β) (probe β d p) f = 0 := by
  have r : readout d p f = 0 := by
    ext U
    have e (j : Fin 4) (s u : Bool) :
        f (turn d p j s u U) = f U := (h _ _ (unchanged d p j s u U)).symm
    simp only [eval,e,sub_self,zero_mul,sum_const_zero,neg_zero,ContinuousMap.zero_apply]
  rw [dual,r,map_zero]

def face (q : Face N) : Obs G N := ⟨fun U => energy G U q, face_cont G ct q⟩

omit [NeZero N] in
theorem read_face (hn : 2 ≤ N) (q : Face N) (U : Field G N) :
    readout d p (face q) U = if q = p then 4*d.y^2 else 0 := by
  rw [eval]
  have h (j : Fin 4) := change d p j hn U q
  simp only [face,ContinuousMap.coe_mk,turn,h]
  by_cases e : q = p
  · simp only [e,↓reduceIte,neg_mul]
    simp only [mul_assoc,← sq,← mul_sum,norm,sum_neg_distrib,neg_neg,mul_one]
  simp [e]

theorem biorthogonal (hn : 2 ≤ N) (q : Face N) :
    test (law G N β) (probe β d p) (face q) = if q = p then 4*d.y^2 else 0 := by
  rw [dual]
  change (∫ U, readout d p (face q) U * (1 : Obs G N) U ∂law G N β) = _
  simp only [read_face d p hn,ContinuousMap.one_apply,mul_one,integral_const,
    probReal_univ,one_smul]

theorem two (μ : Measure (Field G N)) [IsFiniteMeasure μ] (f g : Obs G N)
    {a : ℝ} (x : test μ f f ≤ a) (y : test μ g g ≤ a) :
    test μ (f+g) (f+g) ≤ 4*a ∧ test μ (f-g) (f-g) ≤ 4*a := by
  let Q := Wave.square μ
  have h : Q.q (f+g) + Q.q (f-g) = 2 * Q.q f + 2 * Q.q g := by
    linarith only [Q.para f g]
  change Q.q f ≤ a at x
  change Q.q g ≤ a at y
  change Q.q _ ≤ _ ∧ Q.q _ ≤ _
  constructor <;> linarith only [h,x,y,Q.pos (f+g),Q.pos (f-g)]

theorem probe_bound (hn : 2 ≤ N) :
    test (law G N β) (probe β d p) (probe β d p) ≤ 256*price β d := by
  let μ := law G N β
  let f := fun j => diff (part β d p j)
  have b (j : Fin 4) : test μ (f j) (f j) ≤ 4*(4*price β d) := by
    have k (s) := (two μ _ _ (moment β d p j s true hn) (moment β d p j s false hn)).2
    exact (two μ _ _ (k true) (k false)).2
  have z := (two μ _ _ (two μ _ _ (b 0) (b 1)).1 (two μ _ _ (b 2) (b 3)).1).1
  change test μ (-∑ j, f j) (-∑ j, f j) ≤ _
  rw [map_neg,symmetry,map_neg,neg_neg,Fin.sum_univ_four,add_assoc (f 0 + f 1)]
  exact z.trans_eq (by ring)

#print axioms probe_bound
#print axioms dual
#print axioms blind
#print axioms biorthogonal
end ObliqueWilson.Response
