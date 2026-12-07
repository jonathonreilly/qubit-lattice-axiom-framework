-- Row 2336: exact arithmetic used in the twist necessary condition (cleared denominators over Nat).
namespace Row2336
-- E(r): Phi_2 <= 1/100 and Phi_2 >= 8 log(1+theta_0) give log(1+theta_0) <= 1/800;
-- with e^{-1/800} >= 1 - 1/800 the twist deficit sum is at most 8 * (1/800) = 1/100.
theorem twistConstE : 8 * 100 = 800 := by decide
-- Per shape: theta <= 1/4096 gives deficit sum <= 8 theta/(1+theta) <= 8/4097 < 1/512.
theorem perShape : 8 * 512 < 4097 := by decide
-- (3.7) relaxed allowance and the 1/100 split as in rows 2330/2334: 15/4096 + 649/102400 = 1/100.
theorem budget : 15 * 102400 * 100 + 649 * 4096 * 100 = 4096 * 102400 := by decide
-- Electric spectator of weight x = p/q: 1 - (1-x)/(1+x) = 2x/(1+x), cleared: (q+p) - (q-p) = 2p.
theorem spectator (p q : Nat) (h : p ≤ q) : (q + p) - (q - p) = 2 * p := by omega
end Row2336
#print axioms Row2336.twistConstE
#print axioms Row2336.perShape
#print axioms Row2336.budget
#print axioms Row2336.spectator
