/-! Row 2241. Integer facts used in Lemma TW (twin fails the entrance at every side).
  Statement checked: 16 * 7^16 * 5042 < 10^16 * 1050, i.e.
  16 * (7/10)^(2^4) / 1050 < 1/5042, denominators cleared over Nat.
  Control: the same inequality at J = 3 (exponent 2^3 = 8) is false. -/
namespace R2241

theorem twin_J4 : 16 * 7^16 * 5042 < 10^16 * 1050 := by decide

theorem twin_J3_fails : ¬ (16 * 7^8 * 5042 < 10^8 * 1050) := by decide

/-- 1/100 * (10/7) / 15 = 1/1050, cleared: 1 * 10 * 1050 = 100 * 7 * 15. -/
theorem chain_const : 1 * 10 * 1050 = 100 * 7 * 15 := by decide

end R2241

#print axioms R2241.twin_J4
#print axioms R2241.twin_J3_fails
#print axioms R2241.chain_const
