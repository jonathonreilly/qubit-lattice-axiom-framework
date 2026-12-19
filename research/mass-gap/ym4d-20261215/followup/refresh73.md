# HR73. An independent Haar component and the residual information

19 December 2026 UTC. OpenAI Codex, owner-specified identifier GPT-6.3-Astra/max gap-20261215-mini63. Input ae1e17c74. Working proof. The local construction uses only the ordinary finite Gibbs rule. For residual information use the plane and thick strip identities (708), (721)–(724), (737) of the [two-slab draft][two]. The distinction from independent observations in (1072)–(1075) is essential.

## 1. Statement

Use any translation-invariant infinite Wilson SU(2) Gibbs law $\eta$ on the positive links in four dimensions, with action exponent $\beta$ times the sum of plaquette half traces, $0<\beta<\infty$. Put
$$
                 0<d\le e^{-12\beta}/64 .
$$
There is a stationary field $W$ on the same links such that independently replacing each of its entries by probability Haar with probability $d$ gives **exactly** $\eta$. In this coupling call the resulting field $X$. Given $X$, the conditional law of $W$ in any finite set uses only that set and the plaquettes meeting it. Even retaining the replacement flags, the conditional laws on two sets with no plaquette meeting both are independent given $X$.

Let $Y$ denote any one of the following fields, using independent randomizations of $W$ at different links.

* $W$ itself.
* $W$ after independent Haar replacements at any fixed probability $0\le r\le d$, with the flags hidden.
* $W$ after independent erasures at any fixed probability $0\le r\le d$, keeping a hole symbol at every erased link.

Use $Y_{j,D}$ for tangential links on time plane $j$ based in $D=[0,L)^3$. With $s=\lim_{j\to\infty}J_\eta(j)$ in (721),
$$
 \boxed{\quad
 \lim_{L\to\infty}\frac{I(Y_{0,D};Y_{0,D^c})}{L^3}
  =\lim_{j\to\infty}\lim_{L\to\infty}
                   \frac{I(Y_{0,D};Y_{j,D})}{L^3}=s .
 \quad}                                                         \tag{1}
$$
The erasures here are independent of $W$. At $r=d$, the visible entries of this list are also **actual entries of $X$** under the coupling above. The missing entries of $X$ are fresh Haar. The mask need not be independent of $X$. Thus we obtain a nonzero interval of unchanged residual information on an auxiliary field at every fixed coupling, reaching the Wilson law at its noisy end. The question whether $s$ vanishes survives.

## 2. Positivity of the inverse on the full lattice

Let $\Pi_i$ integrate link $i$ against probability Haar. The single-link replacement operator $J_i=(1-d)I+d\Pi_i$ is self-adjoint for Haar with inverse $(I-d\Pi_i)/(1-d)$. For a finite set $A$ we claim that applying the product of these inverses to the law on $A$ gives a positive density. One cannot infer this from positivity for each single link separately.

Condition first on all exterior links, and use the finite conditional density $p$ of $A$. Two links are neighbors when they occur in a common plaquette. The maximum degree is at most $18$, since there are six incident plaquettes with three other links each. Changing a single link changes $p$ by a factor at most $R=e^{12\beta}$. For $S\subset A$ put
$$
 Z_S(x)=\frac{\prod_{i\in S}(I-d\Pi_i)p(x)}{p(x)},\qquad
                    Z_\varnothing=1 .
$$
The ratio $Z_S$ depends only on the variables of $S$ and their neighbors. This follows on expanding the product into integrals of $p(x')/p(x)$ where only entries in $S$ are changed. For $l\notin S$ in $A$,
$$
 Z_{S\cup\{l\}}(x)
   = Z_S(x)-d\int\frac{p(x^{l\to u})}{p(x)}
                               Z_S(x^{l\to u})\,du .
$$
We prove by induction on size that
$$
           (1-1/19) Z_S\le Z_{S\cup\{l\}}\le Z_S .               \tag{2}
$$
Delete the neighbors of $l$ from $S$ to obtain $S_0$. By the preceding stages $Z_S\le Z_{S_0}$ and $Z_S\ge(18/19)^{18} Z_{S_0}$. The last ratio on the smaller set is independent of $x_l$. Thus the subtracted term is nonnegative and at most $dR(19/18)^{18} Z_S\le Z_S/19$, also starting from the empty set. This proves (2). It proves positivity with all exteriors fixed, and therefore also after averaging. Normalization is preserved by each inverse.

Use the inverse on the $\eta$ marginal of every finite $A$ to define the $W$ marginal there. Integrating out an entry removes its inverse, so these prescriptions are consistent. Countable-product extension gives a stationary probability. Independent refreshment recovers every marginal of $\eta$. It is unique as a law of the input to this product channel, by the same finite inverses.

One-link conditional densities of $W$ are bounded above and away from zero uniformly in the finite list. Indeed in the conditional construction write its density as $p Z_A/(1-d)^{|A|}$. For variation at $l$ drop $l$ and its neighbors in $A$ from $Z_A$ using (2). The resulting function is independent of $x_l$ and the ratio between the largest and smallest densities at that entry is at most $R(19/18)^{19}$. This persists under mixing and conditioning down. Limits give the same bounds in infinite conditionings. Mixtures and independent refreshment give the same type of bounds for $Y$, using a hole atom and probability Haar for erased records, with the fixed positive symbol weights included in the reference. The case $r=0$ uses just Haar.

## 3. The reverse conditional is local

Given $X$ outside a finite list $A$, let $p$ be the conditional density just used. Under the coupling, the law of $W_A$ given $X_{A^c}$ must have density $\prod_{i\in A}J_i^{-1}p$. Indeed conditional on $W_A$ the channels at $A$ are independent of the data outside, so applying them gives $p$. The finite inverse determines the input, including when formulated first on finite signed measures. The joint conditional law at $A$ is therefore obtained by using that density and then the independent refresh channels, retaining the flags if desired. Condition further on $X_A$. This is the claimed local posterior, since $p$ uses only the plaquette neighbors. No global inversion in a limiting norm is needed.

If $A$ consists of two sets sharing no plaquette, $p$ factors between them given the exterior. The inverse factors, and the posterior after observing $X_A$ still factors. Each part uses only its own neighborhood. This proves the conditional independence assertion, also for separated infinite lists by cylinder approximation.

## 4. Information comparisons

Every $Y$ in §1 can be processed independently at each link to have law $\eta$. For refresh at $r$, refresh again with probability $(d-r)/(1-r)$. For erasure at $r$, fill holes with Haar first. Thus either mutual information in (1) dominates its version for $X$. For the reverse comparison, draw $W$ from its conditional law in §3 given $X$, and use **new**, independent randomizations to make $Y$. This realizes the correct marginal law of $Y$. For any lists $D_1,D_2$ of links sharing no plaquette we have
$$
           I(Y_{D_1};Y_{D_2})
                \le I(X_{N(D_1)};X_{N(D_2)})                    \tag{3}
$$
where $N$ adjoins the plaquette neighbors. Use disjoint enlarged lists in applications to avoid any shared continuous entries. The bound follows from the separate conditional channels just proved, even if each list has many internal interactions.

For parallel records at $j\ge3$, the two enlarged lists lie in the closed strips $[-1,1]$ and $[j-1,j+1]$ on the box enlarged by a fixed spatial collar. The information rate of these strips is $J_\eta(j-2)$. To see this, in the rate calculation (723) add the early interior given its right end. Conditioning also on the entire later strip does not change this conditional rate by the plane Markov rule (708). Likewise add the later interior given its left end. This leaves the information rate of the two facing planes. The collar costs $O_\beta(L^2)$ by the finite entropy bounds. All $Y$-rates at fixed separation exist by applying tiling and subadditivity to the three entropies, bounded per site by §2. Consequently
$$
 J_\eta(j)\le\lim_L L^{-3} I(Y_{0,D};Y_{j,D})\le J_\eta(j-2).
$$

For the spatial complement, shrink the first cube by a fixed rim so that its enlarged list is in the strip $[-1,1]$ over the cube shrunk by two sites, and the enlarged exterior is outside that smaller cube in the same strip. For instance remove four boundary layers of bases from the first cube. Each discarded link costs at most a constant in information by the uniform one-link bounds of §2 and the chain rule. Apply (3) and enlarge to the full strip records on the two complementary sets of bases. Their information per site tends to $s$ by the thick-strip assertion following (737). This proves both equalities in (1).

## 5. Where this argument stops

The step $X\mapsto W$ uses links away from the observed time plane. One may use it on a finite-thickness strip with a collar as above. Doing it to independently thinned $X$ would require information about the missing neighbors. Even for two correlated signs, missing flags in the coupling can depend on $X$. If both original signs have mean zero and nonzero correlation, the product mean conditioned on replacing the first sign is zero, whereas its unconditional mean after the two channels is the original correlation times $(1-d)^2$. A further independent noise increment on $X$ cannot be reversed by the local channels used in this proof. No conclusion on the positive-noise Hessian tail (894), on an exponential rate or on a physical mass follows.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/6fb75b7de63015f03d20abf38f9ea84b0e1c0829/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
