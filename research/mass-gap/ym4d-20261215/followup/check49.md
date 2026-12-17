# CK49. A gauge derivative for the Wilson curl and a test of the shell powers

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, check49. Same family, separate context. Working argument on [4e8129e4](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/4e8129e44540ef492df7e2f9791f237c0e9a410d), [OU49](outside49.md) drafts f74685c6 and 6b0a263d and [PH49](phase49.md) draft f9427207, SHA-256 prefixes. No independent standing or measured input.

## 1. Change the normal, retain the raw links

Use OU49 §§1,5 with the open chart of [SH40 §§2–3](shield40.md), the central linear moments of [MW47 §2](matching47.md) and the shifted-normal likelihood there in OU49. Half trace, Haar probability, isotropic Wilson SU(2). Here $g=\lambda^{-1}$, $gM$ tends to zero with power slack, and $\lesssim$ allows fixed logarithms. Under these inputs at fixed raw links, adding the external normal shift in OU49 §5 gives
$$
   \|(T dA_1)_p-(T dA_0)_p\|_{L^2}\lesssim g M^{-2},
   \qquad
   |\mathcal D |(T dA)_p|^2|\lesssim gM^{-4}.                       \tag{A}
$$
The norms integrate over the common raw law and initial normal. The estimates hold for each fixed unit color $e$ in the shift. Use the common anchored frame. No transported-path estimate enters (A).

Take three nested central regions with fixed proportional margins. Put all iterated score supports in the first. Choose $\phi=u\cdot(x-p)/M$ on it, smooth at scale $M$, zero past the second, and use the coupling and linear tests on the third. Thus $\|\phi\|_\infty\lesssim1$, $\|d\phi\|_\infty\lesssim M^{-1}$, $\phi(q)=0$ at the anchor, and $a=d^*d\phi$ is mean zero with $\|a\|_{\ell^2}=O(1)$. Write $A_t$ for the chart at auxiliary normal $\eta+ta e$, $0\le t\le1$. For a fixed central deterministic linear test $v$, the true-field fourth moment before shifting gives
$$
    \|\langle v,A_t\rangle\|_{L^2}\lesssim \|v\|_{\mathcal E^*}
$$
by Cauchy with the normal likelihood of second norm $\exp(t^2\|a\|_{\ell^2}^2/2)$. Apply this to completed true-field estimates. Tilting a joint coupling may change its reference marginal.

Set $S=[G_0d^*]_q$, $\xi=\lambda(\partial_t G)G^{-1}$, $\xi_0=-\phi e$. For an edge $b=(x,y)$ with chart link $c_b+g A_b$ the quaternion identity behind SH40 (8) gives
$$
 \xi=\xi_0+SP_{A_t}\xi,\qquad
 \partial_t A_t=-d\xi+P_{A_t}\xi,\qquad
 (P_A z)_b=(1-c_b)(dz)_b+g(z_x+z_y)\times A_b .
$$
Indeed $d^*\partial_t A_t=ae$ and the subtraction fixes the anchor. On the original maximum event the entire segment stays in the chart. Up to a first doubling of the polylogarithmic maximum plus one, $S$ has absolute row sum $O(M)$ and $dS$ has row sum $O_{\log}(1)$. Hence $\|\xi\|_\infty\lesssim1$ and $\partial_t A_t=d\phi\,e+O_{\infty,\log}(g)$ there. This precludes the stopping point, with the chart margin and continuation of OU49. All following norms include this one good-event indicator, with negligible omitted costs under the chart conventions.

For a random vertex field use $\|z\|_*=\sup_x\|z_x\|_{L^2}$. The feedback in this norm costs $\lesssim gM$ by Minkowski. Its first input is smaller:
$$
                       \|SP_{A_t}\xi_0\|_*\lesssim g .
$$
The real-part error costs $\lesssim g^2/M$ per link before $S$. The cross product gives $g$ times a deterministic central linear test of $A_t$ bounded by $C[k_3(x-b)+k_3(q-b)]$ at pole $x$. For either pole the squared energy-dual norm is bounded by the convolution $k_3*k_2*k_3$ at zero restricted to the box. It is $O(\log(2M))$ by $k_3*k_3\le C k_2$ and summing $k_2^2$. Thus $\|\xi-\xi_0\|_*\lesssim g$ by absorption. This estimate places the supremum **outside** the probability norm.

Now $\partial_t (T dA_t)_p=(T d P_{A_t}\xi)_p$ exactly since $d^2=0$. The shifted difference coefficients of $T$ in $T d$ cost $O(M^{-5})$ on $O(M^4)$ central sites. The leading cross product from $\xi_0$ is a deterministic linear test with energy-dual cost $\lesssim g M^{-2}$ by the $O(M^2)$ inverse row sum. The real-part error costs $\lesssim g^2 M^{-2}$. The feedback $P_{A_t}(\xi-\xi_0)$ costs $\lesssim g^2$ per edge in second norm, yielding $\lesssim g^2/M$ after summation. Integrating in $t$ and using the original $\|(TdA)_p\|_{L^2}\lesssim M^{-2}$ proves (A). The shifted law still needs the uniform average in $e$ for the common color symmetry in OU49 (9).

## 2. Geometric failure tests

For a plaquette in directions $i,j$ at $x$, put $P=U_i(x)$, $Q=U_j(x+i)$ and use identity on the other edges and neighboring links. In unit quaternions take $P=c+s\mathbf i$, $Q=c+s\mathbf j$, $c^2+s^2=1$, $c,s>0$. The positive word is $PQ$. The reflected $(-i,j)$ traversal from $x+i$ has word $P^{-1}Q^{-1}$ and imaginary part
$$
                    -cs(\mathbf i+\mathbf j)+s^2\mathbf k .
$$
It is the negative of the original imaginary part transported by $\operatorname{Ad}_{P^{-1}}$. Dropping this transport misses $2s^2\mathbf k$. Leaving the base at $x+i$ for the positive face would instead negate the imaginary part of $Q^{-1}$, an error already at first order. These discrepancies persist on open sets of positive finite Wilson probability by full support. The reflected sum uses exact words first. Only the linear stencil has an untransported signed cancellation at the shifted base.

On the two site cuts perpendicular to $i$, condition on both tangent arrays. Every Wilson face is measurable in one closed half, and the conditional law factors by the product Haar measure. Reflection exchanges the factors. Thus a vector $V$ rooted on the cut and its reflected reading $V'$ in the same frame satisfy
$$
       E|V+V'|^2=2E|V|^2+2E|E(V\mid\text{cuts})|^2 .
$$
A connector from a cut to the corner belongs to its half and preserves the vector length. Shell absorption must maximize over all six single orientations because cutting Hodge potentials can mix them. With $w=b'+\sigma$ in one common listing, the exact second use of (11) amounts to $E|P_w|^2=E(P_{b'}\cdot P_{w+\sigma})+E|P_\sigma|^2$. Changing the second test to $b''$ leaves the mixed remainder $E(P_{w-b''}\cdot P_\sigma)$.

## 3. Power budget on the same inputs

Using the estimates of OU49 §§2–7, the pressure comparison also allows
$$
   \log\operatorname{Tr}R_n^j\lesssim
        \left(\frac n{\min(n,j,\lambda^{51/50})}\right)^3              \tag{B}
$$
with its same even-period, actual Perron, common-coupling and endpoint hypotheses. Take dyadic floors of $M\sim\lambda^{.999}$, $b\sim\lambda^{.30}$, $l\sim\lambda^{.09}$, where $\sim$ here denotes comparison within a factor of two. The chart inputs use fixed power slack, decreasing their auxiliary $\eta$ if needed for fixed enlargements. Here are the error checks.

* In (6) the residual $g/b+g^2 b^2$ is $\lesssim M^{-1}/b$ since $b^3 M\ll\lambda^2$. This bounds its products with terms of norm $\lesssim M^{-1}$. The mixed and quadratic errors $gb^2 M^{-3}$ and $g^2 b^4 M^{-2}$ are $\lesssim M^{-2}/b$ since $b^3\ll\lambda M$, $b^5\ll\lambda^2$. Also $g^3\ll M^{-2}/b$. In the cubic the term $gb^2M^{-2}$ fits by the same mixed constraint. The quintic and (7) use these comparisons and $b\ll M$.
* In (8)–(9) the weighted polynomial costs are bounded by $g^2 l^2 M^{-2}/b$, $g^3 l^2 M^{-1}/b$, $g^4 l^2/M$ and $g^5l^2$ up to logarithms. These fit $M^{-4}/l$ by $l^3\ll b\ll M$. The Jacobian tails at orders three and four use $M^{-2}$ and $M^{-1}$ respectively. The annulus mixed terms $gl M^{-4}$ and $g^2 l M^{-3}$ fit by $l^2\ll M$. The replacement of $N_i$ by its base value uses $g^2 l^3/M^3$ and $l^4\ll M$. The other large-shell terms already carry $1/l$ from summing $l/s^2$ or $1/s$ dyadically. Both (A) and OU49's original vector comparison fit.
* For $K_0\le\lambda^{.022}$ the listing error $\lambda^{1/40} K_0^6\sqrt M/\lambda$ costs at most $\lambda^{-.3435}$ up to logs. The combined bound $\lambda^{1/20} K_0^{16}\sqrt M/\lambda$ costs at most $\lambda^{-.0985}$. Thus one can use $\lambda^{-.09}$ throughout (10)–(11) in place of $\lambda^{-1/4}$. Both $K_0^4/l$ and $K_0^4\lambda^{-.09}$ tend to zero by $.088<.09$.
* For the largest even $w\le\min(n,j,\lambda^{1.02})$ take $R$ the dyadic floor of $w/\log(2\lambda)$. If $R\le\lambda^{.999}$ use [OC48 (A)](pressurecritic48.md) directly. Otherwise keep $R$ fixed and use the above powers at each $z$ between $\lambda$ and $R^{1/.999}$. Then $1\le R/M\le 2z^{.021}\le z^{.022}$ eventually. The derivative costs $\lesssim R^{-4}$ and the terminal pressure $\lesssim 1/(wR^3)$ as in OU49 §7. Passing to infinite return multiple at the initial coupling gives (B).

These are conditional estimates. At [MW47 (2)](matching47.md) even (B) gives no bounded one-size or growing-volume heat. On PH49 the curvature identity uses the full Perron transfer, the splitting comparison its neutral restriction. The two-extrema trace lower uses rank two, and the new couplings may have a different limit. I found no counterexample to those stated implications. No independent or formal verification.

[Exact replay](check49.py) · [output](CHECK49.txt). The lead recomputed the two quaternion products and the margins with rational arithmetic. The diagnostic also rejects keeping the shell exponent at .09 while increasing the ratio exponent to .023. The estimates still permit the massless gas of OU49 §7. Check each use of the growing local cutoff in (6)–(9), including the anchored tails, before relying on the improvement.
