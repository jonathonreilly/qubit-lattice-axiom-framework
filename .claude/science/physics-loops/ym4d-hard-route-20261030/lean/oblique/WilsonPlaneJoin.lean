import WilsonPlaneReverse

/-!
Price a local change of density at the junction of two strips.
A perturbation is admissible when its Haar integral with the
strip weight and terminal test is unchanged at each initial field.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Junction
open Fold Wave Split Strip

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

def cut (A B : Slab N) (eq : A.b = B.a) : Diagram N where
  E := one N A.b
  D := A.closed
  A := B.closed
  B := block N 0 N
  ed := last A
  ea := by rw [eq]; exact start B
  ab x _ := by rw [in_block]; simpa using (x 2).val_lt
  db x _ := by rw [in_block]; simpa using (x 2).val_lt
  meet x h k := by
    rw [Slab.in_closed] at h k
    rw [has]
    omega

def fee (ct : Continuous G.normalizedRealTrace) (β : ℝ) (L : Slab N) (g : Obs G N) :=
  bulk L ct β + meanLog β g - meanLog β (send ct β L g)

def admissible (L : Slab N) (g v : Obs G N) :=
  (one N L.a).avg (part L.depth ct β true * g * v) = send ct β L g

def logs (f : Obs G N) (p : ∀ U, 0 < f U) : Obs G N :=
  ⟨fun U => Real.log (f U),f.continuous.log (fun U => (p U).ne')⟩

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem log_kept (R : Region N) {f : Obs G N} (k : R.reads f) (p : ∀ U, 0 < f U) :
    R.reads (logs f p) := fun U V => congrArg Real.log (k U V)

theorem fee_join (L A B : Slab N) (l : L.a = A.a) (r : L.b = B.b) (e : A.b = B.a)
    {g : Obs G N} (hg : (one N L.b).reads g) :
    fee ct β L g = fee ct β A (send ct β B g) + fee ct β B g := by
  let := probability (N := N) G ct β
  have join : part L.depth ct β true = part A.depth ct β true * part B.depth ct β true := by
    ext U
    exact join_pieces L A B l r e β U
  have q : bulk L ct β = bulk A ct β + bulk B ct β := by
    change meanLog β (part L.depth ct β true) = _
    rw [join,log_mul β (fun _ => Real.exp_pos _) (fun _ => Real.exp_pos _)]
    rfl
  unfold fee
  rw [q,chain ct β L A B l r e hg]
  ring

theorem cost_join (L A B : Slab N) (l : L.a = A.a) (r : L.b = B.b) (e : A.b = B.a)
    {g : Obs G N} (hg : (one N L.b).reads g) (pg : ∀ U, 0 < g U)
    (v h : Obs G N) (ok : admissible ct β L g v) (pos : ∀ U, 0 < v U)
    (lo : ∀ U, h U ≤ Real.log (v U)) :
    fee ct β L g + trial (cut A B e) ct β h ≤
      rise ct β N (A.b-A.a) + rise ct β N (B.b-B.a) := by
  let := probability (N := N) G ct β
  let m := cut A B e
  let R := one N L.a
  have sub : R.sub m.D := by unfold R; rw [l]; exact start A
  let a := part A.depth ct β true
  let b := part B.depth ct β true
  let pa : ∀ U, 0 < a U := fun _ => Real.exp_pos _
  let pb : ∀ U, 0 < b U := fun _ => Real.exp_pos _
  have join : part L.depth ct β true = a * b := by
    ext U
    exact join_pieces L A B l r e β U
  have qa : m.D.reads a := kept ct β A
  have qb : m.A.reads b := kept ct β B
  have qg : m.A.reads g := by rw [r] at hg; exact (one N B.b).reads_mono _ (last B) hg
  let f := part L.depth ct β true * g * v
  have p : ∀ U, 0 < f U := fun U => mul_pos (mul_pos (Real.exp_pos _) (pg U)) (pos U)
  have x := pay m ct β R sub f (logs a pa + logs b pb + logs g pg + h) p (fun U => by
    simp only [f,join,ContinuousMap.mul_apply,ContinuousMap.add_apply,logs,ContinuousMap.coe_mk]
    rw [Real.log_mul (mul_pos (mul_pos (pa U) (pb U)) (pg U)).ne' (pos U).ne',
      Real.log_mul (mul_pos (pa U) (pb U)).ne' (pg U).ne',Real.log_mul (pa U).ne' (pb U).ne']
    exact add_le_add le_rfl (lo U))
  have ca := A.span
  have rb := B.right
  have cb := B.span
  have eq (i : ℕ) (hi : i+1 < N) : (one N i).entropy ct β = J ct β N 1 :=
    Information.linear ct β i 1 (by omega) (by omega) (fun x => in_block x _ _)
  have z : R.avg f = send ct β L g := ok
  rw [map_add,map_add,map_add,left m ct β (log_kept _ qa pa),
    right m ct β (log_kept _ qb pb),right m ct β (log_kept _ qg pg),z] at x
  change meanLog β a + meanLog β b + meanLog β g + trial m ct β h - _ ≤
    A.closed.entropy ct β + B.closed.entropy ct β - (one N A.b).entropy ct β -
      (one N L.a).entropy ct β at x
  rw [Slab.count,Slab.count,eq A.b (by omega),eq L.a (by omega)] at x
  change meanLog β (part L.depth ct β true) + meanLog β g - _ + _ ≤ _
  rw [join,log_mul β pa pb]
  unfold rise
  linarith only [x]

#print axioms fee_join
#print axioms cost_join
end ObliqueWilson.Time.Information.Junction
