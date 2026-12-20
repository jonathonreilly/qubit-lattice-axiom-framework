# PR107a. Any fixed number of products with a single common rotation

20 December 2026 UTC. Same-family extension of [PR107](period107x.md) §§1–6. Independent verification open. Same physical Wilson law, true Perron normalization, time limit first, $K=\beta k$. This gives a different proof of smoothing which works even when diagonal singlets have large multiplicity. All constants below may depend on the fixed number of products $r\ge3$ and the fixed mixing rule.

## 1. Shared sections

At each of the $m$ prescribed sections of PR107 partition the at most $k$ transported links into $r$ nonempty groups. In each group form one right-equivariant aggregate $L_a$ as there. In $S_0$ retain all internal relative matrices in each group and all unselected row links. In $S_1$ retain also $D_a=L_aL_1^{-1}$ for all $a$, with $D_1=1$. Use the corresponding $Z_0,Z$ including both neighboring rows and rails. In a section take
$$
       R=\frac{L_1+\alpha\sum_{a=2}^r L_a}
                   {|L_1+\alpha\sum_{a=2}^r L_a|},
       \qquad 0<\alpha<1/(r-1).
$$
Observe the ordered products $Y_a=\prod_i D_{ia}R_i$ in common order. They share the same rotation at every step. The transformation is smooth and invertible after retaining the internal matrices. Indeed $R$ is a fixed left translate of $L_1$ given the $D_a$. Before inserting the Wilson weight this is product Haar in the $r-1$ nontrivial relative variables and $R$. As in PR107 one may include all [AF106](anchor106.md) flags with the same separation rule and distinction between row and path readings.

Put $l=3r+1$, $A_r=3(r+1)l/2$ and suppose $m\ge4l$. Then for the density relative to product Haar on $SU(2)^r$,
$$
 E[\|q_Z-1\|_\infty\mid Z_0]\le \Delta_r=C_r K^{A_r}e^{-c_r m/K}.
                                                               \tag{1}
$$
Consequently (2), (9) and the first line of (10) of PR107 hold with $\Delta_r$ in place of its density error and constants adjusted. In particular (2) permits all internal and intergroup relative data and joint Haar centering.

## 2. Input multiplicity and the replica

Conditional on $Z_0$ the sections are independent. In each, let $p(D,R)$ be its probability density, $p_0(D)$ its first marginal. The negative log Hessian is bounded above by $C_r K$ in every unit direction along product geodesics by PR107 §§2,6. The lower bound on the normalization from a ball at a mode, and integration by parts, give
$$
 \sup p(D,R)\le C_r K^{3r/2},\qquad
 \sup p(R\mid D)\le C_r K^{3/2},\qquad I(p)\le C_r K.
$$
For $W=\boxtimes_a V_{d_a}$ nontrivial, set $D_*=\max_a d_a$, $n_W=\prod_a d_a$, $T_D=E[W((D_a R)_a)\mid D]$. Consider $A=E[T_D\otimes\overline{T_D}]$ with the same conditional replication as PR107. Its input projection $J$ imposes diagonal invariance separately in each copy. Its output projection $Q$ imposes, for each $a\ne1$, the simultaneous action on position $a$ and its conjugate copy. The argument of PR107 (5) applies, summing over $r-1$ output variables. The joint $D$ score of the replicated law has squared cost at most twice the one-copy cost.

For **every** unit vector in $J$ the reduced density on the two factors $a,\bar a$ commutes with the independent irreducible actions in those two factors, since we may separately rotate all positions in either copy before tracing the rest. By Schur the reduced density is $I/d_a^2$, including for entangled vectors across the two singlet spaces. Each individual sampled four-or-more-factor unitary is a product on the factors, preserving that reduced density. The projection onto simultaneous invariance on that pair has rank one there. Thus $\|QUJ\|\le 1/d_a$ for any nonanchor position $a$, where $U$ denotes the replicated unitary. We may always choose an anchor different from a position realizing $D_*$. Changing anchor from $1$ to $b$ replaces $R$ by $D_b R$ and each $D_a$ by $D_aD_b^{-1}$. This is a Haar-preserving change of relative coordinates with bounded derivatives and leaves both the conditioning and the sampled products unchanged. In what follows $Q$ denotes the projection for such a choice of anchor, excluding a position realizing $D_*$ from anchoring. Hence
$$
             \|QAJ\|\le 1/D_*,\qquad \|A\|\le 1-c_r/K
$$
by the two singular-vector estimates of PR107 (5). If $J=0$ only the input estimate is needed.

## 3. A summable end block

Temporarily use independent Haar $D$ and, given $D$, independent Haar $R,R'$. The averaged replicated operator becomes $A_0=QJ$, by independent integration of the input and output groups. The bound $\|A_0\|\le 1/D_*$ follows from the previous projection calculation with $U=I$, using the freedom to choose anchor. In a block of $l$ sections with this reference law, if $N_W$ denotes the product of the conditional Fourier matrices, then
$$
 E_{\rm ref}\|N_W\|_F^2\le n_W D_*^{-l}.
$$
Indeed this is the Hilbert-Schmidt pairing of the identity with $A_0^l$ applied to the identity after vectorization. The two identity norms contribute $n_W$. Summing with weights $n_W$ is finite, since at $D_*=t$ there are at most $r t^{r-1}$ tuples and $n_W^2\le t^{2r}$.

For the true law one must **not** compare the oscillatory replica integrands pointwise by their density ratios. Here is a positive comparison. The density of the reference block of products given $D$ is denoted $q_D^0$. It exists in $L^2$ almost surely by the preceding sum and Plancherel (the summable squares define a density agreeing on all matrix coefficients). Write $g(D)=\prod_i p_{0,i}(D_i)$ for the marginal density of the block's relative data against Haar. Push forward the conditional and joint rotation density bounds of §2 separately at the same $D$ to get
$$
 q_D\le (C_r K^{3/2})^l q_D^0,\qquad
 g(D)q_D\le (C_r K^{3r/2})^l q_D^0.
$$
Indeed each map from the block of rotations to products is identical in the true and reference integrals. Multiply these two nonnegative inequalities before integrating over Haar relative data and products. This yields
$$
                 E[\|q_D\|_2^2\mid Z_0]\le C_r K^{A_r}.             \tag{2}
$$
Reserve a block of $l$ indices at each end of each half. Apply PR107 (7) to the intervening string with the true averaged operator, weighted Cauchy over $W$, then (2) and convolution of the two centered halves. This proves (1). Each replication costs one extra rotation per section with the same conditional sampling interpretation as in PR107 §7, irrespective of $r$.

## 4. Full relative records with actual centering

There is also a slower version of PR107 (10) for $S=S_1$. Let $h=\lceil C_r K\log(2K)\rceil$ with a sufficiently large constant. One may take
$$
                b_{S_1}=C_r K^{B_r}\exp(-c_r m/(Kh))             \tag{3}
$$
for a fixed $B_r$. The gain statement follows by exactly the same duality.

To prove this, keep the actual relative law $p_0(D)$ and replace each conditional rotation by Haar. The proof of (1) applies to this auxiliary law. Its input projection is exact and the output Fisher cost only decreases by conditional Jensen. For the modal bound on the marginal, the negative log Hessian along a coordinate is the average of the negative joint log Hessian minus a variance, so the same ball argument gives $\sup p_0\le C_r K^{3(r-1)/2}$. Thus on any string of length $h$ the conditional product density for these auxiliary rotations is within $1/2$ of one in supremum with probability at least $99/100$ given $Z_0$, increasing $C_r$ if necessary. This event depends **only** on the $D_i$. In particular all nontrivial Fourier products of the auxiliary matrices $T_i^0=W((D_{ia})_a)J_1$ have norm at most $1/2$ there, with $J_1$ the one-copy diagonal projection.

For the true matrices $T_i$ at fixed $D_i$, the uniform input Fisher estimate gives
$$
 \|(T_i-T_i^0)x\|^2\le \|(1-J_1)x\|^2
       \le C_r K(\|x\|^2-\|T_ix\|^2)
$$
by the argument before PR107 (12). Telescope the two products with true factors on the right and auxiliary factors on the left. Test between unit vectors $x,y$. Set $x_i=T_{i+1}\cdots T_h x$, $y_i=(T_1^0\cdots T_{i-1}^0)^*y$ and $\sigma=\|T_1\cdots T_h x\|$. Since $T_i^0$ is a partial isometry, $Q_i=T_i^0(T_i^0)^*$ is its output projection. The difference $T_i-T_i^0$ takes values orthogonal to $Q_i$, by the diagonal decomposition before PR107 (12). Hence
$$
 \sum_i\|(1-Q_i)y_i\|^2=\sum_i(\|y_i\|^2-\|y_{i+1}\|^2)\le1,\qquad
 \sum_i\|(T_i-T_i^0)x_i\|^2\le C_r K(1-\sigma^2).
$$
Cauchy applied to the paired telescope bounds the difference of the outputs in norm by $\sqrt{C_r K(1-\sigma^2)}$, taking the supremum over $y$. On the indicated event $\sigma\le1/2+\sqrt{C_r K(1-\sigma^2)}$, so $\sigma\le1-c_r/K$ uniformly in $W$.

Divide each half into three near-equal parts. In the middle use disjoint length-$h$ strings, requiring at least half to pass the preceding test. Each outside part must contain one disjoint-grid block of length $l$ with $\|q_D^0\|_2^2\le C_r K^{A_r}$ for the auxiliary law. The auxiliary version of (2) and Markov give success probability at least $99/100$ per candidate after increasing the constant. This combined event is $S_1$-measurable, with conditional failure probability at most $C_r e^{-c_r m/h}$ by independence and binomial counting. For $m<12h$ use trivial contraction in (3). The selected outside block has true density dominated by $(C_r K^{3/2})^l q_D^0$, by the conditional rotation bound. Its squared second norm is therefore at most $C_r K^{A_r+3l}$. The middle matrices contract by $C_r e^{-c_r m/(Kh)}$ from the successful strings. The same Plancherel, convolution and exceptional event argument as PR107 §5 gives (3), for instance with $B_r=A_r+3l$.

For fixed $r$ these losses allow long windings when side is exponential in $\beta$ and $k$ grows polynomially. No physical running or continuum match is asserted. Success for each fixed $r$ does not cover unrestricted simultaneous access to intermediate rotations, and the retained relative data can still contain an arbitrarily slow bit, as in PR107 §7.

[Finite controls](extensions107x.py) and [output](EXTENSIONS107X.txt).
