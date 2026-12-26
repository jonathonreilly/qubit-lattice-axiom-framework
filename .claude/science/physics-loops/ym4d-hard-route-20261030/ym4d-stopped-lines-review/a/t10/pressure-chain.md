# October pressure criterion (2406), (2410): who followed which step

Statement: T^3 p_F(T) < c at one T gives a common gap of at least c_1 rho/(2T). SU(2), October release. MT 42862-42952.

| Step | Lines in MT | Followed by |
|---|---|---|
| Inverse of 1 + average of F*F, (1691)-(1695) | 29340-29418 | checker (b), notes 89; (1695) again by me |
| Large-annulus estimate, end of CCXLIV.3 | 29748-29790 | checker (b), notes 193 |
| Local probabilities at bounded energy, (1778)-(1781) | 30829-30925 | checker (b), notes 194; again by me |
| Low-energy mass of a local vector, (1786)-(1787) | 30972-31000 | me |
| Source with bounded price, (1796)-(1802) | 31130-31240 | checker (b), notes 195; (1798) again by me |
| Real-time fields on the thermal torus, (1846)-(1854) | 31931-32062 | me, logic only: I did not redo the boundary-value and gluing arguments |
| Entropy inequality and array bound, (1856)-(1859) | 32079-32150 | me |
| Uniform price per cell, (1864)-(1867) | 32212-32296 | me: reflection, submean and Taylor steps; the gluing argument was only read |
| One phase in place of the mixture, (1868)-(1873) | 32306-32430 | me |
| Recorded outcomes, (1875)-(1878) | 32458-32576 | me |
| Bound for every local polynomial, (1880) | 32598-32632 | me |
| One regular cut gives the full power, (1881) | 32634-32638 | me |
| From the bound to the gap, (2405)-(2410) | 42862-42927 | checker (b) for (2405), checker (f) for (2410) |

Points I checked by hand in the thermal part:
- (1856), second line: q <= 2 p q_1 and (1-x) log(1-x) >= -x.
- (1868): the affine minorant turns the entropy gain minus the energy into the mean of one bounded operator D, so (1872) applies.
- (1869): use k sites only, average over the sites, then k -> infinity. This gives the value in every phase, not only on average.
- (1870): V Y - F Z = V (Y - Q Z) and V* Y - Z = R (F* Y - Q Z). So D minus a polynomial is bounded below by a sum of squares that is small at the vacuum.
- (1871): (1 + sF)^2 <= e^{2sD} + s^2 F^2 cell by cell; the powers of s on both sides match (1872).
- (1880): (rw)^5 and log(2/alpha) are both at most D^{5/9} for D = (ab)^9 + log^{9/5}(2/alpha), so lambda = e^{-C D} is enough.
  Signal >= sqrt(lambda) * 5 alpha/16. The width w = d/(16 t) satisfies w <= E/16 and t w <= 1, as (1875) requires.
- (1881): a = 1, b = C(B_0), alpha >= c(B_0) in (1880).

Outcome: no wrong step. Not checked: the inputs of the October release ((518), (520)-(521), (626), (695), (713)-(714), (776), the centered
price behind (1848)), and the distribution arguments marked above as only read.
