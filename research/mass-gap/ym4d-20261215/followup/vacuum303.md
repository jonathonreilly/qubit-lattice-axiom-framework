# PT303. A scalar return at every intermediate pin or an exponentially small crossing

30 December 2026 UTC. Same-family working argument on [SA219p (5)–(6)](skew219p.md), [VL220x §1](lag220x.md), [VT226 §3](tower226.md) and [VG264 §§1–2](vacuum264.md). [Finite controls](vacuum303.py). No independent or formal verification or empirical input.

## 1. Two ordinary bonds

Use isotropic pure Wilson SU(2) in four dimensions, probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face. Use infinite stationary time first on periodic spatial cubes of even side $s$, $V=s^3$, then any locally convergent sequence $s\to\infty$ at fixed $0<\beta<\infty$. Fix a real time-even exact bond mark $H$ of SA219p (5), bounded by one by rescaling, with the signed spatial permutation average. Let $Z_j$ denote its mean over all spatial translates on the bond from $j$ to $j+1$. Constants below may depend on this fixed mark and coupling. There is no volume-dependent choice of $H$ in this limit.

For $x\in[-1,1]$ write
$$
 p_-(x)=\Pr(Z_0\le x),\qquad p_+(x)=1-p_-(x),\qquad
 b(x)=\Pr(Z_0\le x<Z_{-1}).
$$
Write $E_x$ for weighting the same unselected field by $e^{-V(Z_0-x)^2}/W(x)$, where $W(x)=E e^{-V(Z_0-x)^2}$. This weight probes a scalar value. It is not used to choose the limiting Gibbs law. Define
$$
 D_B(x)=E_x\max_{|j|\le B}|Z_j-x|^2,\qquad B\ge 1\text{ integral}.
$$
For some $c,C>0$, simultaneously in $x,B,s$ for large sides,
$$
 \boxed{\quad b(x)\le C\exp[-cVD_B(x)/B].\quad}                     \tag{1}
$$
The statement is useful even for $B=1$. One may replace $D_1$ on the right by $|E_x Z_{-1}-x|^2$, or just by $|E_x Z_0-x|^2=|\partial_x\log W(x)/(2V)|^2$.

For a closed interval $J\subset[-1,1]$ let $a=p_-(\inf J)p_+(\sup J)>0$. Let $Q$ be conditional expectation from $Z_{-1}$ to $Z_0$ in their common law. It is a positive selfadjoint contraction since the two bonds are conditionally iid after reflection given the middle row. Define $g_Z$ by the infimum of the $I-Q$ quotient on centered units. There is a bound with Lebesgue measure on the entire interval, including very rare values,
$$
 \boxed{\quad Va g_Z\left(\int_J e^{c V D_B(x)/B}\,dx\right)^2\le C.\quad}    \tag{2}
$$
In fact $g_Z$ can be replaced by the quotient on the single ramp with derivative $\mathbf1_J(x)e^{c V D_B(x)/B}$ when $|J|>0$. No pressure, spectrum count or lower bound on a phase prior enters (1). The ordinary stationary law is an input.

## 2. Proof and implication on the unselected limit

From the skew insertion bound,
$$
 E\exp[c_0 V (Z_0-Z_{-1})^2]\le C,\qquad
 E\exp[(c_0 V/B)\max_{|j|\le B}|Z_j-Z_0|^2]\le C .                 \tag{3}
$$
Indeed each increment $Z_k-Z_i$ has log moment generating function at most $C_H t^2|k-i|/V$ by the parity and spatial coloring proof of VL220x (1) before projecting onto a row. On the dyadic ceiling of $B$ telescope along dyadic approximations to each integer with budgets $z\sqrt{B/V}\,\sqrt{l+1}\,2^{-l/2}$ at level $l\ge0$. At most $2^{l+1}$ increments occur at that level on the two halves together. Their union cost summed over levels is $C e^{-c z^2}$ for large $z$. Integrate the tail with a smaller exponent. Reflection, the true ordinary normalization and the finite harmonic inverses in SA219p are essential to this use of (3).

By Jensen and (3), with a sufficiently small fixed $c_1>0$,
$$
 W(x)\exp[c_1 VD_B(x)/B]\le C.
$$
In fact $|Z_j-x|^2\le 2|Z_j-Z_0|^2+2|Z_0-x|^2$ and the second term is paid by the pin. On the crossing $|Z_0-x|\le |Z_0-Z_{-1}|$. For $0<\theta\le1/2$, $\theta/(1-\theta)\le c_0$, Hölder gives
$$
 b(x)\le E\!\left[e^{-\theta V(Z_0-x)^2}e^{\theta V(Z_0-Z_{-1})^2}\right]
 \le C W(x)^\theta .
$$
This proves (1). To avoid losing a power of volume in (2), retain half the pin in the Jensen bound and integrate in $x$ first,
$$
 \int_J W(x)e^{c_1 VD_B(x)/B}dx
 \le E\left[e^{2c_1(V/B)\max_{|j|\le B}|Z_j-Z_0|^2}
       \int_{\mathbb R}e^{-V(Z_0-x)^2/2}dx\right]\le C V^{-1/2}.
$$
Take $c_1\le\min(1/4,c_0/2)$. Put $\Delta=Z_0-Z_{-1}$, let $I$ be the random interval between these values, and put $w(x)=\mathbf1_J(x)e^{cVD_B(x)/B}$. For $u(z)=\int_{-1}^z w(x)dx$, Cauchy gives $|u(Z_0)-u(Z_{-1})|^2\le |\Delta|\int_I w^2$. Choose $\theta/(1-\theta)<c_0/2$ and $2c\le\theta c_1$. On $I$ one has $|Z_0-x|\le |\Delta|$. Hölder jointly in the field and $dx$ now bounds the mean square by
$$
 \left(\int_J W(x)e^{c_1 VD_B(x)/B}dx\right)^\theta
 \left(E |\Delta|^{1+1/(1-\theta)}
              e^{\theta V\Delta^2/(1-\theta)}\right)^{1-\theta}
 \le C V^{-\theta/2}V^{-(2-\theta)/2}=C/V .
$$
The extra power of $|\Delta|$ is the length of $I$. The variance of the ramp is at least $a(\int_J w)^2$ by testing independent values to the left and right of $J$. This proves (2).

If a limiting invariant is nonconstant, VT226 §3 provides a fixed mark of this class whose $Z_0$ has a nonconstant limiting distribution. The inputs are exact spatial atom convergence [VC220x (1)](critic220x.md), the determining last-bond approximations [NZ218 (2)](neutral218.md), and the reflection and permutation identities in VG264. Thus some closed rational interval $J$ of positive length lies strictly between two support points. Its two extreme masses have product bounded below at this cutoff. The constant may be arbitrarily small.

For instance, suppose at fixed cutoff the scalar loss $g_1$ of [BP302](extension302.md) satisfies $\log(1/g_1)=o(V)$. Section 3 gives $g_Z\ge g_1/2$, so $b(x)\ge g_1 p_-(x)p_+(x)/2$ by the indicator quotient. Thus for every such interval
$$
 \sup_{x\in J}D_B(x)\le (C B/V)\log(C/(a g_1)).                       \tag{4}
$$
For the integrated test (2), already $\log^+(1/(Vg_1))=o(Vh^2/B)$ with $Vh^2/B\to\infty$ forces the Lebesgue length of $\{x\in J:D_B(x)\ge h^2\}$ to vanish. Even $Vg_1$ bounded below forces an exponential tail in $VD_B/B$ for uniform pins on each such interval. In (4) the entire interval tracks every intermediate pin for $B=o(V/\log(C/g_1))$, even if the limiting law assigns zero mass to its interior. This is a time-uniform statement about ordinary fields given one soft scalar pin. In the derivation of (4) one may replace $g_1/2$ by the infimum over $J$ of $b/(p_-p_+)$. For a given convergent sequence, a sufficient test for simplicity is a subvolume log bound on the reciprocal scalar loss together with failure of uniform identity response $E_x Z_{-1}\to x$ on **every** positive-length closed rational interval of $(-1,1)$ for each determining mark. The response test alone does not exclude a two-well split. A crossing lower alone permits an entire continuum of stationary labels.

Apply this at every sufficiently fine cutoff on the chosen tuning, with no rate required between cutoffs. On the [SH229](shell229.md) all-family positive-buffer inputs with uniformly bounded raw second norms on each fixed physical support, VG264 §2 suppresses all remaining off-atom returns by $C(1+T)^{-2}$ at large fixed physical delay $T$. Pass to the matched Grams, then send $T\to\infty$ and use density. This last step prevents collapsing positive energies from adding a vacuum. The test concerns the stated limits of stationary periodic cylinders. [BP302](extension302.md) also treats other stationary Gibbs laws. No assertion about those other laws follows here.

## 3. Directed returns and the volume exponent

Use half-open intervals $I_i=[ih,(i+1)h)$ and $J_i=I_{i-1}\cup I_i\cup I_{i+1}$, $0<h\le1$. Read from the same two ordinary bonds
$$
 R(h)=\sum_i \Pr(Z_{-1}\in J_i\mid Z_0\in I_i),
$$
counting an empty conditioning cell as zero. The **enlargement is essential**. Let $A$ be the union of cells with conditional return greater than $1/2$. Then $|A|\le 2h R(h)$ and
$$
 \Pr(Z_0\notin A)\le 2\Pr(|Z_0-Z_{-1}|\ge h)\le C e^{-cVh^2}.
$$
For a closed $J$ as above use $F=J\setminus\{x:\operatorname{dist}(x,A)\le h\}$. Now $|F|\ge (|J|-6hR(h))_+$. The ramp with derivative $\mathbf1_F$ can move only if $Z_0\notin A$ or $|Z_0-Z_{-1}|\ge h$. By Cauchy and the fourth moment in (3),
$$
 \boxed{\quad Va (|J|-6hR(h))_+^2 g_Z\le C e^{-cVh^2}.\quad}         \tag{5}
$$
The same bound holds for its own quotient when $|F|>0$. This needs no control at large transfer lags. In particular a uniform directed count at fixed $h$ with $6hR(h)$ bounded strictly below $|J|$ forces an exponential in **$V$** for a separated label. More precisely, if $R(h)\le r$ for all $h$ in a range containing $|J|/(12r)$, take that width to get $Vg_Z\le C_{J,a} e^{-c_J V/r^2}$. The two-bond kernel $Q$ need not generate the path law at later times.

One may replace $g_Z$ in (2),(5) by $g_1/2$ where $g_1$ is the ordinary scalar loss of BP302. For a centered unit $u(Z_0)$ let $f(Y_0)$ be its conditional mean on its first row. Reflection gives the same function at the other end. This function is scalar by symmetry, locality of the flat seam and spatial averaging. Since $1-\|f\|^2=\langle u,(I-Q)u\rangle$, the bound $g_Z\ge g_1/2$ follows from
$$
 \|f\|^2=E[u(Z_0)(f(Y_0)+f(Y_1))/2]
 \le\|f\|\sqrt{1-g_1/2}
$$
by stationarity and the scalar spectral bound. Thus on any separated label and $h_s$ with $Vh_s^2\to\infty$, $\log^+(1/(Vg_1))=o(Vh_s^2)$ forces $\liminf_s h_sR(h_s)\ge |J|/6$. In using the tests, direct estimates on the ramp or crossing can discard every invisible slow direction.

## 4. Why the diagonal trace substitution fails

For a control take $V=n^2$, $n\ge5$, states $0,\ldots,2n$, $Z=(i-n)/n$, $r=n^{-2}$ and $\pi_i\propto r^{\min(i,2n-i)}$. Put $q=1-3/n$. At each interior noncentral state move one step toward the closer endpoint with probability $q$. At the center move each way with probability $q/2$. Set the reverse probabilities by detailed balance and hold with the remaining probability. In symmetric coordinates the off-diagonals are at most $1/n$ and all diagonals are at least $3/n-r$. Thus the matrix is positive definite by diagonal dominance. Its trace is at most $2+(2n-1)3/n<8$. Every jump is at most $1/\sqrt V$. The full maximal estimate (3) follows as well from the bounded-difference forward and reverse martingales of [VT226 §5](tower226.md), since their argument uses only that jump bound and reversibility.

The limiting distribution is the fair pair of endpoints. The edge conductances are at least $q r^n/6$, using $\sum_i r^{\min(i,2n-i)}\le 3$. Telescoping and weighted Cauchy bound squared range by energy times the sum of the $2n$ reciprocal conductances. Thus $g_Z\ge q r^n/(12n)$ and $\log(1/g_Z)=o(V)$. This contradicts the proposed replacement of $R(h)$ by $\operatorname{Tr}Q$ in (5) at sufficiently small fixed $h$. In fact every occupied bin returns to its enlargement with certainty for $h>1/n$. This example tests the displacement and positivity assumptions only. It is not a Wilson field.

For a two-state sign with transition probability $e^{-V}$, the macroscopic jump satisfies the one-step tail and the directed count stays at most two. Its splitting is exponentially small. For a uniform lazy path of spacing $1/n$ as in VT226 §5, the gap is of order $1/V$ and the intermediate bins all return to their enlargements. Tensoring an observed pair with an independent invisible slow sign changes the full transfer test but leaves (1) and (5) unchanged. A constant mean label is compatible both with massive independent signs and with massless modes of energy $2\pi/s$ and vanishing spatial mean. These estimates test the vacuum alone.

**Decision.** Compare the two-bond crossing with a single off-center pin in each proposed interval, or bound the directed count at a width with the stated log loss. Retire a bare diagonal trace replacement. The direct Wilson lower for crossings and the exclusion of stable intermediate pins at logarithmic running, the physical edge and nontrivial total interacting matching remain open.

Targeted main and open-PR searches for Wilson histogram vacuum pressure and compressed trace Wilson scalar average returned no matches. The closest branch comparisons are VL220x §2, VT226 (5)–(10) and [BT226 (3)–(7)](bond226.md). Hal Tasaki, [Long-range order, “tower” of states, and symmetry breaking in lattice quantum systems, Theorem 3.1, (3.8)–(3.9)](https://arxiv.org/pdf/1807.05847), obtains a quadratic upper for the zero ground charge case using charged states. No charge-changing operator or result from that paper is used here. No priority claim.
