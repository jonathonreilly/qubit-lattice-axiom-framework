# EP48. The Hilbert–Schmidt endpoint at the short delay

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, signedcritic48. Same-family exploratory argument on [HF48](fold48.md), [SK48](skewcritic48.md), [MP48](match48.md) and [MC48](matchcritic48.md). The lead also proposed Hilbert–Schmidt estimates on the layers. This version needs only nonnegative pair tests. Independent review remains open.

Use exactly the isotropic pure SU(2) Wilson hypotheses, support including link endpoints, pressure normalization, unconditioned stationary cylinder and notation of HF48 §§1–3. Assume [PC46 (2)](compact46.md), the one-size neutral heat bound, with even test length $j=j_0$. At $d=j/2$ there is a reference probability $\mu\ge c\rho$, depending on the cutoff and support but independent of the reading, with
$$
              \sum_i s_i(T_d:L^2(\mu)\to\mathcal H_n)^2\le C.       \tag{1}
$$
The constants are uniform for large cutoff. With a further change of reference the short-delay law has bounded density against the product. The heat premise itself is open at the proposed calibration and compatible with massless behavior. There is no conclusion on the growing-box heat, phase agreement, identification of a continuum vacuum or spectral gap.

## 1. One-sided padding and the last spatial cut

Let $P=W'=W/16=s/256$ in HF48 §3. Retain its large fixed physical choice $P/128\ge s_0+10(w+1)$. Apply HF48 (3) to a nonnegative pair test $f$ and make its two spatial folds, in $x+y$ and then $x+z$. In each resulting bracket the time period is pure $s$. The spatial period lattice is
$$
 \Lambda=\Lambda_0+2P\mathbb Z(e_x+e_z),
 \qquad \Lambda_0\subset 2W\mathbb Z^3,\qquad (x+z)(\Lambda_0)=0.
$$
Indeed the first fold gave periods all divisible coordinatewise by $2W$, and the second retained their tangent part. The ordinary $x$ projection of $\Lambda$ is exactly $2P\mathbb Z$. Each of the four time layers contains two records whose $x$ centers differ by $P$ modulo $2P$. They are the two images at displacement $\pm(P/2)(e_x+e_z)$ in the last square. Both pairs at a fixed time center have the same temporal orientation since only spatial reflections were used in the two folds.

Relative to either time center use the slabs $[-d-P,-d]$ and $[d,d+P]$. The two inner gaps stay exactly $j$. The two exterior gaps are $s/2-2(d+P)\ge j$. For the normalized ordinary time transfer $D$ on $\Lambda$ put $a(x)=\sqrt{D^j(x,x)}$, so $\|a\|_2^2=\operatorname{Tr}D^j\le C$ by HF48 §2. The product upper bound there gives four joint measures on pairs of records,
$$
              \nu(h)=\langle a,K(h)a\rangle,
$$
where $K$ denotes the corresponding width-$P$ time slab and $h$ is a bounded function of the **two spatial records in that layer**. In particular,
$$
             |\nu(h)|\le C\|K(h)\|_{\rm HS}.                       \tag{2}
$$

The square on the right is a bracket of $h$ and its time reflection with periods $\Lambda\oplus2P\mathbb Z e_t$. There is no extra factor of the pressure, since the normalized width doubled. A reading may use spatial links on the inner boundary of the time slab. In the kernel product these links are held at the same slice value for both factors. Each side supplies its half of the boundary spatial action and the common Haar element is integrated once. Temporal links of the two halves have disjoint interiors. Equivalently keep the boundary variables fixed, integrate the two half-slabs separately, then integrate their common boundaries. This proves the square identity also for a joint reading involving the boundary and the interior. No independence of the two reflected readings is required.

Read this new torus in ordinary $x$. There are just two groups, one per spatial center, each carrying one record and its time reflection. Take width $P/4$ about each center. Both free gaps are $3P/4$, so $p=P/8$ works in the terminal product estimate of HF48 §2. All periods are divisible coordinatewise by $p$, including the new $2P e_t$. The $x$ closure may translate by $2P e_z$ up to sign and tangent periods. Put it in one gap, where the diagonal envelope is invariant under that translation. If lifting a group across the cut, translate both its copies together and pull their record coordinates back. These choices preserve the common boundary links within each group.

Write $\eta_i$ for the two group measures on $(q_i,\tilde q_i)$, $i=1,2$, with tildes denoting the time reflection in original reading coordinates. Their masses are at most one. Nonnegative product domination and Cauchy give
$$
 \|K(h)\|_{\rm HS}^2
 \le\int |h(q_1,q_2)h(\tilde q_1,\tilde q_2)|\,d\eta_1 d\eta_2
 \le \|h\|_{L^2(\eta_1^+\otimes\eta_2^+)}
       \|h\|_{L^2(\eta_1^-\otimes\eta_2^-)}.                         \tag{3}
$$
Here $+$ and $-$ denote the two single-record marginals after pullback. The same bound holds for signed real $h$ by taking absolute values in this bracket. In particular it is harmless if the two marginals in a group share a deterministically identical part.

Take $\mu$ proportional to $\rho$ plus the sum of all these single-record measures in every resulting bracket. Their number is a fixed finite constant. Equations (2) and (3) imply that **each joint layer measure** has density $b$ with $\|b\|_{L^2(\mu\otimes\mu)}\le C$ by duality.

## 2. Pair the layers before taking the root

For a finite measurable partition $\mathcal P$ use just the test
$$
 f(q,r)=\sum_{E\in\mathcal P:\mu(E)>0}
         \frac{1_E(q)1_E(r)}{\mu(E)}.
$$
It is bounded at each fixed partition, symmetric and nonnegative. The kernel acts as an orthogonal projection $Q$ on $L^2(\mu)$. The choice of $\mu$ involved only unmarked envelopes and fixed geometry. For either matched pair of time layers with joint densities $b_1,b_2$ their two tests cost
$$
 \int f(q_1,r_1)f(q_2,r_2)b_1(q_1,q_2)b_2(r_1,r_2)\,d\mu^{\otimes4}
       =\langle b_1,(Q\otimes Q)b_2\rangle\le C^2.                 \tag{4}
$$
Order the two records according to their matching. Pair reversal is immaterial. The second pair of layers is disjoint under the upper product measure. Thus the four-test bracket costs at most $C^4$. The sixteen brackets of the two spatial folds each carry power $1/4$. Taking the sixteenth root in HF48 (3) gives
$$
       \sum_{E:\mu(E)>0}\frac{\gamma_d(E,E)}{\mu(E)}\le C'.
$$
By the reflected Markov identity the sum is the squared Hilbert–Schmidt norm of $T_d Q$. Increasing finite partitions generating the record sigma field have projections converging strongly to the identity. The map is bounded since $\rho\le C\mu$ and prediction and time evolution are contractions in their natural norms. Taking the limit on each finite orthonormal list proves (1).

For completeness, represent $T_d$ by $g\in L^2(\mu;\mathcal H_n)$ as in HF48 §5. The law $\gamma_d$ has density $\langle g(q),g(r)\rangle$ against $\mu^2$ by equality on rectangles. The probability proportional to $(1+\|g\|)\mu$ still dominates $\rho$ up to a constant. Its product dominates $\gamma_d$ up to $(1+\sqrt C)^2$ using (1). This argument never evaluates a density on a null diagonal. The bounded-input nuclearity of HF48 §5 now holds at this delay. The interpolation, central restriction and finite-compression limit of MC48 §2 apply with exponent two in place of sixteen.

[Finite controls](endpoint48.py) · [output](ENDPOINT48.txt). The controls test the nontrivial seam, one-sided padding, shared-boundary identity and tensor contraction. They offer no evidence for the missing heat premise. See the [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round48.md) for the preceding methods.
