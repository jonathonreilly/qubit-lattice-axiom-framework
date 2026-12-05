import Geometry
import Tables
namespace Walk45

set_option maxRecDepth 32000
set_option maxHeartbeats 0

-- A length-six return to its arc class has physical displacement 2z with
-- |z|_1 ≤ 3. The 257-cell fold is faithful on such returns.
def noShortPeriod (a b c d : Int) : Bool :=
  a.natAbs+b.natAbs+c.natAbs+d.natAbs > 3 ||
    imod (a+7*b+19*c+43*d) 257 != 0 || (a == 0 && b == 0 && c == 0 && d == 0)

theorem shortLift :
    (List.range 7).all (fun a => (List.range 7).all (fun b =>
    (List.range 7).all (fun c => (List.range 7).all (fun d =>
      noShortPeriod (Int.ofNat a-3) (Int.ofNat b-3) (Int.ofNat c-3) (Int.ofNat d-3))))) = true := by decide
#print axioms shortLift

structure ShortState where
  a : Nat
  j : Nat
  mark : Nat
  ok : Bool
  deriving Inhabited

def shortStart (a : Nat) : Nat :=
  let r := board[a]!
  imod (-(if r.l₁ == 0 then r.s₁ else r.s₂)) 257

def shortResult (n a code : Nat) : ShortState :=
  let init : ShortState := ⟨a,shortStart a,0,true⟩
  (List.range n).foldl (fun st k =>
    let r := board[st.a]!
    let bit := fun (l : Nat) (d : Int) =>
      1 <<< ((32 * imod (Int.ofNat st.j + d) 257 + l) % 127)
    let m := st.mark ^^^ bit r.l₁ r.s₁ ^^^ bit r.l₂ r.s₂
    let next := 6*(r.rev/6) + (code / 6^(n-1-k))%6
    ⟨next, imod (Int.ofNat st.j+r.jump) 257, m, st.ok && next != r.rev⟩) init

def codeKey (w : Nat × Nat × Nat) := (w.1*192+w.2.1)*6^6 + w.2.2

def shortOK (i : Nat) : Bool :=
  let (n,a,c) := shortWords[i]!
  let st := shortResult n a c
  let m := flatMarks.toList.contains st.mark
  a < 192 && through 0 a && c < 6^n && n == (if i < 8 then 4 else 6) &&
    (i == 0 || codeKey shortWords[i-1]! < codeKey shortWords[i]!) &&
    st.ok && st.a == a && st.j == shortStart a && m == (i < 8)

theorem shortSize :
    shortWords.size = 344 ∧
    8*counts0[1]!.1+4*counts1[1]!.1 = 8 ∧
    8*counts0[2]!.1+4*counts1[2]!.1 = 336 ∧
    8*counts2[2]!.2+4*counts3[2]!.2 = 48 := by decide
#print axioms shortSize

theorem flatMultiplicity :
    flatMarks.toList.all (fun h => ((List.range 8).filter (fun i =>
      let (n,a,c) := shortWords[i]!
      (shortResult n a c).mark == h)).length ≤ 2) = true := by decide
#print axioms flatMultiplicity

theorem words0 : (List.range 24).all (fun i => shortOK (0+i)) = true := by decide
#print axioms words0

theorem words1 : (List.range 24).all (fun i => shortOK (24+i)) = true := by decide
#print axioms words1

theorem words2 : (List.range 24).all (fun i => shortOK (48+i)) = true := by decide
#print axioms words2

theorem words3 : (List.range 24).all (fun i => shortOK (72+i)) = true := by decide
#print axioms words3

theorem words4 : (List.range 24).all (fun i => shortOK (96+i)) = true := by decide
#print axioms words4

theorem words5 : (List.range 24).all (fun i => shortOK (120+i)) = true := by decide
#print axioms words5

theorem words6 : (List.range 24).all (fun i => shortOK (144+i)) = true := by decide
#print axioms words6

theorem words7 : (List.range 24).all (fun i => shortOK (168+i)) = true := by decide
#print axioms words7

theorem words8 : (List.range 24).all (fun i => shortOK (192+i)) = true := by decide
#print axioms words8

theorem words9 : (List.range 24).all (fun i => shortOK (216+i)) = true := by decide
#print axioms words9

theorem words10 : (List.range 24).all (fun i => shortOK (240+i)) = true := by decide
#print axioms words10

theorem words11 : (List.range 24).all (fun i => shortOK (264+i)) = true := by decide
#print axioms words11

theorem words12 : (List.range 24).all (fun i => shortOK (288+i)) = true := by decide
#print axioms words12

theorem words13 : (List.range 24).all (fun i => shortOK (312+i)) = true := by decide
#print axioms words13

theorem words14 : (List.range 8).all (fun i => shortOK (336+i)) = true := by decide
#print axioms words14

end Walk45
