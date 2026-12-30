import WilsonResponseSpin
import WilsonLocal

/-!
A mixed difference of two outgoing link moves sees exactly
one elementary face, also on the period-two torus.
-/
noncomputable section
open YangMills.Wilson Finset
namespace ObliqueWilson.Response

open Overlap.Two
abbrev FieldN (N : ℕ) := Site N → Fin 4 → SU
variable {N : ℕ} (d : Step) (p : Face N) (j : Fin 4)

def leg (s u : Bool) (a : Fin 4) : SU :=
  if a = p.val.2.1 then spin d (fst j) s
  else if a = p.val.2.2 then spin d (snd j) u else 1

def moves (s u : Bool) : FieldN N :=
  fun x a => if x = p.val.1 then leg d p j s u a else 1

def twist (s u : Bool) (U : FieldN N) : FieldN N := moves d p j s u * U

theorem twist_cont (s u : Bool) : Continuous (twist d p j s u) :=
  continuous_const.mul continuous_id

@[simp] theorem undo (s u : Bool) (U : FieldN N) :
    twist d p j (!s) (!u) (twist d p j s u U) = U := by
  funext x a
  simp only [twist,Pi.mul_apply,moves,leg,← mul_assoc]
  by_cases hx : x = p.val.1
  · by_cases h : a = p.val.2.1
    · simp [hx,h,← inverse]
    by_cases k : a = p.val.2.2 <;> simp only [if_pos hx,if_neg h] <;> simp [k,← inverse]
  simp [hx]

theorem unchanged (s u : Bool) (U : FieldN N) :
    Local.agreeOff (G := G) p.val.1 U (twist d p j s u U) := by
  intro x hx
  funext a
  simp [twist,moves,hx]

def loop (U : FieldN N) : SU :=
  let (x,a,b) := p.val
  U x a * U (x+Pi.single a 1) b * (U (x+Pi.single b 1) a)⁻¹ * (U x b)⁻¹

theorem energy_eq (U : FieldN N) : energy G U p = 1-τ (loop p U) := rfl

theorem cyc (a b : SU) : τ (a*b) = τ (b*a) := Fold.su_cyclic 2 (by decide) a b

theorem one_ne (hn : 2 ≤ N) : (1 : ZMod N) ≠ 0 := by
  have : NeZero N := ⟨by omega⟩
  intro e
  have h := ZMod.val_natCast N 1
  rw [Nat.cast_one,e,ZMod.val_zero,Nat.mod_eq_of_lt (by omega)] at h
  omega

theorem next_ne (hn : 2 ≤ N) (x : Site N) (a : Fin 4) : x + Pi.single a 1 ≠ x := by
  intro h
  have t := congrFun h a
  simp [one_ne hn] at t

theorem two_ne (hn : 2 ≤ N) (x : Site N) {a b : Fin 4} (h : a < b) :
    x + Pi.single a 1 ≠ x + Pi.single b 1 := by
  intro e
  have t := congrFun e a
  simp [h.ne,one_ne hn] at t

theorem hit (hn : 2 ≤ N) (s u : Bool) (U : FieldN N) :
    τ (loop p (twist d p j s u U)) = both d j s u (loop p U) := by
  obtain ⟨⟨x,a,b⟩,ab⟩ := p
  change a < b at ab
  simp only [loop,twist,moves,leg,Pi.mul_apply,ab.ne',next_ne hn,↓reduceIte,one_mul,
    mul_inv_rev,both,← mul_assoc]
  rw [cyc _ (spin d (snd j) u)⁻¹]
  simp only [mul_assoc]

structure Single (v : ℝ) (f : Bool → Bool → ℝ) : Prop where
  cancel : f true true - f true false - (f false true - f false false) = 0
  cost : ∀ s u, |2*v - f s u - f (!s) (!u)| ≤ 8*(1-d.x)

theorem fixed (v : ℝ) : Single d v (fun _ _ => v) := by
  refine ⟨by ring,fun s u => ?_⟩
  rw [show 2*v-v-v=0 by ring,abs_zero]
  linarith only [d.hi]

theorem one_leg (a : Fin 4) (t : SU) (f : Bool → Bool → ℝ)
    (e : ∀ s u, f s u = τ (leg d p j s u a * t)) : Single d (τ t) f := by
  by_cases h : a = p.val.2.1
  · refine ⟨by simp [e,leg,h],fun s u => ?_⟩
    simp only [e,leg,h,↓reduceIte]
    exact (single_cost d _ _ _).trans (by linarith only [d.hi])
  by_cases k : a = p.val.2.2
  · refine ⟨by simp only [e,leg,if_neg h,if_pos k,sub_self],fun s u => ?_⟩
    simp only [e,leg,if_neg h,if_pos k]
    exact (single_cost d _ _ _).trans (by linarith only [d.hi])
  have t0 : f = (fun _ _ => τ t) := by funext s u; simp [e,leg,h,k]
  rw [t0]
  exact fixed d _

#print axioms undo
#print axioms hit
#print axioms one_leg
end ObliqueWilson.Response
