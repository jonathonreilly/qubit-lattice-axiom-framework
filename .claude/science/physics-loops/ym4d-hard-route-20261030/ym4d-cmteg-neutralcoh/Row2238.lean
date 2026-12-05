/-! Row 2238: exact integer facts behind the witness-versus-purity slack. -/
namespace Row2238

/-- The two-level spectrum (21/25, 4/25) has purity exactly 457/625. -/
theorem twoLevelPurity : 21 * 21 + 4 * 4 = 457 := by decide

/-- Its top eigenvalue 21/25 is below sqrt 457 / 25, since 21^2 < 457. -/
theorem topBelowWitness : 21 * 21 < 457 := by decide

/-- Fact PUR threshold check: s = 4/21 gives (1+s^2)/(1+s)^2 = 457/625,
    i.e. 625 * (21^2 + 4^2) = 457 * (21 + 4)^2. -/
theorem factPurEdge : 625 * (21 * 21 + 4 * 4) = 457 * ((21 + 4) * (21 + 4)) := by decide

end Row2238

#print axioms Row2238.twoLevelPurity
#print axioms Row2238.topBelowWitness
#print axioms Row2238.factPurEdge
