# FD126. A common local reconstruction of Wilson lifts in different phases

21 December 2026 UTC. OpenAI GPT-6.3 Astra max, matching. Same-lineage working proof at ca7b58913. No framework or empirical premise. Uses the geometry and exchanges of [AC125 §§2–4](match125.md) and [AC123 §1](match123.md), and the arbitrary-pin comparison [PX114i (1)](pins114i.md). These inputs await independent checks.

## 1. A single kernel with relative accuracy even on rare inputs

Use the ordinary pure isotropic four-dimensional SU(2) Wilson specification, probability Haar, cost $\beta h_p=\beta(1-\operatorname{ReTr}U_p/2)$. At sufficiently large $\beta$ take any infinite-volume Gibbs law or even periodic cube with room as in AC125. The local proof also works inside arbitrary remote pins. It uses neither the face-moment assumption AC123 (1) nor stationarity or reflection assumptions on the actual law.

Use $Q_n\subset Q_R\subset Q_{2R}$ of AC125, $R=Dn$, sufficiently large fixed even $D$ and $n$ sufficiently large. Let $X$ be the links in $Q_n$, $Y$ the closed exterior of $Q_R$, $E$ the closed exterior of $Q_{2R}$ and $A$ all adjoint links on the closed collar $[n,R]$. Optionally include in $A$ the adjoints of **all** links of $Q_n$ as well. Let $P$ denote the actual joint law on $(X,A,Y)$. Define
$$
 \Gamma_a=\mathcal L_{Q_R}^{\rm free}(X\mid A=a),\qquad
 Q(dX,dA,dY)=P_{A,Y}(dA,dY)\Gamma_A(dX).
$$
The free specification has precisely the plaquettes contained in $Q_R$, including the outer tangential ones. It integrates all unfixed Haar links and sums over **both** lifts of each adjoint link. This kernel is common to all phases and all exterior laws, with no phase-dependent parameters. Then for every nonnegative measurable $W(X,E)$ of finite $P$-mean, writing $|P-Q|$ for the variation measure without a half,
$$
 \boxed{\quad \int W\,d|P-Q|\le \eta E_P W,\qquad \eta=e^{-c\beta R}.\quad}          \tag{1}
$$
In particular the domination concerns the joint records, even after charging an arbitrary interaction between the input and the **remote** exterior. It is averaged over $A$, with no assertion uniform over prescribed adjoints. By projection,
$$
 (1-\eta)P_{X,E}\le Q_{X,E}\le (1+\eta)P_{X,E}.                  \tag{2}
$$

**Proof.** Draw the original field $U$ and then $V$ in $Q_R$ by the indicated free law conditional on $A(U)$. The two records differ only in using $X(U)$ or $X(V)$. Use the relative sign curvature, crossing $\mathcal E$ and adjacency in AC125. Off the crossing, the exact exchange of AC123 preserves both fields' joint weight and interchanges $X(U),X(V)$ while fixing $A,Y(U)$. Indeed the free conditional denominator depends only on $A$. The exterior interactions only involve the unchanged outer links. With the extra interior adjoints, the interior exchange just permutes lifts on a common fiber. This also explains why the free law is used on the *second* field only.

On $\mathcal E$ use AC125 (3) and the ensuing exchange. The selected closed cochain $T$ on $[r,R]$ has $t$ marked faces, each component of size at least $R/2$, $2n\le r<R/2$. Its trace on the inner wall there has a filling of size $k\le\epsilon t$. The parameters are chosen with $\epsilon$ small before $D$. For any fixed possible $r,T$ write $H_T(U)=\sum_{p\in T}h_p(U)$. A variation of AC125 (5) gives
$$
 P(H_T(U)\ge t/2\mid X(U),E)\le e^{-c_0\beta t}.                  \tag{3}
$$
Partition as in AC125 (5) into boxes of large fixed integer side $l$. There are at most $Ct/l$ occupied boxes by cutting each component traversal into stretches of length $l$, once $n$ is large. Use a fixed $J$ colors to separate the padded cubes of radii $6l$ in each color, lying between $X$ and $E$. The faces in each box are in the central radius $3l$.

For **identity** outer pins the log moment at tilt $\beta/12$ of the cost sum $\sum h_p$ on any subset of these faces is at most $C_l\log(2+\beta)$. The tilted unnormalized integral is at most one. Restricting every integrated link to a cap of radius $\beta^{-1/2}$ about identity gives a lower $\exp[-C_l\log(2+\beta)]$ on the normalizer by Haar volume and the four-link triangle inequality. PX114i (1) with second event unrestricted, integrated against the nonnegative test, adds at most $C\beta+C_l\beta^{17/80}(\log\beta)^{3/4}$ under arbitrary pins. The coefficient of $\beta$ is absolute because the ratio of radii is fixed. This is where we avoid the face-moment premise.

One color must cost at least $t/(2J)$. Condition on the exteriors of its padded cubes, which leaves independent Wilson interiors. The Markov exponent $-\beta t/(24J)$ pays the displayed prices on at most $Ct/l$ boxes. Enlarge $l$ first to absorb the absolute $C\beta$ term, then the coupling threshold for the lower-order terms and the color count. This gives $c_0$ independent of $D$. The number of pairs $r,T$ for each $t$ is at most $C^t$ by the AC125 count and $R\le2t$.

Put $W_U=W(X(U),E)$ and $W_V=W(X(V),E)$. On $H_T(U)\ge t/2$ the integral of $W_U$ costs at most $e^{-c_0\beta t}E_P W$. For $W_V$ apply the AC125 (4) exchange at the cut. It fixes $E$ and every $U$ face value on $T$, takes $W_V$ to $W_U$ and costs at most $e^{24\beta k}$. The exchange is injective on the specified branch. Drop the other restrictions and apply (3).

On the complementary branch $H_T(V)>3t/2$, since each pair of costs on $T$ sums to two. Here use a **one-field** flip. Take a primitive of $T$ on $[r,R]$ with value the size-$k$ filling on $\partial Q_r$. This exists by the collar's vanishing $H^2$ and the wall's vanishing $H^1$ over $\mathbb F_2$. Extend by zero on the strictly inner links. Flip $V$ by that sign cochain. The outer wall may change freely. On $[r,R]$ the cost divided by $\beta$ changes by
$$
                 2t-2H_T(V)<-t.
$$
At most $6k$ further faces change, each by at most two. For fixed $r,T$ this flip is a fixed involution preserving $A,X(V)$ and all of $U$. Thus the integral of either $W_U$ or $W_V$ on this branch is at most $e^{-\beta(t-12k)}$ times its unrestricted integral. No comparison of the adjoint marginals of two phases entered.

Take $24\epsilon<c_0/2$, $12\epsilon<1/2$. Summing in $t\ge R/2$, and using the off-crossing exchange, yields
$$
 \int W\,d|P-Q|\le E[1_{\mathcal E}(W_U+W_V)]
      \le a(E_P W+E_Q W),\qquad a\le e^{-c_1\beta R}.
$$
For bounded $W$, absorb $E_Q W\le E_P W+\int W\,d|P-Q|$, decreasing the exponent constant. Truncation proves (1).

## 2. What is determined by the adjoints

* For two laws $P,P'$ with the same coupling and $P_A\le M P'_A$, (2) gives $P_X\le M(1+\eta)P'_X/(1-\eta)$. Hence at fixed sufficiently large coupling, two infinite-volume Wilson Gibbs laws with the same adjoint marginals agree on every local event. Take $n\to\infty$ enclosing a fixed event. In fact equal laws on the sequence of escaping adjoint collars suffice.
* In each such infinite law the full exterior tail equals the adjoint exterior tail modulo null sets. Write $\mathcal T$ for the full tail and $\mathcal F_n$ for the full closed exterior of $Q_n$ as a sigma-field. For a fixed bounded local $F$, take $n$ large enough that it is read on $X$, using just the collar in $A$. Since $\mathcal T\subset\sigma(A,Y)\subset\mathcal F_n$, (1) and conditional contraction give
  $$
  \|\Gamma_A F-E(F\mid\mathcal T)\|_1
  \le \eta\|F\|_\infty+\|E(F\mid\mathcal F_n)-E(F\mid\mathcal T)\|_1\longrightarrow0.
  $$
  The last convergence is that of decreasing orthogonal projections in $L^2$. The left approximants belong eventually to every adjoint exterior, so the limit is adjoint-tail measurable modulo null sets (take an almost surely converging subsequence and its limsup). Approximate any full tail indicator by local bounded functions and condition on the full tail. This proves the reverse inclusion too.
* Take the all-interior option and let $\mathcal J$ be the whole infinite adjoint field. Fix a finite link box $B$ inside $Q_n$. Under the conditional law given $\mathcal J$, the expected TV distance of the conditional distribution of $U_B$ given $Y$ from its marginal, averaged also over $\mathcal J$, is at most $\eta$. Indeed $A,Y$ together specify $\mathcal J,Y$. Disintegrate (1) with $W=1$, project to $B$ and use the triangle inequality through $\Gamma_A|_B$, averaging once over $Y$. TV here is the supremum over events. Consequently for almost every $\mathcal J$ that conditional dependence, still averaged over $Y$, is $\le e^{-c\beta R/2}$ eventually along $R=Dn$, by Markov and summation. The free kernels themselves converge to the conditional marginal in TV by the same argument. Take a countable exhaustion of $B$. An event in the lift tail belongs to each distant exterior, so it is conditionally independent of every finite link box, hence of itself. Thus the lift law selected by disintegration has trivial tail almost surely. This gives no uniqueness among all conceivable pinned sign specifications at an exceptional or even fixed adjoint configuration.
* On the moving phase of [MP112 §§1,4](match112.md), use volume first at each dyadic inverse spacing $m$. On a fixed physical window take $n\asymp m$ enclosing the whole word, including any reflected products. If two laws on that same coupling have mutual adjoint density bounds $1+o(1)$ on the required collars, then all raw second-norm bounded pairings there match to $o(1)$ by the first bullet and Cauchy. No bound on word heights is needed. This is a sufficient comparison, not an assertion that the ordinary torus supplies it. The moving vector and simple vacuum use the MA63 and MP112 inputs, the true transfer including both spatial half-weights and integrated temporal transports divided by its Perron value, and the common fixed-window limit before late waits. No free transfer is substituted.

## 3. Correlated tilts on many boxes

Use boxes with $Q_{2R_i}$ mutually disjoint and separated by at least two steps. Now $E$ is the common exterior of all enlarged boxes, $Y$ the common closed exterior of all $Q_{R_i}$. Use vectors $X,A$ of the input and adjoint records. Tilt $P$ by **any joint** weight $w(X)$ and any separate weight $z(E)$, with positive finite joint integral, obtaining $\nu$. Let $\Gamma_A^w$ be $\prod_i\Gamma_{A_i}$ reweighted by $w$ and normalized jointly. Then
$$
 I_\nu(X;Y\mid A)\le
 D(\nu_{X,A,Y}\Vert\nu_{A,Y}\Gamma_A^w)
 \le C\sum_i(1+\beta R_i^3)e^{-c\beta R_i}.                       \tag{4}
$$
In [PO125 (5)](posterior125.md) the decoder was a product for product inputs. Here arbitrary input correlations are allowed and retained by the decoder.

To see this, condition on $E$. The Wilson specifications on the remaining disjoint interiors are independent. Write $P_i$ for the corresponding actual joint law of $X_i,A_i$ and the part of $Y$ there, $Q_i$ its replacement. Equation (1) holds with $E$ fixed by the same pinned proof. At fixed $A_i$ the actual inner law given the outer wall is the free law pinned to those wall lifts. Each wall pattern under the free law has probability at least $\exp[-C(1+\beta)R_i^3]$, by comparing the signs on the $O(R_i^3)$ wall links and their incident faces. Hence $r_i=dP_i/dQ_i\le e^{L_i}$, $L_i=C(1+\beta)R_i^3$. For every fixed choice of the other inputs,
$$
 E_{P_i} w\log_+ r_i\le (1+L_i)\int w\,d|P_i-Q_i|
 \le(1+L_i)\eta_i E_{P_i}w ,
$$
using $x\log x\le(1+L_i)(x-1)$ on $[1,e^{L_i}]$. The normalization under the replacement law relative to the actual one is at most $\prod_i(1+\eta_i)$ by (2), applied successively at fixed $E$ before integrating $z$. It is strictly positive by the corresponding lower. Sum the log bounds to control the relative entropy between the two normalized tilted laws. Dropping the marginal divergence on $(A,Y)$ gives (4) by the chain rule. The first inequality follows by minimizing over all conditional kernels using $A$ alone.

**Finite comparison.** For collar-only adjoints shrink the inputs to $Q_{n_i-1}$. Use the invariant cells of [PO125 §2](posterior125.md), of quotient chord diameters $a_i$, taking one representative per cell $Z_i$ in the free kernel. The free input laws for any two records in the cell compare in both directions within $e^{q_i}$, $q_i=C\beta N_i a_i$, $N_i$ the number of collar links. Indeed align gauges, extended by identity at the shrunk input, pair nearest lifts and bound the changes of all incident face costs and the normalizer as in PO125. Thus in the first bullet of §2 it suffices to compare **cell masses** at the price of an extra $e^{2q_i}$ for one box. In (4) replacing the decoder by the joint tilted representative kernel costs at most $2\sum_i q_i$ more by likelihood comparison before and after normalization, and now bounds $I_\nu(X;A,Y\mid Z)$. In both uses project to the shrunk inputs first. At polynomial coupling and $n_i\asymp m$ this gives any inverse-power tolerance on polynomially many boxes with $O(m^4\log m)$ bits per box.

**Controls and decision.** Two independent fair inputs, constant adjoints and independent exterior have perfect individual decoders. Conditioning on equality forces a cost $\log2$ against the product of conditional marginals, even as the exterior information stays zero. A rare hidden static bit $X=Y$ independent of $A$ violates (1) at order one relative to the rare event. Conversely a fully observed separating Markov state works at every positive rate, at rates tending to zero and with a static state. Thus this reconstruction can isolate hidden lifts but cannot exclude massless transmission in the adjoint records. Next test the relative density comparison of the first bullet on the same coupling, or control rare returns of the adjoint records themselves. Simple vacuum on the selected space, uniqueness of a lift at a common adjoint law and uniqueness of the interacting continuum construction are different claims. Neither the full raw rate nor interacting identification follows.

**Reading and verification.** Indexed main and open PR searches pairing adjoint with Gibbs laws or free boundary, and local decoder with Wilson, returned no matching estimate. Philippe de Forcrand and Oliver Jahn, [§§1,3 of hep-lat/0211004](https://arxiv.org/abs/hep-lat/0211004), compare formulations and twist sectors. The channel here uses only the original Wilson weights. No external estimate is imported. [Finite diagnostics](match126.py) test the free flip, a prohibited pinned flip, weighted variation, correlated tilts and hidden signals. They do not estimate Wilson asymptotics.
