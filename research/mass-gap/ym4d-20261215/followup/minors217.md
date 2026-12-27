# MR217. How much divisibility survives independent Wilson repetitions?

27 December 2026 UTC. Working argument on the positive transfer of [PG217](gram217.md), for pure isotropic four-dimensional Wilson SU(2). An arithmetic transfer by minors can be tested on an **actual rational version of the paired probability**. Even combining all primes and allowing a different approximation at every power of each prime, independent rationalization followed by divisibility loses the needed scale. This rules out a specific transfer of the method. It leaves joint rounding and the physical heat estimate open.

## 1. A rational table without losing a slow sector

Use the action, spatial side $s\ge4$, $V=s^3$, cap and transfer of PG217 with $\beta>0$. For rational $\beta$ impose two extra rational constraints in the finite program there,
$$
                  v_0\ge(1+2\beta)^{-2},\qquad
                  v_1\ge16\beta(1+2\beta)^{-3}.
$$
The actual weights in PG217 (2) satisfy these by $b(R)\le e^R$ and the gamma Laplace integral, giving even the exponents $-3/2,-5/2$ respectively. Thus its error bounds stand. An optimal vertex is rational by elimination.

Use rational positive cubatures of the same orders of size. Restricted monomials through degree $D$ on the unit quaternion sphere span dimension $O((D+1)^3)$ by eliminating squares of the last coordinate. Their Haar moment vector is rational by even spherical moments $\prod_j(1/2)_{a_j}/(2)_{\sum a_j}$ for exponents $2a_j$, with the odd moments zero. It lies in the relative interior of the convex hull of the evaluations, since equality in a supporting linear functional forces equality everywhere by full support. Rational sphere points are dense by stereographic projection. Take a small relative cross-polytope around the mean, express its vertices by finite convex combinations, and perturb their evaluation points to rational sphere points. The perturbed hull still contains the mean, since the original one contained a relative ball about it. Reduce to affinely independent points and solve for the rational weights. Use the same rules at equivalent links.

Up to a common scalar the matrix $M$ in PG217 (3) has entries $\sqrt{q_iq_j}$ times rational numbers, now with the common exponential removed from the $q_i$. The same form holds for its powers. Under spatial translations $q_i$ is invariant. Thus for $B=2t$, $t\ge1$,
$$
  C=\frac1V\sum_g (U_g M^t)\otimes(U_g M^t),\qquad
  J=C^{\circ2}/\|C\|_{\rm HS}^2                                     \tag{1}
$$
has **rational** probabilities, with the square entrywise. The Perron factor cancels. At real $\beta$ one can evaluate the test at a rational $\beta'$ arbitrarily close. For example if $12V|\beta'-\beta|\le1$, comparison of the ordinary and each spatially twisted positive trace gives a log error at most $24 BV|\beta'-\beta|$ after true Perron division. Each layer costs at most $12V|\beta'-\beta|$ before normalization, and the Perron root obeys the same bound by testing on nonnegative functions. Squaring and averaging the normalized twisted traces gives at most twice this log error on $S_B$. Choose this error below $e^{-V}$ at each finite geometry before the limits. PG217 (6) gives the additional absolute truncation error at $\beta'$. No polynomial cost of evaluating or storing coefficients follows.

There really are two independent invariant features. Degree zero gives the constant in $U_i$ of PG217. Take degree one on the four edges of a spatial plaquette, zero elsewhere, and sum the $U_i$ against the half trace of the oriented product of the four $z$'s with product cubature weights. Each integration replaces $z$ by $(gx)_\ell/8$ since the second moment is $I/4$, with inversion acting linearly. This gives $8^{-4}F_p(x)$, already gauge invariant. Average over translations. The mean plaquette is nonconstant, for example by changing just one link from identity. Multiplication by the common strictly positive $\widehat h$ preserves independence. Thus the zero-character block of $M$ has rank at least two, also after powering. So $C$ has rank at least two. Its entries are strictly positive, so rank one of its entrywise square would force rank one of $C$. This verifies the nondegeneracy used below **after** the common projection.

## 2. The determinant budget at every prime

Here is the proposed arithmetic shortcut. Approximate the independent powers in [PM216 (3)](pair216.md) in entrywise total norm by a rational matrix. Clear common scalars to a primitive integer matrix $A$ (entries have gcd one). For each prime $p$ and $q\ge1$ permit **any** integral lift modulo $p^q$ of rank $r_{p,q}$, allowed to vary with both indices. Equivalently use a factorization through that many coordinates over $\mathbb Z/p^q$, since factors lift and an integral matrix of rank $r$ factors integrally at rank $r$ by integer elimination. Define at proposed rank threshold $s_0\ge2$
$$
       D(s_0)=\sum_{p,q}\left(1-\frac{r_{p,q}}{s_0}\right)_+\log p .
$$
If any $s_0$-minor is nonzero then
$$
             D(s_0)\le\log\|A\|_{\rm F}-\tfrac12\log s_0.             \tag{2}
$$
Indeed at $p$ reduce the matrix by invertible row and column operations over rationals integral at $p$ to diagonal entries of valuations $a_1\le a_2\le\cdots$, allowing infinity for zeros. At each stage pivot on minimum valuation, clear the row and column, and continue. The number of $a_i<q$ is at most $r_{p,q}$. Restrict the transformed lift to those rows and columns and divide each row by its diagonal entry. The result reduces to the identity modulo $p$, so has full rank. Every $s_0$-minor of the original matrix has valuation at least $\sum_{i\le s_0}a_i$ by the inverse operations and Cauchy–Binet. Sum over $q$ and over primes, and compare to the arithmetic–geometric mean bound on the singular values of the minor. This proves (2). A violation would certify ordinary rank below $s_0$ and, with the total-error condition, transfer the physical bound. The test prices real size **after** clearing scalars.

But suppose $A=\bigotimes_{i=1}^n A_i$, where each primitive integral $A_i$ has rank at least two. They may be different, with arbitrary dimensions, signs and heights. Write $d_i$ for the positive gcd of its two-row two-column minors. For any $1\le k\le n$ with $R=\binom nk\ge s_0$,
$$
 \boxed{\qquad D(s_0)\le \frac{k}{n}\sum_i\log d_i
                    \le \frac{2k}{n}\log\|A\|_{\rm F} .\qquad}       \tag{3}
$$
At each prime the first two pivot valuations for factor $i$ are $0,v_p(d_i)$, using primitivity and invariance of the minor ideal under the operations. Tensor the diagonal reductions. Choosing the second pivot at the positions in a $k$-subset $I$ gives $R$ diagonals with costs $b_I=\sum_{i\in I}v_p(d_i)$. For every $q$ at least $\#\{I:b_I<q\}$ dimensions survive in **every** rank lift by the same division argument. Hence
$$
 \left(1-r_{p,q}/s_0\right)_+\le R^{-1}\#\{I:b_I\ge q\}.
$$
Sum first in $q$, then average over slots, then sum in $p$. The second inequality of (3) uses any nonzero two-row minor and multiplicativity of the Frobenius norm. This bound counts all levels of divisibility, including the cases where rank modulo $p$ alone is one.

Since $\|A_i\|_{\rm F}\ge\sqrt2$, for $\log s_0=o(n)$ one may choose $k=o(n)$ and (3) is a vanishing fraction of the right side of (2). For $n=\lceil L^\gamma\rceil$ and $s_0\le L^a$ any fixed integer $k>a/\gamma$ suffices for large $L$. Nonzero rank-one rational factors can be removed before applying this test since they cost no rank. It also applies with $n$ counting independent **blocks** of repetitions whose rounded matrices have rank at least two. The obstruction concerns common integral data across the places. It permits norm errors taken separately before tensoring, or arbitrary per-factor basis changes over the rationals followed by new primitive scaling. It does not preclude a joint change involving many replicas or an error chosen on the full array.

## 3. What changes for the heat problem

Fix the inverse spacing $m$ first and send $L=s/m\to\infty$, then refine on a calibration such as $\beta\asymp\log m$, with $B\sim C_*m\log L$. Use $n$ independent draws of the **entire** law (1), each with the two fresh conditional pairs in PG217 §4. A product of signed approximations with one-copy total errors $\delta_i$ has the guaranteed error budget $\prod_i(1+\delta_i)-1$ by telescoping. Even if this is below one, (3) rules out the minor shortcut on many remaining nontrivial factors. Real sampling and bit precision incur separate costs.

If instead almost all repetitions are already approximated by rank-one factors, the hard physical estimate has effectively entered. Indeed suppose the full product approximation has total error $\epsilon<1$ and $j$ of its factors are rank one. Marginalizing to these $j$ positions preserves the error upper and gives one rank-one matrix. [AH216 (3)](adhesion216.md) gives
$$
            \widehat S_B^{\,j}\le(1+\epsilon)/(1-\epsilon)^2 .        \tag{4}
$$
Here the optimum product affinity of $J$ is $\widehat S_B^{-1/2}$. Thus $j$ comparable with $n$ and fixed error below one already imply the desired physical edge $\gamma/(2C_*)$ by PG217 and PM216. An added energy $L^{-2}$ in a two-state factor forces $\widehat S_B$ bounded away from one in the exact-bit test, including when a translation exchanges its two states. Equation (4) fails. A fixed massive bit at $C_*E>\gamma$ admits a rank-one approximation of its repeated probability with vanishing error. Yet its exact rational rank-two one-copy analogue still encounters (3). The obstruction is to the arithmetic mechanism, independent of whether a theory is gapped.

**Decision.** Retire separate rationalization followed by all-prime minor estimates on the product. Keep the common translation in (1) and seek a real estimate using cancellation or conditioning on jointly selected samples. A single place with a very large modulus, or many places with small moduli, are both covered. A proof using an independent real approximation on the full tensor would need to bound its actual normalized error before taking minors. See [source record](sources217.md) and [exact finite controls](minors217.py). No independent or formal verification is claimed.
