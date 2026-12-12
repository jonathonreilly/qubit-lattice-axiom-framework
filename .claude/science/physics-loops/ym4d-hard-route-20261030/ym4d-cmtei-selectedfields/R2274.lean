/-! Row 2274: exact arithmetic used in cmtei-selectedfields-opus.md. Nat only, denominators cleared. -/
namespace R2274

/-- Seed and the non-dyadic comparison: 70*(1/100) = 7/10; 1/16 + 1/256 <= 1/15 (17*15 <= 256);
    (16*16/15)/8 = 32/15 and (32/15)*(1/70) = 32/1050; 2*(32/1050) = 64/1050 < 1;
    d_t <= (32/1050)*(7/10) <= 1/2 (so e^d - 1 <= 2d applies). -/
theorem constants :
    70 * 10 = 7 * 100 ∧ 17 * 15 ≤ 256 ∧ 16 * 16 * 1 = 32 * 8 ∧ 15 * 70 = 1050 ∧
    2 * 32 = 64 ∧ 64 < 1050 ∧ 32 * 7 * 2 ≤ 1050 * 10 := by decide

/-- Shortcut S1 (multiplicity dropped). Spectrum 1, (1/2) x 4, w=1, g=2, h0=h'=1, n=10, g'=6, B diagonal,
    b=1, x = -4*2^-9.  Times 2^38:  L^2 = 2^26;  S'_X Z F4 = 2^24 + 1 (S'_X = 2^-10, one copy);
    S_X Z F4 = 2^26 + 4 (S_X = 4*2^-10).  Times 2^14: |x|^2 = 1 = S_X L, S'_X L = 1/4.
    The multiplicity-free wrap and mean bounds fail; the full ones hold (with equality for the mean). -/
theorem multiplicity :
    (2:Nat)^24 + 1 < 2^26 ∧ 2^26 ≤ 2^26 + 4 ∧ 1 * 4 > 1 ∧ 1 ≤ 1 ∧
    -- exponent bookkeeping: n = 2w+g+g', 2g'-n = h0+h', h0+h' = n-4w-2g
    10 = 2*1 + 2 + 6 ∧ 2*6 - 10 = 1 + 1 ∧ 1 + 1 = 10 - 4*1 - 2*2 := by decide

/-- Slot and mesh-power counts for the four-copy reading: eight token slots per two pairs of two-token words,
    mesh power 4 per slot: 2-token word a^8, a pair a^16, two pairs a^32. -/
theorem counts : 2 * 2 * 2 = 8 ∧ 4 * 2 = 8 ∧ 4 * 4 = 16 ∧ 4 * 8 = 32 := by decide

end R2274

#print axioms R2274.constants
#print axioms R2274.multiplicity
#print axioms R2274.counts
