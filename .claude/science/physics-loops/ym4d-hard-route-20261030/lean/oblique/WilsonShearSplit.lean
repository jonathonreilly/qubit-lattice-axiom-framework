import WilsonShearHaar

/-! Split the Wilson action at the two site planes. Each purely
spatial wall face has half its weight on either side. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Wall
local notation "R" => Time.reflect (G:=G) (N:=N) 0
variable {B : ℕ}

def top (B : ℕ) (p : Face N) :=
  upper B p.val.1 p.val.2.1 ∧ upper B p.val.1 p.val.2.2

open scoped Classical in
def share (B : ℕ) (p : Face N) : ℝ :=
  if top B p then (if top B (Time.face 0 p) then 1/2 else 1) else 0

theorem cover (per : N = 2*B) (p : Face N) :
    top B p ∨ top B (Time.face 0 p) := by
  have := NeZero.pos N
  obtain ⟨⟨x,i,j⟩,h⟩ := p
  by_cases e : i = 2 ∨ j = 2
  · simp only [top,upper,Time.face,if_pos e,Pi.sub_apply,Pi.single_eq_same,
      rev,↓reduceIte,zero_add,zero_sub,val_back]
    omega
  have a := not_or.mp e
  by_cases z : x 2 = 0
  · left
    simp [top,upper,a.1,a.2,z]
    omega
  have k : 0 < (x 2).val := Nat.pos_of_ne_zero (by simpa using z)
  simp only [top,upper,Time.face,if_neg e,rev,↓reduceIte,zero_add,zero_sub,val_neg k]
  omega

theorem partition (per : N = 2*B) (p : Face N) :
    share B p + share B (Time.face 0 p) = 1 := by
  have h := cover per p
  unfold share
  rw [face_twice]
  split_ifs <;> first | norm_num1; done | tauto

theorem across_edge (per : N = 2*B) (x : Site N) {i j : Fin 4} (ne : i ≠ j)
    (a : upper B x i) (b : upper B x j) : upper B (x+Pi.single i 1) j := by
  by_cases e : i = 2
  · subst i
    simp [upper] at a
    have r : (x 2 + 1).val = (x 2).val+1 := by
      rw [show x 2 + 1 = ↑((x 2).val + 1:ℕ) by simp,ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
    simp only [upper,Pi.add_apply,Pi.single_eq_same,r]
    omega
  simpa [upper,Ne.symm e] using b

theorem on_top (per : N = 2*B) {p : Face N} (h : top B p) :
    reads B (fun U => YangMills.Wilson.energy G U p) := by
  obtain ⟨⟨x,i,j⟩,l⟩ := p
  change i < j at l
  change upper B x i ∧ upper B x j at h
  intro U V e
  simp only [YangMills.Wilson.energy,e x i h.1,e x j h.2,
    e _ _ (across_edge per x l.ne h.1 h.2),e _ _ (across_edge per x l.ne' h.2 h.1)]

def piece (B : ℕ) (U : Field G N) :=
  ∑ p, share B p * YangMills.Wilson.energy G U p

theorem piece_cont (B : ℕ) : Continuous (piece (N:=N) B) :=
  continuous_finsetSum _ fun p _ => continuous_const.mul (face_cont G ct p)

theorem piece_reads (per : N = 2*B) : reads B (piece (N:=N) B) := by
  intro U V e
  apply sum_congr rfl
  intro p _
  by_cases h : top B p
  · exact congrArg (share B p * ·) (on_top per h U V e)
  simp [share,h]

theorem join (per : N = 2*B) (U : Field G N) :
    piece B U + piece B (R U) = action G U := by
  let σ : Equiv.Perm (Face N) := ⟨Time.face 0,Time.face 0,face_twice 0,face_twice 0⟩
  let g := fun p => share B p * YangMills.Wilson.energy G (R U) p
  unfold piece
  rw [← show ∑ p, g (Time.face 0 p) = ∑ p, share B p * YangMills.Wilson.energy G (R U) p from
    Equiv.sum_comp σ g,← sum_add_distrib]
  apply sum_congr rfl
  intro p _
  simp only [g,energy_rev 0 (su_symm 2 (by decide)) (su_cyclic 2 (by decide)),face_twice,
    ← add_mul,partition per,one_mul]

theorem positive (per : N = 2*B) {f : Field G N → ℝ} (h : reads B f) (cf : Continuous f) :
    0 ≤ ∫ U, f U * f (R U) ∂law G N β := by
  let g := fun U => Real.exp (-β * piece B U) * f U
  have c : Continuous g :=
    (Real.continuous_exp.comp (continuous_const.mul (piece_cont B))).mul cf
  have k : reads B g := fun U V e => by simp only [g,piece_reads per U V e,h U V e]
  have eq (U : Field G N) : weight β U * (f U * f (R U)) = g U * g (R U) := by
    rw [weight,← join per,mul_add,Real.exp_add]
    unfold g
    ring
  rw [law_int ct]
  simp_rw [eq]
  rw [haar_square per k c]
  exact div_nonneg (integral_nonneg fun _ => sq_nonneg _)
    (integral_nonneg fun _ => (Real.exp_pos _).le)

#print axioms join
#print axioms positive
end Wall
end ObliqueWilson.Time.Shear
