/-! Row 2305: finite arithmetic used in cmtek-mixed-contacts.md.
All rational identities are stated over Nat with cleared denominators. -/
namespace R2305

/-- Section 2: subtraction levels per block of `m` grade-four fields,
`levels = 4m + 1 - 4(m-1)` (source `Harvest.levels`, `System.depth`), equal to 5
for every block size 1 <= m < 64. -/
theorem levels_five : ∀ m : Nat, m < 64 → 1 ≤ m → 4*m + 1 - 4*(m-1) = 5 := by decide

/-- Section 2: grade `w` plus Taylor order `4 - w` is 4 for w = 0..4. -/
theorem grade_plus_order : ∀ w : Nat, w < 5 → w + (5 - 1 - w) = 4 := by decide

/-- Section 4: divergence of `y_a y_b / r^2` in dimension 4 has coefficient
`d + 1 - 2 = 3`. -/
theorem divergence_coeff : 4 + 1 - 2 = 3 := by decide

/-- Section 4: asymptotic constants.  B ~ -(1/3)G - (4/3)(1/4)G = -(2/3)G
(cleared: 1*4 + 4*1 = 8 and 8*3 = 2*12); A = (G - B)/4 = (5/12)G
(cleared: (3 + 2) * 12 = 5 * (3 * 4)). -/
theorem ode_constants : 1*4 + 4*1 = 8 ∧ 8*3 = 2*12 ∧ (3 + 2)*12 = 5*(3*4) := by decide

/-- Section 4: sphere moments on S^3 in units of 1/24: <u1^4> = 3, <u1^2 u2^2> = 1;
normalisation 4*3 + 12*1 = 24; <(u1^2-u2^2)^2> = 2*3 - 2*1 = 4 (= 1/6);
<(u1^2-u2^2) u1^2> = 3 - 1 = 2 (= 1/12). -/
theorem sphere_moments : 4*3 + 12*1 = 24 ∧ 2*3 - 2*1 = 4 ∧ 4*6 = 24 ∧ 3 - 1 = 2 ∧ 2*12 = 24 := by decide

/-- Section 5: divergence degree of a block of `m` grade-four fields in relative
dimension 4(m-1) is 4 for 2 <= m < 64; pair identity channel 8 - 4 = 4, traceless
second-derivative channel 4 - 2 = 2. -/
theorem divergence_degree : (∀ m : Nat, m < 64 → 2 ≤ m → 4*m - 4*(m-1) = 4) ∧ 8 - 4 = 4 ∧ 4 - 2 = 2 := by decide

/-- Section 6: arity n = 2k + 2 carries k disjoint Theta-Theta pairs and one X-Theta pair. -/
theorem pair_count : ∀ k : Nat, k < 64 → 2*k + 2 - 2 = 2*k := by decide

/-- Section 4: degree-six sphere moments on S^3 in units of 1/192 (192 = 4*6*8):
<u1^6> = 15, <u1^4 u2^2> = 3, <u1^2 u2^2 u3^2> = 1; normalisation 4*15 + 3*12*3 + 6*4*1 = 192;
<(u1^2-u2^2) u1^4> = 15 - 3 = 12 (= 1/16), <(u1^2-u2^2) u3^4> = 3 - 3 = 0. -/
theorem sphere_moments_six : 4*6*8 = 192 ∧ 4*15 + 3*12*3 + 6*4*1 = 192 ∧ 15 - 3 = 12 ∧ 12*16 = 192 ∧ 3 - 3 = 0 := by decide

/-- Section 4: a_4 prefactor (1/24)*(1/16) = 1/384 and 2*pi^2/384 = pi^2/192; a_2 prefactor
(1/2)*(1/12) = 1/24 and 2*pi^2/24 = pi^2/12. -/
theorem prefactors : 24*16 = 384 ∧ 384 = 2*192 ∧ 2*12 = 24 ∧ 24 = 2*12 := by decide

end R2305

#print axioms R2305.levels_five
#print axioms R2305.grade_plus_order
#print axioms R2305.divergence_coeff
#print axioms R2305.ode_constants
#print axioms R2305.sphere_moments
#print axioms R2305.divergence_degree
#print axioms R2305.pair_count
#print axioms R2305.sphere_moments_six
#print axioms R2305.prefactors
