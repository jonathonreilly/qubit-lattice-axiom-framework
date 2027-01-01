import RadiusScreen

/-! One comparison at three times. Translating the pin around
the circle interchanges the roles of the near and distant planes. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

def Pin (N : ℕ) [NeZero N] (B d s : ℕ) (K δ : ℝ) : Prop :=
  Cuts β (planes N {0,B+d+s}) (planes N {0,B+d}) (planes N {0}) K δ

variable {B d s t a h : ℕ} {K δ : ℝ}

theorem wrapped (x : Site N) (p : h < N) (u : a < N) (r : N+t = h+a) :
    (x 2).val = a ↔ ((point h+x : Site N) 2).val = t := by
  rw [Information.shifted x p]
  have := (x 2).val_lt
  split <;> omega

theorem pair (p : h < N) (u : a < N) (r : N+t = h+a) :
    Triple.carries (point h) (planes N {0,a}) (planes N {h,t}) := by
  intro x
  have v := Triple.shift_plane (t:=h) (a:=0) x (by omega)
  rw [Nat.add_zero] at v
  simp only [Strip.has,mem_insert,mem_singleton]
  exact or_congr v (wrapped x p u r)

theorem around (per : N = 2*B) (r : h+d = B+t) (hi : h < N) (e : d+s < B)
    (w : Pin β N B d s K δ) :
    Cuts β (planes N {t,h}) (planes N {t+s,h}) (planes N {h}) (K+1) δ := by
  have c := Triple.shift_one (N:=N) (t:=h) (a:=0) (by omega)
  rw [Nat.add_zero] at c
  have l := pair (N:=N) (a:=B+d+s) (t:=t+s) hi (by omega) (by omega)
  have u := pair (N:=N) (a:=B+d) (t:=t) hi (by omega) (by omega)
  rw [show ({t,h} : Finset ℕ) = {h,t} by ext; simp [or_comm],
    show ({t+s,h} : Finset ℕ) = {h,t+s} by ext; simp [or_comm]]
  exact Radius.reverse β (transport β l u c w)

theorem along (fit : t+(B+d+s) < N) (w : Pin β N B d s K δ) :
    Cuts β (planes N {t,B+t+d+s}) (planes N {B+t+d,t}) (planes N {t}) K δ := by
  have c := Triple.shift_one (N:=N) (t:=t) (a:=0) (by omega)
  have l := Triple.shift_pair (N:=N) (t:=t) (a:=0) (b:=B+d+s) (by omega) fit
  have u := Triple.shift_pair (N:=N) (t:=t) (a:=0) (b:=B+d) (by omega) (by omega)
  simp only [Nat.add_zero,show t+(B+d+s)=B+t+d+s by omega,
    show t+(B+d)=B+t+d by omega] at l u c
  rw [show ({B+t+d,t} : Finset ℕ) = {t,B+t+d} by ext; simp [or_comm]]
  exact transport β l u c w

#print axioms around
#print axioms along
end ObliqueWilson.Time.Staple.Radius
