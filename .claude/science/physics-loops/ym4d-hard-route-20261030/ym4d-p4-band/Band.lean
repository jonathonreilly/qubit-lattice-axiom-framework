import Init

/- Arithmetic cross-checks for row 2077. The analytic proof is in the note. -/
namespace BandP4

def regularWeight (intervals : Nat) : Rat :=
  let m : Rat := intervals
  (m - 1) * (m - 2) / (12 * m)

def directWeight (intervals : Nat) : Rat :=
  (List.range intervals).foldl (fun (total : Rat) (k : Nat) =>
    if k = 0 then total else
      let displacement : Rat := (k : Rat) / (intervals : Rat) - 1 / 2
      total + displacement * displacement) 0

theorem meshExamples :
    ([1, 2, 3, 4, 8, 13, 16] : List Nat).all (fun (m : Nat) =>
      decide (directWeight m = regularWeight m)) = true := by
  decide +kernel

theorem constants :
    (128 * 49 : Nat) < 100 * 63 ∧
    (10 / 7 + 32 / 63 : Rat) = 122 / 63 ∧
    (122 / 63 : Rat) < 31 / 16 ∧
    (5 / 4 : Rat) / (31 / 16 - 1) = 4 / 3 ∧
    (7 / 64 - 1 / 16 : Rat) = 3 / 64 ∧
    (3 / 4 - 2 / 3 : Rat) = 1 / 12 := by
  decide +kernel

def step (larger smaller : Rat) : Bool :=
  decide ((31 / 16 : Rat) * smaller + 1 ≤ larger)

/- On this example the extra even plane has index 2 on levels 2, 3 and 4. -/
def extra : Rat :=
  let displacement : Rat := 2 / 4096 - 1 / 2
  displacement * displacement

theorem fiveReleases :
    step (regularWeight 4096) (regularWeight 2048) = true ∧
    step (regularWeight 2048) (regularWeight 1024 + extra) = true ∧
    step (regularWeight 1024 + extra) (regularWeight 512 + extra) = true ∧
    step (regularWeight 512 + extra) (regularWeight 256 + extra) = true ∧
    step (regularWeight 256 + extra) (regularWeight 128) = true := by
  decide +kernel

#print axioms meshExamples
#print axioms constants
#print axioms fiveReleases

end BandP4
