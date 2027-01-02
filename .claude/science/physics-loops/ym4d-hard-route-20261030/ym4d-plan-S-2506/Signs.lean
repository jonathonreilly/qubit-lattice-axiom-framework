import Std

/- Standalone checks for row 2506. The three definitions below specialize the
   recurrences of YM/MS/Koszul.lean:27,36-38 and KoszulAllocate.lean:23-25
   to integer weights. The file does not import the November release. -/
namespace Row2506
variable {A : Type}

def cross (p q : Bool) : Int := if p && q then -1 else 1

def degree (p : A → Bool) : List A → Bool
  | [] => false
  | x :: w => (p x).xor (degree p w)

def scatter (p : A → Bool) : List A → (List A → List A → Int) → Int
  | [], f => f [] []
  | i :: w, f => scatter p w (fun l r =>
      f (i :: l) r + cross (p i) (degree p l) * f l (i :: r))

-- A tagged position goes right if its tag is true.
def allocations : List A → List (List (A × Bool))
  | [] => [[]]
  | i :: w => (allocations w).map ((i, false) :: ·) ++
              (allocations w).map ((i, true) :: ·)

def lefts : List (A × Bool) → List A
  | [] => []
  | (i,false) :: w => i :: lefts w
  | (_,true) :: w => lefts w

def rights : List (A × Bool) → List A
  | [] => []
  | (_,false) :: w => rights w
  | (i,true) :: w => i :: rights w

def oddCount (p : A → Bool) : List A → Nat
  | [] => 0
  | x :: w => if p x then oddCount p w + 1 else oddCount p w

-- Count all right-before-left pairs of odd positions.
def inversions (p : A → Bool) : List (A × Bool) → Nat
  | [] => 0
  | (_,false) :: w => inversions p w
  | (i,true) :: w => inversions p w + if p i then oddCount p (lefts w) else 0

def sgn : Nat → Int
  | 0 => 1
  | n+1 => -sgn n

theorem sign_add (a b : Nat) : sgn (a+b) = sgn a * sgn b := by
  induction b with
  | zero => simp [sgn]
  | succ b ih => rw [Nat.add_succ, sgn, ih, sgn, Int.mul_neg]
#print axioms sign_add

theorem sign_count (p : A → Bool) (w : List A) :
    sgn (oddCount p w) = cross true (degree p w) := by
  induction w with
  | nil => rfl
  | cons a w ih =>
    cases ha : p a <;> cases hw : degree p w <;>
      simp [oddCount, ha, sgn, ih, hw, degree, cross]
#print axioms sign_count

def term (p : A → Bool) (f : List A → List A → Int) (x : List (A × Bool)) :=
  sgn (inversions p x) * f (lefts x) (rights x)

theorem head_step (p : A → Bool) (i : A) (f : List A → List A → Int)
    (x : List (A × Bool)) :
    term p (fun l r => f (i::l) r + cross (p i) (degree p l) * f l (i::r)) x =
    term p f ((i,false)::x) + term p f ((i,true)::x) := by
  cases h : p i <;>
    simp [term, lefts, rights, inversions, h, sign_add, sign_count,
          Int.mul_add, Int.mul_assoc, cross]
#print axioms head_step

theorem sums_add {X : Type} (xs : List X) (f g : X → Int) :
    (xs.map (fun x => f x + g x)).sum = (xs.map f).sum + (xs.map g).sum := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    omega
#print axioms sums_add

theorem scatter_as_inversions (p : A → Bool) (w : List A) (f : List A → List A → Int) :
    scatter p w f = ((allocations w).map (term p f)).sum := by
  induction w generalizing f with
  | nil => simp [scatter, allocations, term, lefts, rights, inversions, sgn]
  | cons i w ih =>
    rw [scatter, ih, allocations, List.map_append, List.sum_append,
        List.map_map, List.map_map, ← sums_add]
    exact congrArg List.sum (List.map_congr_left (fun x _ => head_step p i f x))
#print axioms scatter_as_inversions

def exchange : List (A × Bool) → List (A × Bool)
  | [] => []
  | (i,r) :: w => (i,!r) :: exchange w

theorem exchange_left (w : List (A × Bool)) : lefts (exchange w) = rights w := by
  induction w with
  | nil => rfl
  | cons a w ih => rcases a with ⟨i,_|_⟩ <;> simp [exchange, lefts, rights, ih]
#print axioms exchange_left

theorem complement_count (p : A → Bool) (w : List (A × Bool)) :
    inversions p w + inversions p (exchange w) =
      oddCount p (lefts w) * oddCount p (rights w) := by
  induction w with
  | nil => rfl
  | cons a w ih =>
    rcases a with ⟨i,_|_⟩ <;> cases hi : p i <;>
      simp [exchange, inversions, lefts, rights, oddCount, hi, exchange_left,
            Nat.add_mul, Nat.mul_add] <;> omega
#print axioms complement_count

-- Exponents of the signs, summed modulo two.
theorem reverse_ordered_ends :
    ∀ i j l : Bool, ((j && (i ^^ l)) ^^ (i && j)) = (j && l) := by decide
#print axioms reverse_ordered_ends

theorem reverse_components :
    ∀ i j l r : Bool, ((l && r) ^^ (i && r) ^^ (j && l) ^^ (i && j)) =
                        ((i ^^ l) && (j ^^ r)) := by decide
#print axioms reverse_components

theorem ghost_cycle (k : Nat) : sgn (2*(k+1)-1) = -1 := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [show 2*(k.succ+1)-1 = (2*(k+1)-1)+2 by omega]
    rw [sgn, sgn, ih]
    rfl
#print axioms ghost_cycle
end Row2506
