import WilsonStarLimit

/-!
Two conditional laws agree when the exterior agrees at the
origins incident to affected plaquettes. This cancels the remote
action in both integrals, without discarding a null set.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Local.Star.Closed
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N]

theorem law_local (i : Site N) (β : ℝ) (f g : Field G N → ℝ) (U W : Field G N)
    (near : ∀ x ∈ nbr i, U x = W x) (agree : ∀ V, f (put i U V) = g (put i W V)) :
    avg i β f U = avg i β g W := by
  have e (V : Field G N) : delta i U V = delta i W V := by
    rw [expand,expand]
    apply sum_congr rfl
    intro p hp
    have eq (k : Site N) (hk : k ∈ dst p.val.1) : U k = W k :=
      near k (mem_biUnion.mpr ⟨_,(mem_filter.mp hp).2,hk⟩)
    rw [read_face p eq,read_face p (U := put i U V) (V := put i W V) (by
      intro k hk
      simp [put,eq k hk])]
  let r := Real.exp (-β * (action G U - action G W))
  have w (V : Field G N) : weight β (put i U V) = r * weight β (put i W V) := by
    unfold weight r
    rw [← Real.exp_add]
    congr 1
    have a := e V
    unfold delta at a
    linear_combination β*a
  simp only [avg,w,agree,mul_assoc,integral_const_mul]
  exact mul_div_mul_left _ _ (Real.exp_pos _).ne'

def zone (x : Site N) : Prop := level x = 0 ∧ x 2 ≠ -2
instance zoneDec (x : Site N) : Decidable (zone x) := by unfold zone; infer_instance

def data (z c : G.Carrier) : Field G N := fun x a =>
  if zone x then c else if x 2 = -2 ∧ x 0 ≠ 0 ∧ a = 2 then z⁻¹ else 1

def slab (c : G.Carrier) (x : Site N) : G.Carrier :=
  if level x = 1 ∨ level x = 2 then c⁻¹ else 1

omit [NeZero N] in
theorem step_values {x : Site N} (h : x ∈ nbr 0)
    (p : Site N → ZMod N) (base : p 0 = 0)
    (inc : ∀ y a, p (y+tip N a) = p y ∨ p (y+tip N a) = p y + 1) :
    p x = -1 ∨ p x = 0 ∨ p x = 1 := by
  obtain ⟨y,hy,hx⟩ := mem_biUnion.mp h
  have t : p y = -1 ∨ p y = 0 := by
    rcases mem_insert.mp hy with rfl|h
    · exact Or.inr base
    obtain ⟨a,_,rfl⟩ := mem_image.mp h
    have e := inc (0-tip N a) a
    rw [sub_add_cancel,base] at e
    exact e.elim (fun v => Or.inr v.symm) (fun v => Or.inl (eq_neg_of_add_eq_zero_left v.symm))
  rcases mem_insert.mp hx with rfl|h
  · exact t.elim Or.inl (fun q => Or.inr (Or.inl q))
  obtain ⟨a,_,rfl⟩ := mem_image.mp h
  change p (y + tip N a) = _ ∨ p (y + tip N a) = _ ∨ p (y + tip N a) = _
  rcases inc y a with v|v <;> rcases t with b|b <;> simp [v,b]

omit [NeZero N] in
theorem nonzero (size : 4 ≤ N) : (2 : ZMod N) ≠ 0 ∧ (3 : ZMod N) ≠ 0 := by
  have l (n : ℕ) (hn : 0 < n) (lt : n < N) : (n : ZMod N) ≠ 0 := by
    intro h
    have e := congrArg ZMod.val h
    rw [ZMod.val_natCast,Nat.mod_eq_of_lt lt,ZMod.val_zero] at e
    omega
  exact ⟨by simpa using l 2 (by decide) (by omega),by simpa using l 3 (by decide) (by omega)⟩

omit [NeZero N] in
theorem near_data (size : 4 ≤ N) (z c : G.Carrier) (x : Site N) (h : x ∈ nbr 0) :
    data (G := G) z c x = gauge (slab (G := G) c) 1 x := by
  have : Fact (1 < N) := ⟨by omega⟩
  obtain ⟨two,three⟩ := nonzero size
  have a : (-1 : ZMod N) ≠ 2 := fun e => three (by linear_combination -e)
  have b : (-1 : ZMod N) ≠ 1 := fun e => two (by linear_combination -e)
  have m : x 2 ≠ -2 := by
    have p := step_values h (fun y => y 2) rfl (by
      intro y j
      by_cases t : (2:Fin 4) = j <;> simp [tip,t])
    intro e
    rcases p with f|f|f
    · exact one_ne_zero (α := ZMod N) (by linear_combination e-f)
    · exact two (by linear_combination e-f)
    · exact three (by linear_combination e-f)
  funext j
  have p := step_values h level (by simp [level]) (fun y i => Or.inr (level_step y i))
  rcases p with f|f|f <;>
    simp [data,zone,Fold.gauge,slab,level_step,f,m,a,b,two.symm,show (1:ZMod N)+1=2 by ring]

#print axioms law_local
#print axioms near_data
end ObliqueWilson.Local.Star.Closed
