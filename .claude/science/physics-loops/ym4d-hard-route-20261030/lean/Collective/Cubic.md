# Signed comparison of the Wilson and quadratic actions

For the two experiments of [Gaussian.md](Gaussian.md), I obtain
the following improvement by hand under the same assumptions,

$$
 I(W_s;Y)\le C N e^{-15s}
  + C\frac{N e^{-12s}}{\beta^2}\,
                \beta^{-1/3}(\log\beta)^2 \qquad (s\ge s_0).      \tag{C1}
$$

Thus (G7) holds for $0<\alpha<1/3$. The main additional input
is [Strip.md](Strip.md), (S1). The fourth moment alone would
give the bound with $1/4$ by estimating the absolute action
error in (G3). To get $1/3$ we must estimate a **signed cubic**
with a factor of linear curl. We pay for replacing this one
factor by its Gaussian counterpart out of the unknown entropy,
then pair with the changes in the other two factors at each
dyadic length. The same argument gives a two-sided comparison
of partition functions in [Pressure.md](Pressure.md).

## 1. Coordinates and local estimates

As in (G1)–(G2) fix $N=n^3$, $T=n/2$, $4\mid n$, $V=NT$,
$\beta\to\infty$ with $\beta\le C\log n$. Use the same two
seams, open halves, Haar coordinates, omitted region and
reference integral $Z_G$. Take the largest dyadic
$b\le\beta^{1/3}$. Use coordinate order with a spatial axis last
in each cube. Thus every link on that axis is a tree link.

Write $X_e=\sqrt\beta z_e$ for scaled logarithms, choosing
the sign for the orientation on each face. Write $\|\,\cdot\,\|_p$
for a random vector's $L^p$ norm. For each fixed finite $p\ge1$,

$$
 \|X_e\|_p\le C_p\sqrt b,\qquad
 \|X_{e+h}-X_e\|_p\le C_p\sqrt h                              \tag{C2}
$$

where the second link is a translate in the last direction by
$h\ge1$ sites and both are internal. For the first bound, on
appending one step to a corner path, group the swaps in (G2)
according to the direction crossed. Each group slides the new
link across a straight run of length at most b. The difference
of the two path products has norm the chord of that width-one
strip since the common initial and final paths are isometries.
There are at most three groups. Use (S1), the triangle inequality
and $|z|\le(\pi/2)|1-e^z|$. For the second bound the two parallel
links have a difference in chord given by a single $1\times h$
strip with both rails fixed to identity. Links along the rails
are themselves constant. To return to logarithms use

$$
 |z-z'|\le |e^z-e^{z'}|+\tfrac12(|z|^2+|z'|^2).
$$

The last terms after scaling cost $O_p(b/\sqrt\beta)$ in
$L^p$ by the first bound at $2p$, uniformly bounded here.
All strips used are strictly inside one open half, so the
neutral comparison of (S1) applies. No independence is needed.

For a face q with ordered signed entries $X_1,\ldots,X_4$ put

$$
 L_q=(DX)_q=\sum_i X_i,\quad
 Q_q=\tfrac12\sum_i X_i^2+\sum_{i<j} X_i X_j,\quad
 F_q=\sqrt\beta(U_q-1)=L_q+\beta^{-1/2}Q_q+R_q .
$$

Use all four real components, with the linear term purely
imaginary. The Wilson cost is $|F_q|^2/2$. We have the global
bounds

$$
 |F_q-L_q|\le\frac{(\sum_i|X_i|)^2}{2\sqrt\beta},\qquad
 |R_q|\le\frac{(\sum_i|X_i|)^3}{6\beta}.                       \tag{C3}
$$

Differentiate $\prod_i \exp(t X_i)$ up to three times and
integrate the Taylor remainder to $t=1/\sqrt\beta$. The ordered
Leibniz rule and unit norms bound the j-th derivative by
$(\sum_i|X_i|)^j$. [Second.lean](Second.lean) supplies another
proof by ordered multiplication given the single-factor bounds.

The true face estimate gives $\|F_q\|_2=O(1)$ by (S1) with
$k=1$. From (C2)–(C3),

$$
 \|L_q\|_2\le C,\quad \|Q_q\|_2\le C b,\quad
 \|R_q\|_2\le C b^{3/2}/\beta,\quad
 \|Q_{q+h}-Q_q\|_2\le C\sqrt{b h}.                            \tag{C4}
$$

For the last bound keep the same face orientation under
translation along the last axis. Subtract the quadratic products
one factor at a time and use (C2) at power four on each factor.

## 2. Lower bound on the normalizer

Take the boundary-restricted Gaussian trial of (G4), retaining
the per-box event $|z_e|\le1$ on all free links. At the larger b
the failure bound $C b^4 e^{-c\beta/b}$ still tends to zero.
Under this symmetric trial $\mathbb E\langle L_q,Q_q\rangle=0$
by the change $X\mapsto-X$. The trial has $\|X_e\|_p\le C_p\sqrt b$
and $\|L_q\|_2\le C$ by the path and projection bounds of (G4).
Consequently the signed mean difference of the squared radii
costs at most

$$
 \mathbb E |F_q-L_q|^2+
     2\|L_q\|_2\|R_q\|_2 \le C b^2/\beta .
$$

The trial is evaluated first with the boundary variables at
identity, before allowing them in their caps at constant cost
per incident face. The Schur complement, caps and Jacobian
bounds in (G4) now give, with $\theta=1/b+b/n$,

$$
 \log Z_G-\log Z\le C V(\theta\log\beta+b^2/\beta).             \tag{C5}
$$

## 3. The pairing with a Gaussian curl

Let D in $DX$ still denote linear curl. Denote the relative
entropy of the full true law against the full reference by H.
It is finite by the same chart and Haar argument as in (G5).
Under the reference the internal L array is an isometric image
of a standard Gaussian by $D(D^*D)^{-1/2}$ on each color.
Couple the true array to an array G with this Gaussian law so
that

$$
 \mathbb E\|L-G\|^2\le2H .                                    \tag{C6}
$$

This is the whitened Gaussian transport argument of
[Gaussian.md §4](Gaussian.md#4-conditional-entropy-and-coupling)
on both halves together. It uses only finiteness of H at this
stage. There is no need for this G to be independent of the cuts.

For a line of translated faces indexed by $0,\ldots,b-1$ in
the last direction use the Hilbert space of random quaternion
vectors with inner product $\mathbb E\langle\,\cdot\,,\,\cdot\,\rangle$
and put $g_i=G_i/\sqrt3$, $q_i=Q_i$. If there are $b-1$ faces
pad the last entry by zero for g and repeat the last valid q.
Since the Gaussian covariance on each of three colors is an
orthogonal projection, for each interval I we have

$$
 \big\|\sum_{i\in I}g_i\big\|_2^2\le |I| .
$$

For $A=C\sqrt b$ use (C4) to get
$\|q_0\|_2^2\le A^2 b$ and
$\|q_{i+h}-q_i\|_2^2\le A^2 h$, also after padding. Start by
replacing the whole line of q by $q_0$. This pairing costs
at most Ab. Bisect each interval and give each half the value
of q at its start. For halves of length h the difference in
pairing on the parent costs at most $\sqrt h A\sqrt h=A h$,
since only the right half changes. Thus each level costs at
most $Ab/2$. At singleton length this is the original pairing.
[Dyadic.lean](Dyadic.lean), theorem `dyadicPairing`,
proves the result in any real Hilbert space. Summing over at
most $C V/b$ lines yields

$$
 \big|\mathbb E\langle G,Q\rangle\big|
 \le C V\sqrt b\log(2b).                                      \tag{C7}
$$

Cauchy–Schwarz in this argument allows arbitrary dependence
between G and the true fields. Neither independence nor
Gaussianity of the actual curvature has been assumed.

## 4. Absorbing the transport cost

In this section norms and inner products without subscripts
include expectation and summation over faces. As in (G5),
dropping omitted actions and using the Jacobian upper bound gives

$$
 2H\le 2(\log Z_G-\log Z)+\|L\|^2-\|F\|^2 .
$$

Set $Q'=\beta^{-1/2}Q$. The difference of squared norms is
$-2\langle L,Q'+R\rangle-\|F-L\|^2$. Use
$-2\langle L-G,Q'\rangle\le\|L-G\|^2/2+2\|Q'\|^2$.
By (C6) the first cost is at most H and can be moved to the
left. Consequently

$$
 \begin{aligned}
 H&\le2(\log Z_G-\log Z)
    +2|\langle G,Q'\rangle|+2\|Q'\|^2+2\|L\|\|R\|\\
 &\le 2(\log Z_G-\log Z)+C V
       \big(\sqrt{b/\beta}\log(2b)+b^2/\beta\big).            \tag{C8}
 \end{aligned}
$$

Here the last line uses (C4) and (C7). [Signed.lean](Signed.lean)
checks the absorption, the symmetric trial inequality and the
consequence of retaining the signed log normalizer. Combining
(C5) and (C8) gives

$$
 H\le C V\Delta,\qquad
 |\log Z-\log Z_G|\le C V\Delta,\qquad
 \Delta=\beta^{-1/3}\log\beta .                              \tag{C9}
$$

## 5. The observation

Start a **new** coupling conditional on the cuts and the seams,
as in [Gaussian.md §§4–6](Gaussian.md#4-conditional-entropy-and-coupling).
By entropy disintegration and (C9) the squared transport cost
is at most $C V\Delta$. Use the conditional independence of the
two halves given the cuts and signs so that the standard Gaussian
on the first half is independent of the other half and the cuts.
For (G6), the mean squared error of the linearized radius is
now at most $Cb^2/\beta$ per face by (C2)–(C3). Therefore the
same random-slice and clipping proof gives the right side of
(G6) with $\Delta$ as in (C9) and $b^2/\beta$ in place of
$b^4/\beta$. Taking $M=K_0\log\beta$ there proves (C1) by the
same sequential orbit-channel comparison.

With $s_\alpha=\log(N/\beta^{2+\alpha})/12$ the two terms
in (C1) are $O(N^{-1/4}\beta^{5(2+\alpha)/4})$ and
$O(\beta^{\alpha-1/3}(\log\beta)^2)$. They vanish for
$0<\alpha<1/3$. This proves the asserted extension of (G7).
The omitted middle interval of observation noise still has
no useful uniform bound at a physical side. In particular,
(C1) deteriorates at every fixed s as the spacing vanishes.
