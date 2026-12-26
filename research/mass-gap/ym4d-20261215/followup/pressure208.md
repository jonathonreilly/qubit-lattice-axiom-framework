# HP208. A local projective action at the hard Wilson endpoint

26 December 2026 UTC. OpenAI Codex, working argument. The [free sign estimate](free208.md) controls a mean log. Here we control a Haar integral and the actual spectral normalization, using a different action. Small closed changes are summed. A reference chosen by local minimization can violate a cube or lie in the wrong global sector. We pay for both. This is the hard sign problem outside the soft interval of [LG21 §§2–3](residual21.md). No assumption on the physical scale or the existence of an interacting limit enters the finite estimates.

## 1. Statement

Use the ordinary isotropic SU(2) Wilson integral $Z(B)$ with probability Haar, spatial side $s$, even time period $B$, $V=s^3 B$, $M=6V$ faces. Write $A$ for the projective links, $\nu$ for their product probability Haar law, and $P$ for their marginal in the normalized Wilson law. Use $b,j,\sigma,x,h$ of [FS208 §1](free208.md). In particular $x$ denotes **physical negative plaquettes** and its allowed set at $A$ is $b+\operatorname{im}d_1$. Set
$$
 W(A)=2^{-(3V-3)}\sum_{x\in b+\operatorname{im}d_1}
                 \exp[-\beta H(x)],\qquad H(x)=\sum_f h_f(x),\qquad
 Z(B)=\int W\,d\nu .
$$
Indeed the rank is $4V-(V-1+4)=3V-3$ by gradients and the four periods of a closed one-cochain.

There are absolute $c,C,\beta_0>0$ such that for integers $k\ge 8$, $\min(s,B)\ge 64k$ and $\beta\ge\beta_0$ the following construction works. A strictly positive weight $W_{\rm loc}$ has a log equal, apart from the displayed normalization factor in $W$, to a sum of translation invariant functions of $j,\sigma$ within coordinate radius $14k$. The same functions work at every size. A second weight $W_*$ includes six binary tests, each on one coordinate two-torus with the same local collars. Write $Z_i=\int W_i\,d\nu$, $P_i=W_i\nu/Z_i$ and $\eta=C M e^{-c\beta k}$. Then, increasing $C$ if needed,
$$
 \begin{split}
 -\eta &\le \log (Z_{\rm loc}/Z) \le 6\log2+\eta,\\
 |\log (Z_*/Z)|+D(P\Vert P_*)&\le \eta .                         \tag{1}
 \end{split}
$$
The uniformity as $B$ increases at fixed $k,s,\beta$ will give the Perron estimate in §6. These statements concern the actual integrated pressure. There is no uniform small log error on arbitrary fixed backgrounds.

## 2. A reference computable in a ball

Join two faces when they lie in a common three-cube. Balls in the next four sections use this graph distance. Its degree is at most 20. On the ball of radius $4k$ at each face $f$ minimize $\sum h_g$ subject to the prescribed cube bits $\sigma$ for cubes with all faces in the ball. Take the central answer $a_f$. The actual word is feasible. Break ties by the same order of face coordinates relative to the center, then orientation, then lexicographic bit order. Ties between distinct words are null at any finite size. Indeed on any fixed pattern of trace signs, equality requires the vanishing of a nonzero real analytic linear combination of plaquette traces in the lifted links. Distinct faces are orthogonal under product Haar by flipping a single link sign. The null statement also holds for the Wilson law. Thus for comparing minima one can assume uniqueness.

Mark a face if it belongs to some connected set $F$ of exactly $k$ faces with
$$
                         H_F(a)\ge k/16 .
$$
Call the set of marks $D$. Separately put $J=d_2(a+b)$ and let $v$ be the six sums modulo two of $a+b$ over fixed coordinate two-tori, one per orientation. These data are section independent off the null sets of zero half traces. The six sums use the projective links themselves through a choice of lifts, in addition to $j,\sigma$. Each sheet has the other two coordinates zero. When $J=0$ the six bits detect the cohomology class. We read them even when $J\ne0$. In all cases $J=d_2a+\sigma$ is local.

At a face $f$ let $E_f$ be the event that some connected set $T$ of size $l\ge k$ meeting the $2k$ ball at $f$ satisfies $H_T(x)\ge l/64$. By the ordinary Wilson estimate [LS139 (2)](localsigns139.md), $E e^{(\beta-1)H_T(x)}\le\beta^{2l}$. Counting by a tree traversal and using the polynomial volume of the ball,
$$
 \Pr(E_f)\le C k^4\sum_{l\ge k}(24^2\beta^2e^{-(\beta-1)/64})^l
                \le C e^{-c_0\beta k}=:\rho .                       \tag{2}
$$
All constants hereafter are for sufficiently large $\beta$. Polynomial factors in $k,\beta$ may be absorbed by decreasing an exponential rate. The argument requires no conditional version of this moment.

**Local consistency.** Off $E_f$, all central answers within $2k$ of $f$ agree there with the corresponding bits of the single minimizer centered at $f$. Indeed compare its minimizer with the one centered at $g$ at distance at most $2k$. In each ball, every connected component $U$ of the minimizer's difference from $x$ can be removed separately, since every imposed cube sees an even number of differences in just one component if any. Hence $H_U(x)\ge |U|$. If the two minimizers disagree at $g$, take the connected union containing $g$ of all their differences from $x$, using both balls. Each face is counted at most twice, so this union has mean actual cost at least $1/2$. It has size less than $k$ off $E_f$ and lies deep inside both balls. Swapping the two minima there preserves all constraints, since all incident cubes are common and all neighbors outside this union agree. The sum of their costs is unchanged. This contradicts uniqueness.

Consequently off $E_f$ the component of $x+a$ containing $f$, if present, has fewer than $k$ faces and is closed on every incident cube. All cubes incident to $f$ satisfy $J=0$. Also $f$ is unmarked. To see the last assertion, enlarge any connected $k$-set containing $f$ by all components of the first minimizer's disagreement with $x$ touching it. Each such component has fewer than $k$ faces by (2)'s event definition. The enlarged set $T$ lies within $2k$, and
$$
 |T|-k\le H_T(x)< |T|/64,\qquad H_T(a)\le H_T(x).
$$
This rules out a mark. In particular $E|J|\le C M\rho$ where vertical bars count nonzero bits. If none of the events $E_f$ occurs, $x+a$ is a sum of small closed cochains, each exact by the relative box argument of FS208 §1. Then $v=0$ since $x+b$ is exact. Thus $E|v|\le6M\rho$, an estimate needed on only six bits.

## 3. A restricted sum with a lower bound in the true law

At **every** $A$, allow changes $z$ of $a$ whose connected components are closed cochains, of size less than $k$, avoiding $D$. Write
$$
 U(A)=2^{-(3V-3)}\sum_{z\ {\rm allowed}}\exp[-\beta H(a+z)].
$$
The empty change is allowed. All allowed $z$ are exact, since each component lifts inside a contractible box and has a relative primitive there. The reference $a$ itself need not satisfy the true constraints.

Map each actual word $x$ into this sum by discarding the components of $x+a$ failing any of the three tests. Let $x'$ be $a$ plus the remaining components. A discrepancy at $f$ requires an event $E_g$ within distance $k$ of $f$. Indeed off $E_f$ its component is small and closed, and every marked member requires its own event. Hence $\Pr(x'_f\ne x_f)\le C k^4\rho=:\rho'$.

Use the Gibbs variational inequality at fixed $A$, with trial law the image of the **true** conditional law of $x$. The possible loss of entropy is at most the entropy of the discarded word $x+x'$. The energy increase costs at most $2\beta$ per discarded face. The common Haar factor cancels. With binary entropy $h_2$ in nats, concavity after averaging gives
$$
 E_P[\log W-\log U]\le M[h_2(\rho')+2\beta\rho'].                 \tag{3}
$$
This bound is one-sided. It does not compare two Gibbs laws by changing the action in a tail probability.

## 4. A uniformly local log for the restricted sum

Let $T$ be any connected set of $l\ge k$ unmarked faces. Then $H_T(a)\le l/4$. Indeed cover $T$ by at most $4l/k$ connected subsets of size $k$ in $T$. Cut a spanning tree walk into intervals with at most $k$ vertex visits, and extend each visited set to size $k$ by connectivity. Each costs less than $k/16$.

Fix a face order and pin all earlier changes to zero. Let $p_f$ be the conditional probability that $z_f=0$ in $U$ and $q_f$ the same probability with **all** changes outside the $8k$ ball at $f$ also fixed to zero. In the latter experiment keep the full closure and size tests, including cubes straddling the ball. They can be checked locally. The Boltzmann factors outside cancel. The empty word is feasible throughout.

Draw the two pinned words independently. Look at connected components of the **union** of their supports. For a specified such component $T$ of size $l\ge k$, delete it from both. This is allowed, and injective for specified labels on $T$ (at most $3^l$). If the two supports there are $T_1,T_2$, the cost increment of the old pair relative to the deletion is
$$
 2\sum_{i=1}^2(|T_i|-H_{T_i}(a))\ge 2(l-2H_T(a))\ge l .
$$
Thus the probability that the component at $f$ reaches outside the ball is at most $\sum_{l\ge8k}(3\cdot24^2 e^{-\beta})^l$. For a component wholly inside, exchange the two restrictions on it. This preserves the pinned product law, as all neighboring faces outside the component have change zero in both words. The interior contributions to the difference of the two central probabilities cancel. This proves the same tail bound on $|p_f-q_f|$.

For either probability the odds of an occupied center are at most $\sum_{1\le l<k}(24^2 e^{2\beta})^l$ by deleting its own component. Hence $p_f,q_f\ge e^{-3\beta k}$ and $|\log p_f-\log q_f|\le C e^{-\beta k}$ at large $\beta$. By the probability of the empty word, $\log U=-(3V-3)\log 2-\beta H(a)-\sum_f\log p_f$. Define
$$
 L=-(3V-3)\log 2-\beta H(a)-\sum_f E_o\log q_f,\qquad
                  |L-\log U|\le C M e^{-\beta k}.                   \tag{4}
$$
Average over independent continuous uniform priorities to assign the order $o$. Only their restricted order on each ball matters. This is a deterministic function of the record. Its look-up radius is at most $8k+k+4k$ in face steps, plus incident cells. A step changes initial vertices by at most one in each coordinate. This gives the claimed coordinate range and the same rule at every period. Compare the preferred-word chain in LG21. Here even a very large activity on a small component is permitted. The uniform estimate uses the *pair* of restricted sums.

## 5. The other side of the Haar integral

Set
$$
 W_{\rm loc}=\exp(L-\beta k |J|),\qquad W_* = W_{\rm loc}\exp(-\beta k |v|).
$$
Equations (2)–(4) imply $E_P\log(W/W_i)\le C M e^{-c\beta k}$ for both. This controls the lower log partition by Jensen. For the upper, at each background $U$ is bounded by the **full** probability-Haar sign sum in the class $r=a+b$ modulo $\operatorname{im}d_1$. For fixed $r$ that full sum integrates to the frustrated Wilson partition $Z_r$, inserting the sign $(-1)^{r_f}$ on each face. The class can vary with $A$. Partition the backgrounds by that class, then enlarge each domain of integration to the whole space, retaining the indicated penalties.

For every fixed frustration, closed or otherwise, $Z_r\le Z$ by [D19.1 with no deletions](defect19.md). Here is the step needed. Read one axis of length $n$ as time. Each crossing is a positive convolution with vertex averaging $C$, followed by the unitary flipping the signed crossing links, which commutes with $C$. The positivity follows from the positive exponential Gram expansion on unit quaternions and the commuting Haar projection. With tangential positive multipliers $M_i$ the cyclic factors split as
$M_i^{1/2} C^{1/2}$, the unitary, and $C^{1/2}M_{i+1}^{1/2}$. Trace Hölder with exponent $2n$ on the nonunitary factors gives the geometric mean of the $n$ integrals with one tangential layer repeated and unsigned crossings. Indeed each layer contributes twice with exponent $1/(2n)$ on $\operatorname{Tr}(M_i^{1/2}C M_i^{1/2})^n$. Bounded multipliers and the positive finite trace of $C$ suffice. Repeat on each axis. Signs already removed remain absent and all terminal integrals are $Z$.

The class is uniquely specified by $J,v$. Two representatives with the same data differ by a closed cochain of zero periods, hence an exact one. Relaxing the feasible data to arbitrary cube and sheet bits, (4) gives
$$
 Z_*/Z\le e^{CM e^{-\beta k}}(1+e^{-\beta k})^{4V+6},
 \qquad Z_{\rm loc}/Z\le 64 e^{CM e^{-\beta k}}(1+e^{-\beta k})^{4V}.
$$
Finally $D(P\Vert P_i)=E_P\log(W/W_i)+\log(Z_i/Z)$. This proves (1) without measuring errors in a law tilted by the approximation.

## 6. Actual normalization and scales

Write $\lambda$ for the ordinary Wilson Perron value with both spatial halves and temporal gauge averaging. At fixed $s,\beta,k$, let $\lambda_{\rm loc}$ be the exponential growth per time step of the local action. This is well defined. Remove the overall 8 in $2^{-(3V-3)}$ and assign each remaining term to its last layer using the fixed bounding interval. Consecutive groups of $32k$ layers suffice. With product probability Haar the grouped kernel is bounded above and bounded away from zero at fixed parameters by the finite odds bound and bounded costs. It is Hilbert–Schmidt and positivity improving. Its simple positive spectral radius dominates all other eigenvalue moduli strictly by the compact positive kernel theorem. Cyclic traces of powers $n\ge2$ compute $Z_{\rm loc}(32kn)/8$ by integration, and their $n$th roots tend to the radius by square summability of eigenvalues. Use the $32k$th root of this radius as $\lambda_{\rm loc}$. Equivalently the same growth holds along all increasing periods by inserting a bounded remainder of layers, changing only a bounded number of layers' terms at fixed parameters. The six tests have bounded total log cost $6\beta k$ independent of period and give the same growth.

Taking the long trace roots in (1) **at fixed range** yields
$$
 |\log(\lambda_{\rm loc}/\lambda)|\le C s^3 e^{-c\beta k}.
$$
Consequently for the ordinary $G_B=\log Z(B)-B\log\lambda$,
$$
 \boxed{\quad
 |G_B-(\log Z_*(B)-B\log\lambda_{\rm loc})|\le C M e^{-c\beta k}.
 \quad}                                                          \tag{5}
$$
Using only $Z_{\rm loc}$ puts its normalized log between $G_B-CM e^{-c\beta k}$ and $G_B+6\log 2+CM e^{-c\beta k}$. This log includes the overall $\log 8$. No positive semidefinite spectrum for the local action is inferred.

At fixed large inverse spacing $m$, spatial side $s=mL$ and even $B\sim C_*m\log L$, take $k=\max(8,\lceil K\log M/\beta\rceil)$ with $cK>1$. The bound in (5) tends to zero in **absolute log**, as does the relative entropy in (1), with any desired fixed inverse power by increasing $K$ before taking $m$ sufficiently large. The range fits since $k/B$ tends to $3K/(\beta C_*m)$ as $L\to\infty$ and then to zero for $\beta(m)\asymp\log m$. One can compute the growth comparison for each chosen $k$ with the same $k$ on every longer probe. At sizes up to $e^{D\beta}$ in each direction with fixed $D$ and all periods tending to infinity a sufficiently large constant $k$ already works. No efficient complexity is asserted.

This removes the extensive sign error of [A19 (A19.9)–(A19.14)](adjoint19.md) for this **different** action. It keeps the hard endpoint and does not assert that the unrestricted cosh weight has the same pressure. The retained projective integrals can carry massless modes. Their log heat bound at physical times, total continuum matching, vacuum and positive gap are open.

## 7. Why a pointwise comparison cannot discard the sheets

On an even four-torus of common side $n=64k$, compare the trivial field with the following SU(2) lifts. Put a unit quaternion $\mathbf i$ on every link crossing the first coordinate seam, $\mathbf j$ on every link crossing the second, and identity elsewhere. The commutator is $-1$ on the $n^2$ doubly crossing plaquettes and every other plaquette is identity. Both records have $j_f=1$, $\sigma=0$ and $a=0$. Even their projective links are gauge equivalent on each contractible patch by flatness. But one period is one in the second record.

For either record consider the counting sum over all closed words with weight $e^{-2\beta |x|}$. The two actual weights select the zero class and the indicated nonzero class respectively, with the same Haar factor. Every nonexact word has a nonexact connected component. Such a component has at least $n^2$ faces since one period is nonzero and all $n^2$ parallel coordinate two-tori detecting it are disjoint and homologous. Delete the component in the all-closed sum. Counting at a root as in FS208 bounds the probability of the union of all nonzero classes by
$$
                          q=M\sum_{l\ge n^2}(24^2 e^{-2\beta})^l.
$$
Thus the second actual weight divided by the first is at most $q/(1-q)$, exponentially small in $\beta n^2$. No sum of gauge-invariant contractible-patch terms, even with a common size-dependent constant, approximates both log weights to $O(M e^{-c\beta k})$. For the explicit $W_{\rm loc}$ the obstruction persists on neighborhoods of positive Haar measure at each sufficiently large finite size. The selected all-zero minima are strict, the mark tests have strict slack, and the finite weights are continuous there in local lift charts. This tests a **pointwise** shortcut only. The integrated bound of §5 charges the extra sectors by their actual integrals.
