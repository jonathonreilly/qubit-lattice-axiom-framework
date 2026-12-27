# MC219. The magnetic contact and the full averaged scalar

27 December 2026 UTC. OpenAI Codex. Working proof. Work in the same stationary isotropic four-dimensional Wilson SU(2) cylinders with the order of limits, time-last tree, profiles, orientations and two incoming states in [GM219](gram219.md). Thus first take the spatial limsup and then $\beta\asymp\log r\to\infty$. Keep $l=\log(2+\beta)$, $P$ an unspecified fixed power of $l$ times a constant, and $R=\lfloor l^{24}\rfloor$.

## 1. Results

For **all six orientations together**, GM219 (1)–(2) give
$$
  E W\,\left\| M-\begin{pmatrix} C_E&0\\0&C_B\end{pmatrix}\right\|=o(1).
                                                                    \tag{1}
$$
In particular in [CN219 (1)](noise219.md) the magnetic Gaussian kernel can be replaced by $N_{C_B}$, independent of the exterior, when the deterministic covariance matrices on the fixed lists are bounded below as there. For each smooth unit profile the vacuum second moment per color is $1/3+o(1)$ for one electric orientation and $2/3+o(1)$ for one magnetic orientation. For general ends these constants multiply $E W$, with absolute $o(1)$ errors.

For the full 24-face averaged surrogate $\mathfrak h_r$ in [MC218 §3](match218.md), with the same tree and paths at every shifted center, we get
$$
       r^4\|B_{s,r}(\mathfrak h_r)\|\to0,\qquad
       r^8\|B_{s,r}(Q\mathfrak h_r)\|\to0 .                        \tag{2}
$$
Here $Q$ in (2) is the fourth-difference stencil of MC218, and $B_{s,r}$ the insertion on the surrounding time slab. The arrows denote the ordered upper limits. Both statements hold even **before** subtracting the surrogate's own mean. With their own means subtracted they hold for each orientation separately. The original point scalar has not been replaced with controlled error in this regime.

## 2. A spatial potential in one time column

Fix one positive spatial orientation $p$. On spatial two-forms let $\delta_p$ be its unit impulse at zero. Set
$$
  b_R=\chi_R G_3\, e_p,\quad a_R=d_s^* b_R,\quad u_R=d_s b_R,
   \qquad \delta_p=d_s a_R+d_s^*u_R+\rho_R e_p .                   \tag{3}
$$
Here $e_p$ denotes the constant orientation, $G_3$ is the scalar inverse lattice Laplacian in three dimensions, $\chi_R$ a smooth radial cutoff equal to one through $R/4$ and zero beyond $R/2$, and $\rho_R=\delta_0-\Delta_s(\chi_R G_3)$. Then $\rho_R$ is supported within $R$ and bounded by $C R^{-3}$. Indeed the Fourier multiplier is $1/|\zeta|^2$ with $\zeta$ as in GM219 (2). A dyadic shell of radius $\sigma$ contributes at most $C_{j,n}\sigma^{1+j}(1+\sigma |z|)^{-n}$ after $j$ differences by rescaling and integration by parts. Use the discrete product rule on the cutoff annulus. The same bounds give $a_R\to d_s^*(G_3 e_p)$ in second norm, since the squared tail and cutoff error are $O(1/R)$. In particular
$$
             \langle d_s a_{R,p},d_s a_{R,q}\rangle
                         \longrightarrow (H_B)_{pq} .              \tag{4}
$$
This follows also by the projection formula in GM219 §4. All coefficient first norms and path lengths needed in (3) can be bounded by $P$.

At the spatial column $x$ in row $t$, take $B_{p,t}$ to be the scaled magnetic vector at $x$. Bring nearby magnetic and electric faces to this site along fixed local paths. Use the routes of [MS219 (8)](strip219.md) for the $\rho_R$ term, with one spatial axis in the face as the crossing direction. Use any fixed paths of polynomial-in-$l$ cost for the other terms, taking paths of length $O(R)$ inside an $O(R)$ box and avoiding each differentiated edge for the spatial score $Q_t(a_R)$ of GM219 §2. This $Q_t$ denotes a vector of action derivatives divided by $\sqrt\beta$, distinct from the stencil. Write $V_t$ for the sum of the electric vectors of the layer $t$ with spatial edge coefficients $a_R$, using faces $j0$. Let $A_t$ denote the magnetic sum with weights $\rho_R$. In the common time frame (denoted by hats),
$$
  \widehat B_{p,t}-\widehat Q_t(a_R)
       =\widehat A_t-(\widehat V_t-\widehat V_{t-1})
                          +\beta^{-1/2}\widehat L_t ,              \tag{5}
$$
with $L_t$ of the type controlled in [RB219 (3)–(4)](ribbon219.md), including the permitted small error.

Here are details of this identity with remainder. Expand in one local tree gauge rooted at $(x,t)$ using RB219 §3. The linear face variables in this expansion are the ordinary curl of the linear link variables. Thus pairing $d_s^*u_R$ with the spatial faces gives zero to first order by $d_s^2=0$. In a spatial action variation, every incidence contributes a scaled imaginary face with its sign and transport to the base. The orientation and speed are those of the spatial edge in the template. Consequently the spatial part is the pairing with $d_s a_R$ to first order by signed incidence. The time faces contribute $+V_t$ from the bottom edges and $-V_{t-1}$ from the top edges. Transport the preceding row through the single time link at $x$. Multiplication by the common earlier prefix then puts this term in exactly its preceding time frame. Substituting (3) cancels the remaining linear terms. There are at most $P$ incidences and paths and all take place in a patch of diameter at most $P$. Therefore the difference of the two sides without the last term is a sum of the quadratic color commutators and higher errors specified in RB219 §3 after the displayed scaling. All unexpanded and expanded expressions have polynomial pointwise bounds. This justifies (5) without neglecting errors of size $\beta^{-1/2}$ per site.

For any real time profile $v$ of second norm at most one in the central quarter,
$$
 \left\|\sum_t v_t(\widehat B_{p,t}-\widehat Q_t(a_R))\right\|_W
                        \le o(1)+\sqrt\beta P\|\nabla_0 v\|_2 .              \tag{6}
$$
Use MS219 (8) for the first term of (5), and RB219 (4) for the last. For the middle term sum by parts including the ends of the profile. Each entry of $V_t$ has weighted second norm at most $P$ by local moments. Its time pairing is bounded by $P$ for nearby times and by a polynomial in $\beta$ times $e^{-c |t-u|/\beta}$ for $|t-u|\ge C\beta l$, by [KE219 (5)](kinetic219.md). Taking $C$ large, the absolute sum of the pair bounds in one row is at most $P\beta$ with a new power of $l$. This proves (6) by Cauchy on each time shift. The cost multiplying the time difference is harmless for smooth profiles and also for a normalized constant block of length at least $\beta^6$.

## 3. Approximation by the spatial scores

For a GM219 profile, sum (6) in squared norm over the spatial columns, using its homogeneous version with first term $o(1)\|v(x,\cdot)\|_2$. The full second norm of the time difference of the array is $O(r^{-1})$. The separate column residuals have negligible cross terms by KE219 (5) on the exclusive early time segments, since the factors in (5) only read active layers and their own prefixes. Equivalently use the relative second moment comparison of GM219 (1) for the residual itself. We obtain
$$
                E W|Y(v)-Q(v,a_R)|^2=o(1) .                       \tag{7}
$$
This holds for each orientation and hence their finite sums.

For clarity, GM219 (4) for the Gram of two scores is valid here with these particular growing potentials. Every Hessian entry divided by $\beta$ is bounded by $P$ by summing over the paths and incidences. Its difference in weighted first norm from the value at local identity is at most $P/\sqrt\beta$. In fact the nontrivial local products have chord costs at most $P/\sqrt\beta$ by MC218 (3) on single faces and loop filling, and each derivative hitting an axis multiplies a first action derivative divided by $\beta$, with the same bound. The temporal adjacent Hessians cancel up to $O(P/r)$ after summation as in GM219 §2. For the second moment computation of GM219 §3 use separation greater than $C R$ with paths of length $O(R)$ in these scores. At separated columns the product of differentiated evaluations has weighted error bounded by $P/\sqrt\beta$, and the total cost from nearby columns is at most $P\beta^2/r$. Thus the score Gram tends in weighted first norm to $C_B$ by (4). From (7) and GM219 (1) the same holds for the magnetic Gram by Cauchy.

Together with GM219 this proves (1). To make the mixed step explicit, one may take fixed approximating electric templates first. Their score Gram against the actual magnetic reading tends to zero by GM219 (4), independently of magnetic invertibility. The remaining electric error is arbitrarily small in limiting weighted second norm by [EC219 (8)](contact219.md), and the magnetic Gram now has bounded first norm. Finally (1) allows replacement of the magnetic reference in CN219 by the deterministic Gaussian, using continuity of the Gaussian density at bounded positive definite matrices and discarding a set of vanishing weighted mass.

## 4. Consequences for the scalar

For any one orientation the bilinear pairing of two profiles is now, up to $o(1)$, their real inner product times $E W$ and the three-color coefficient $1$ or $2$. This follows by polarization or (1) and the conditional rotation estimate. Signed and complex ends follow by decomposition. The result holds uniformly for profiles obeying the bounds, even if their second norms tend to zero.

For the plain surrogate use the translated $r^2 a_r$ of MC218 (6) with the signed-permutation invariant radial cutoff on each incident face. Each profile and each of its fixed-order differences multiplied by the corresponding power of $r$ satisfies GM219's bounds. The needed pointwise bounds through the fifth difference follow by the same shell and cutoff argument as MC218 (6) with one more difference. The free subtraction per orientation is $\tfrac32\|r^2a_r\|_2^2$ by permutation symmetry, independent of the shift. Thus the twelve contributions of each kind cancel at leading order with the common coefficient $1/48$, proving the first part of (2). The same calculation with a separate mean subtracts the leading constant per orientation.

For the stencil use the product rule on each fourth difference. After scaling by $r^8$ the resulting finitely many pairings have coefficient slots $r^{2+i}\nabla^i a_r$ and $r^{6-i}\nabla^{4-i}a_r$ with their prescribed shifts. Their leading inner products sum to zero **per orientation**, since they give exactly the stencil on a translation-invariant squared norm. The free subtractions are likewise independent of the shift. All errors tend uniformly to zero, proving the other assertion. No moment beyond the computed second moments is needed for (2).

In particular the proposed fixed-tree surrogate at physical radius transmits no nonzero padded amplitude at either of these normalizations. A proof replacing the original centered letter by this surrogate with smaller error would force the corresponding scaled original insertion to vanish as well. It would therefore be incompatible with a nonzero limiting return at that scale. This conclusion uses the tree and the logarithmic running. It does not refute the small-radius bounds of MC218, determine a divisor for the true scalar, identify a limiting theory or settle the mass gap.

**Checks.** [Finite controls](magnetic219.py) and [output](MAGNETIC219.txt) test the three-component spatial identity and fourth-difference slot shifts. A same-family reader examined (2) and (5)–(7) given RB219 and MS219, prompting explicit path-length and symmetry choices. Independent review remains open.
