# TL125. Stop the common-period comparison before the last spatial line

21 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-family working proof. Independent verification is open. Use the pure isotropic four-dimensional Wilson SU(2) law, probability Haar, plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$, both spatial halves and all temporal transports, and each transfer's actual Perron normalization. No empirical or framework input.

## 1. A shorter list of periods

Use [MP112 §§1,4](match112.md)'s moving volume-first phase with the stated existence, axial and diagonal positivity, symmetry and ergodicity inputs. Use [MA63 (2)](match63.md), [PE55 (1)–(2)](period55.md), [TT62 §§3–4](tensor62.md) and [TL124 (1)](lifts124.md). At that same coupling set $s=m^{12}$, $S=s/m$, $L=2d\sim Cm\log S$, $C>0$. Here $m$ is dyadic inverse spacing. Let $g_p=\log Z^0_{2p}$ at the auxiliary side $s$, $d_s=\log\lambda_s-s^3p_\infty$, and $G_p$ the log sum with **one common list** of past-projection weights per axis from TL124. Thus
$$
 0\le G_p\le g_p,\qquad s d_s\le14(\log8+g_{s/4}),\qquad B_p=G_p+3p d_s.
$$
Let
$$
 D=\lceil\log^2 S\rceil,\quad v=mD,\quad
 P=\lceil A s/\sqrt v\rceil,\qquad
 \mathcal D=\{2^j d:j\ge0,\ 2^j d<P\}
$$
for a sufficiently large fixed absolute $A$. Then $P/m\asymp S^{21/22}/\log S$. Suppose, on one common subsequence, for $0\le\delta<3$,
$$
 B_d\le S^{\delta+o(1)},\qquad
 \boxed{\quad P d_s+\sum_{p\in\mathcal D}(p/P)^2G_p=o(s).\quad}       \tag{1}
$$
These conditions give a simple vacuum and edge at least $(3-\delta)/C$ on the bounded buffered completion of TL124, including the motion witness. They remain unproved for the Wilson integrals. In the version using $g_p$ in place of $G_p$, it suffices to require $g_d\le S^{\delta+o(1)}$ and the displayed sum with $g_p$ alone. Indeed its last term controls $g_{s/4}/4$ for large $m$, and the early pressure correction is $O((d/s)(1+g_d))$. Each $g_p$ can in turn be replaced by [NW124 (1)](neutral124.md)'s information $I_{2p}$ on the two adjoint walls with separate seam averages, at that very period. Its uniform additive error costs $o(1)$ in the weighted sum.

In particular $I_L=o(s)=o(S^{12/11})$ alone suffices for edge $21/(11C)$, by monotonicity of $g_p$. This one-period implication already follows from TT62 with the two MA63 returns and the neutral comparison. The further gain in (1) is to allow a much larger short price without continuing to lags of order $s$. For example it suffices, in addition to the early power on $g_d$, to have $g_u=o(s)$ at one $u\ge d$ with $u/m\le S^{a+o(1)}$, $0\le a<(3-\delta)/2$. For $u<P$ charge the terms before $u$ by $O((u/P)^2g_d)$, and the rest by $O(g_u)$. For $u\ge P$ the exponent condition already gives $g_d=o(s)$.

## 2. The entropy of the last array

For a centered real bounded gauge-invariant reading $F$ of raw norm at most one, supported at times $[0,mW]$ and spatial widths at most $mW$ for fixed integer $W$, choose $J\ge2$ fixed with $|F|\le J/2$. Draw signs of means $F_i/J$ at translated positions, with separate coins given the field. Write
$$
 H_p=\lfloor s/(64p)\rfloor,\qquad M=H_d,\qquad N=H_v.
$$
The last array has $N$ sites in $x$ at pitch $4v$ and $H_P$ sites in each of $y,z$ at pitch $4P$. In order $x,y,z$ let $l_i$ predict $F_i$ from all earlier signs in this array. Then
$$
                         \eta=\max_i E l_i^2=o(1).                    \tag{2}
$$

Here the needed point in applying TT62 is geometric. In one $x$ plane there are at most $H_P^2\le v/(64A)^2$ signs. In TT62 §3 expand the predictor divided by $J$ in Walsh functions of just its earlier signs on this plane. The remaining coefficients are unit bounded functions of entire earlier planes. For each term the three groups have centers $x<0$, $x=0,y<0$, $x=y=0,z<0$ relative to the current mark. In the negative coordinate the distance is at least $4D$ in physical units, since $P\ge v$ eventually. Every retained center has the coordinate of its next cut zero. Thus the three cuts $t+x=-D/8$, $t+y=-D/4$, $t+z=-D/2$ have exactly the required separations, including earlier reflected copies. Enlarging transverse pitches causes no error. Only the original combined mark remains near time zero after the three squarings. The TT62 mesh approximation (6) applies with log cost $O(1+H_P^2+\log J)$, below any required small multiple of $2^{-100}mD$ on choosing $A$. Its chronological functions have modulus bounded by the two returns in TT62 (1) on the final verticals, both $o(1)$ by MA63 for $F$ and its time reversal. TT62 §4's strip argument therefore gives (2). No upper on the count in the earlier whole planes has been used.

Let $h$ be array entropy divided by its number of signs, in nats. Each sign has mean zero. For conditional mean $u$ its deficit from $\log2$ lies between $u^2/2$ and $u^2$, by Pinsker and $\log(1+x)\le x$. Thus (2) gives $\log2-h_{\rm last}\le\eta/J^2$.

## 3. Fill both transverse directions

Keep the $x$ line fixed. Use any two or three of $y,z,t$ with pitches $4p$ and counts $H_p$ in the respective axes. Inserting a new axis at pitch $4p$ into an array of $n$ signs decreases $h$ by at most $B_p/n$. Indeed each copy against all its predecessors costs at most $B_p$ by TL124 (1), with width $\le mW\le p$, lag $p$, and all transverse spans $<s/8$. Chain over copies. Deletion increases $h$. No reflected vector is taken on the arrays extended in time.

For each $p\in\mathcal D$ in descending order put $u=\min(2p,P)$. Starting at $y_u,z_u$, insert $t_p$, drop $y_u$, insert $y_p$, drop $z_u$, insert $z_p$, drop $t_p$. This returns to the original orientation. The loss per sign is bounded by
$$
 \frac{B_p}N\left(\frac1{H_u^2}+\frac1{H_u H_p}+\frac1{H_p^2}\right)
 \le \frac{3B_p}{N H_u^2}.
$$
For the resulting $n=M^2N$ signs $X$ let $q_i$ predict $F_i$ from the earlier signs in any fixed order. The entropy chain gives
$$
 \frac1n\sum E q_i^2\le 2\eta+
 \frac{6J^2}N\sum_{p\in\mathcal D}\frac{B_p}{H_{\min(2p,P)}^2}
 \le 2\eta+\frac{C_1J^2}s
 \left(Pd_s+\sum_{p\in\mathcal D}(p/P)^2G_p\right).            \tag{3}
$$
Indeed $H_u\ge s/(128u)$ eventually, $N\asymp s/v$, $vP^2\asymp s^2$, and $\sum p^3=O(P^3)$. This comparison retains $\asymp s$ signs at the last scale. Counting them as independent draws would not justify (3).

Average $q_i$ over coins at fixed field to get $Q_i$, put $U_i=F_i-Q_i$, and take $Y$ to be the opposite real array across time gap $d$. Then $E U_i^2\le1$ by projection, and the opposite $U_i'$ is readable from $Y$. As in TL124,
$$
 \sum_i\langle[U_i],R_\mu^d[U_i]\rangle
 =\sum_i E[(JX_i-q_i)U_i']\le J\sqrt{2n I(X;Y)}
 \le J\sqrt{2n B_d}.
$$
The first inequality conditions on $Y,X_{<i}$ before binary Pinsker and Cauchy. For $H=-m\log R_\mu$, raw contraction and the triangle inequality on the normalized direct sum give
$$
 \|1_{[0,E]}(H)[F]\|\le
 \left(n^{-1}\sum E q_i^2\right)^{1/2}
       +\left(2J^2 e^{LE/m}B_d/n\right)^{1/4}.                    \tag{4}
$$
Now $n\asymp_C S^3/\log^4 S$. Equations (1)–(4) exclude all weight through each $E<(3-\delta)/C$. Use MA63 §4's fixed-window Gram limit, continuous spectral cutoffs in $e^{-H}$ and density, with clipping for uniformly integrable raw squares. On that span every nonzero centered survivor after any limiting wait has further norm ratio at most $e^{-(3-\delta)t/C}$ over $t>0$. Arbitrarily small fixed limiting overlaps are detected. This gives no normalization of disappearing outputs after growing cutoff waits and no rate for the unrestricted raw second-norm completion.

## 4. The motion lower and controls

With $\delta_{\rm mot}$ and $E_*$ as in [round 124 §1](sources124-slow.md), every fixed $E>E_*$ with $CE<4$ at the moving phase satisfies
$$
 \boxed{\quad g_d\ge c_E\min\{s,\ S^3 e^{-LE/m}/\log^3 S\}.\quad}    \tag{5}
$$
Constants may depend on the fixed test and $C$. In particular $I_L=o(s)$ fails for $C<21/(11E_*)$ on the given premises.

Indeed center a near-maximizer of MP112 (1), taking $J=4$. Its raw norm is at most one. The spectral integral of $e^{-4x}-e^{-8x}$ is at least $\delta_{\rm mot}-o(1)$. This function is at most $1/4$ and on $x>E$ its supremum is strictly below $\delta_{\rm mot}$. Thus the left side of (4) is at least a fixed $q_E>0$. For (5) take $D=\lceil K_E\log S\rceil$ with sufficiently large fixed $K_E$ and redefine $v,P,\mathcal D$ accordingly. Only $2\eta\le q_E^2/16$ is needed. Here are details of this change in TT62 §4.

Choose a fixed $b>0$ with $4e^{-b}<q_E^2/16$. Stop halving the strip widths at $r_j\in[H_0,2H_0)$ for a fixed $H_0>W$ large enough that MA63 bounds both return norms there by $e^{-2b}/4$. The recurrence TT62 (7) gives errors at most $\exp(-c m H_0)$ on the final verticals, since $mH_0\to\infty$ and the ratio of log cost to initial $m r_0$ is as small as needed by choosing $A$. The remaining height $h_j\ge128r_0\ge c' D$ and the initial log cost $L_0=O(1+v)$ give the horizontal contribution at zero bounded by
$$
 3(L_0+2+b)\exp[-\pi h_j/(4(W+r_j))]=o(1)
$$
upon choosing $K_E$ large after $H_0$. The verticals cost at most $-b$ in log modulus. The mesh error at zero is $o(1)$. This proves the required bound on $\eta$. Thus $n\asymp_E S^3/\log^3 S$. If the prediction term in (4) is at least $q_E/2$, (3) and $P d_s\le14(P/s)(\log8+g_d)$ force $g_d\ge c_E s$. Otherwise $B_d\ge c_E n e^{-LE/m}$. The additive $O(d/s)$ in $B_d\le g_d+42(d/s)(\log8+g_d)$ is negligible in this second case because $CE<4$.

**A logarithmic improvement in (1).** Its conclusion still holds with $P$ replaced throughout (1) and its dyadic index set by $P_*=\lceil s/\sqrt{m\log S}\rceil$. Indeed for any prescribed prediction tolerance repeat the proof of (5) through the strip estimate, choosing a sufficiently large fixed $K$ after the tolerance and the support. For $D=\lceil K\log S\rceil$ the actual terminal pitch parameter is asymptotic to $A P_*/\sqrt K$. Take $K>4A^2$. The sum up to the actual terminal parameter costs at most a fixed multiple of the one up to $P_*$ and the pressure term only decreases. Take the cutoff limit before sending the tolerance to zero. In particular, besides the early power, one can require merely
$$
   g_u=o(s),\qquad (u/m)^2g_d=o(S^3/\log S),\qquad u\ge d.             \tag{6}
$$
Indeed $s(P_*/m)^2\sim S^3/\log S$. Split the sum at $u$ as in §1. This also works with the two wall informations at $2u,2d$ in the NW124 range. At $u\ge P_*$ the second condition forces $g_d=o(s)$ directly.

**Separation of prices.** For an auxiliary positive product transfer with trivial charges and all weights one, take $S^2$ symmetric binary coordinates of physical energy $S^{-1/3}$ and $\lfloor S^{1+1/22}\rfloor$ of energy $S^{-2}$. Take zero pressure defect for this comparison. At period $2p$ a coordinate of energy $e$ contributes $\log(1+\exp(-2pe/m))$. The first group costs order $S^2$ at every subpower physical lag and fails TT62 (2). The second costs order $S^{1+1/22}$ even at $s/2$, failing the full sum of TL124 (3). In (1) the first group costs at most
$$
 O\left(S^2(m S^{1/3}/P)^2\right)=S^{25/33+o(1)}
$$
by summing the dyadic squares below $m S^{1/3}$ and their exponential tail above. The second costs $O(S^{1+1/22})$. Both are $o(s)$, and the early power is two. These are price tests outside the four-axis Wilson setting. A local unit coordinate of such a vanishing energy would violate MA63 (2). For a fully hidden independent factor the projection on every centered tensor with that factor vanishes at every lag. A visible rare binary coordinate of any nonzero stationary mass instead has weight one if the past observes it exactly in the stationary reference. Neither rarity nor reuse generates new independent positions.

A product of $S^3$ binary levels at any fixed energy $e>0$ passes (1). The early exponent is at most $\max(0,3-Ce)$, and the weighted sum divided by $s$ is $O(\log^4 S\,e^{-Le/m})$ by dyadic summation. The zero-deleted massless gas with momenta $2\pi j/S$ fails every strict early power because $\gtrsim(S/\log S)^3$ nonzero momenta have bounded exponent. No Wilson wall is assigned to these controls.

## 5. Reading and decision

Followed [the saved reading](reading-alpoge.md). Reopened Levent Alpöge's [November outline](https://alpo.ge/remark.pdf) pp. 1, 3–4, items 8–10, 12 and 14–16. Lift count, normalization, common Bessel period and extra averaging have distinct roles. In the [November source mirror](https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src), Formalism/ThetaLiftIndependence/Statement.lean 10–45 keeps the intermediate weights and every denominator. Under Development/AbelianVarietyTheory/Proofs, DecoratedLatticeProofs/IteratedThetaUnfoldingOfWeilDatumDescent.lean 15–16 invokes double unfolding and rank-zero Fubini. TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41 alternates two moves and uses the even top. DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 90–149 carries both constants, rapid decay and a common finite support into the final interchange.

Separately reopened the December Alpöge–Anonymous–Claude [distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). In [project-zeros mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P) M40988 12–28 defines an integrated comparison, M29208 18–58 the shares and displaced cutoff, M56340 291–328 sums weighted singleton bounds, M62381 21–57 uses strict slack before rounding, M98999 56–109 prices truncation and displacement separately, M13249 24–37 joins the inputs. Selected unofficial files only, without archive comparison or Lean replay. Here the common object is the same conditional projection at every lag. The stopping scale comes from the number of signs in one plane affordable in TT62. No arithmetic assertion supplies a Wilson inequality.

Main-code and open-PR searches on Wilson replication, maximal correlation, reflection positivity and entropy, and a general search on reflection-positive Gibbs fields and spatial entropy supplied no additional estimate used here. [Finite diagnostics](lifts125.py) test the entropy exchange, common weights, adverse controls and exponent arithmetic. Priority goes to the two-period test of §1 when the short price exceeds $s$. Loss of diagonal positivity in the chosen phase would remove (2) and require returning to TL124. Independent review, actual upper bounds, the full raw rate and interacting identification remain open.
