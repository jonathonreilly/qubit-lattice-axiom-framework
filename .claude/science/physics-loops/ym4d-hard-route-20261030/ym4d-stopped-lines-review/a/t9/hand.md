# T9: hand checks of claims in the missing half of row 2467

The proofs are not in the record. These checks only ask whether the stated numbers are right.

## 1. Covariance -1/12 (CHECKPOINT.md lines 158, 161)

SU(2), periodic torus, beta to infinity. Complementary planes 12 and 34.

- Nonconstant modes are Gaussian (Maxwell). F_12 and F_34 have no index in common, so their covariance is zero at every momentum, and the energies are independent.
- Constant modes: near rank one, A_mu = a n_mu e + b_mu, with n on S^3, e a colour direction, b orthogonal to n in space and to e in colour. So b has 3 x 2 = 6 components. The commutator energy is a^2 |b|^2, and in units where the weight is exp(-energy) each component of ab has variance 1/2.
- Energy in plane 12: sum over the 2 colours of (n_1 b_2 - n_2 b_1)^2. The vector (-n_2, n_1, 0, 0) is orthogonal to n and has length squared p = n_1^2 + n_2^2. So the mean of S_12 given n is 2 x (1/2) x p = p, and that of S_34 is 1 - p.
- Given n, S_12 and S_34 use orthogonal directions of b, so they are independent.
- For n uniform on S^3, p is uniform on [0,1]. Cov(S_12, S_34) = -Var(p) = -1/12.

This agrees with the claim (-1/12 for the totals, hence -1/(12 V^2) per pair by translation invariance).

`mc.py` samples the constant-mode model with n uniform on S^3 and confirms the number.

## 2. Growth 3 log(1/g) + loglog(1/g) (line 161)

Count powers of g in Z on a torus with V sites.

- 12 V link variables, 3 (V - 1) removed by nonconstant gauge transformations, 12 constant modes set aside: 9 V - 9 Gaussian modes, each a factor g.
- Constant modes: integral over a in R^4 (compact), colour orbit |a|^2, and 6 transverse modes of width g/|a|: g^6 times the integral of |a|^3 |a|^2 |a|^(-6) d|a| = g^6 log(1/g), cut off below at |a| of order g^(1/2).
- Total g^(9V - 3) log(1/g). The pressure per site gives 9 log g. The difference is 3 log(1/g) + loglog(1/g) + O(1).

This agrees with the claim.

## 3. The bound rho_2(0,s] <= C s (lines 93, 97)

For a theory that is conformal at both ends, a_IR <= a_UV and 1/3 <= a/c <= 31/18 give c_IR <= 3 a_IR <= 3 a_UV. So the bound is what one expects. The three ratios 1/3, 11/18, 31/18 on line 96 are the values of a/c for a free scalar, a free fermion and a free vector field. The integral on line 97 then reads a_UV - a_IR, and "gap iff it equals 31 c_uv/18" says that the infrared theory is empty.
From memory, not from a source.
