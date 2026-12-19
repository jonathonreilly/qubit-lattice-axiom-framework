namespace Row2298

-- Rational bounds for log 2 and pi are proved analytically in the note.
theorem dyadicSlopeMargin :
    3 * 22^2 * 81 < (4 * 11 * 56 * 7^2 : Nat) := by decide
#print axioms dyadicSlopeMargin

-- After tree gauge, v = V - 1 and there are 3v ordinary links.
-- Both exponents have been doubled.
theorem windingPowers (v : Nat) :
    3 * (3 * v) + 6 + 3 = 9 * (v + 1) ∧
    3 * (3 * v) + 9 = 9 * (v + 1) :=
  let h := congrArg (fun x : Nat => x + 9) (Nat.mul_assoc 3 3 v).symm
  And.intro h h
#print axioms windingPowers

-- If pi < 4 and log 2 > 1/2, a zero-total-momentum photon pair
-- at time D/512 has Boltzmann weight greater than 1/2.
theorem photonPairMargin : 2 * 4 * 4 < (512 : Nat) := by decide
#print axioms photonPairMargin

-- Carries on the translated time seam. For x,s < n the quotients
-- recording a single step are precisely the indicators of spatial wraps.
theorem shearCarry (x s n : Nat) (hn : 0 < n) :
    (x + s) / n + ((x + s) % n + 1) / n =
      ((x + 1) % n + s) / n + (x + 1) / n := by
  have split (a b : Nat) :
      (a + b) / n = a / n + (a % n + b) / n :=
    calc
      (a + b) / n = (n * (a / n) + (a % n + b)) / n :=
        congrArg (fun w : Nat => w / n)
          ((congrArg (fun w : Nat => w + b) (Nat.div_add_mod a n).symm).trans
            (Nat.add_assoc _ _ _))
      _ = _ := Nat.mul_add_div hn _ _
  exact ((split (x + s) 1).symm.trans
    (congrArg (fun w : Nat => w / n) (Nat.add_right_comm x s 1))).trans
      ((split (x + 1) s).trans (Nat.add_comm _ _))
#print axioms shearCarry

end Row2298
