import Std

/- Independent arithmetic path for the Maxwell constant. Jet fields are
   the value, two first derivatives and the mixed derivative at w=0.
   Axes 1 and 2 in space, time index 0. Strip one common pi^(-4).
   This does not prove a field or covariance identity. -/
namespace Free2533

structure Jet where
  v : Int
  x : Int
  y : Int
  xy : Int

def plus (a b : Jet) : Jet :=
  ⟨a.v+b.v,a.x+b.x,a.y+b.y,a.xy+b.xy⟩
def minus (a b : Jet) : Jet :=
  ⟨a.v-b.v,a.x-b.x,a.y-b.y,a.xy-b.xy⟩
def prod (a b : Jet) : Jet :=
  ⟨a.v*b.v, a.x*b.v+a.v*b.x, a.y*b.v+a.v*b.y,
   a.xy*b.v+a.v*b.xy+a.x*b.y+a.y*b.x⟩
def kr (a b : Nat) : Int := if a = b then 1 else 0
def leg (r s a : Nat) : Jet := ⟨kr 0 a, kr r a, kr s a, 0⟩

/- Reflection, acting on each of two form indices. -/
def reflEntry (r s a b : Nat) : Jet :=
  minus ⟨kr a b,0,0,0⟩ (prod ⟨2,0,0,-4*kr r s⟩ (prod (leg r s a) (leg r s b)))
def form (r s a b c d : Nat) : Jet :=
  minus (prod (reflEntry r s a c) (reflEntry r s b d))
        (prod (reflEntry r s a d) (reflEntry r s b c))

/- Both cross-pairings, independently summing both spectator indices. -/
def wick (r s i j l m : Nat) : Jet :=
  plus (prod (form r s 0 l 0 m) (form r s i l j m))
       (prod (form r s 0 l j m) (form r s i l 0 m))
def spatial (i : Nat) : List Nat := [1,2,3].filter (fun j => j != i)
def shear (r s i j : Nat) : Jet :=
  prod ⟨1,0,0,-8*kr r s⟩
    ((spatial i).foldl (fun row l =>
      (spatial j).foldl (fun t m => plus t (wick r s i j l m)) row) ⟨0,0,0,0⟩)
def mixed (r s i j : Nat) : Int := (shear r s i j).xy
def curl (i j : Nat) : Int :=
  mixed i i j j + mixed j j i i - mixed i j j i - mixed j i i j

set_option maxHeartbeats 1000000
theorem contractions :
    (shear 1 1 2 2).v = -2 ∧ mixed 1 1 2 2 = 24 ∧ mixed 1 2 2 1 = 12 := by
  decide +kernel
#print axioms contractions

theorem curlSum : curl 1 2 + curl 1 3 + curl 2 3 = 72 := by
  decide +kernel
#print axioms curlSum

/- Logical bookkeeping. The inputs to a dispatch decision require a
   substantive nonauthor check. Nothing below assigns factual verdicts. -/
def weaker {α : Type} (O W : α → Prop) : Prop :=
  (∀ x, O x → W x) ∧ (∃ x, W x ∧ ¬ O x)
theorem noEquivalent {α : Type} (O W : α → Prop) (h : ∀ x, W x → O x) :
    ¬ weaker O W := by
  rintro ⟨_,x,hw,hn⟩
  exact hn (h x hw)
#print axioms noEquivalent

def roundsEnd (rounds : Nat) (bandLemma : Prop) : Prop := 2 ≤ rounds ∧ ¬ bandLemma
theorem afterSecond (n : Nat) (gate : 2 ≤ n) (bandLemma : Prop) :
    roundsEnd n bandLemma ↔ ¬bandLemma :=
  ⟨fun h => h.2,fun h => ⟨gate,h⟩⟩
#print axioms afterSecond

def mayRepair (checked k2 k3 change survives use unused : Prop) : Prop :=
  checked ∧ (k2 ∨ k3) ∧ change ∧ survives ∧ use ∧ unused
theorem noRepairForOpenAlone (checked change survives use unused : Prop) :
    ¬mayRepair checked False False change survives use unused := by
  intro h
  exact h.2.1.elim id id
#print axioms noRepairForOpenAlone

theorem unverifiedDoesNotKill (k2 k3 change survives use unused : Prop) :
    ¬mayRepair False k2 k3 change survives use unused := fun h => h.1
#print axioms unverifiedDoesNotKill

end Free2533
