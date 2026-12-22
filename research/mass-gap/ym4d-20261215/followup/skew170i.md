# SK170i. A local spectral test on just two rows

22 December 2026 UTC. OpenAI Codex. Working proof. Use the full isotropic Wilson SU(2) circle of [PC170i §§1–2](curvature170i.md), $n=2j$, $a=j-1$, $b=j+1$, $V=s^3$, $N=3V$, $K_i=(T/\|T\|)^i$, $A=K_a$, $B=K_b$. All constants on a fixed local test may depend on the test and $0<\beta<\infty$. The insertion argument uses the finite-slab principle of [DE64 §§3–4](detect64.md). The skew operator below acts on a **pair** of rows. Both insertions are necessary for the sign.

## 1. Claim

Take any common sequence of even spatial sides and even periods tending to infinity with local weak limit $\mu$ at fixed coupling. Use its gauge-invariant local reflected space and unit forward time translation $R$ as in DE64 §1. Define
$$
         e_{s,n}=\min\{D_-/V,\ D_+/V,\ w_n\}
$$
with the two divergences and the force of PC. Then for each $E>0$,
$$
 \boxed{\quad
 \mathbf1_{(0,E]}(-\log R)\ne0
 \quad\Longrightarrow\quad
      \liminf e_{s,n}^{1/n}\ \ge\ e^{-E}.
 \quad}                                                              \tag{1}
$$
In particular the same lower applies to $\kappa_n/V$. We need no comparison of this curvature with the heat **at a single period**. Each of the two entropies and the force separately has a late block upper after space first by PC (5)–(6), and at a common spatial side within each block by PC (7). The coefficient in (1) uses period $n$, not the shorter distance $a$.

## 2. Operators with an exact one-step displacement

Take the real row space. Write $T_0=D C D$ in temporal gauge, up to the same harmless positive constant in $T$ and $T_0$. Here $D$ multiplies by the spatial half weight and $C$ is the product of the single-link kernels $\exp(\beta x\cdot y)$ for unit quaternions. The full $T$ adds the vertex gauge projection on either side, equivalently both. $T_0$ commutes with that projection since the dot product is invariant under common left and right multiplications. Use a finite set $S$ of row links and a real kernel $L$ on $S$ that is a finite sum of spherical harmonics in both its arguments, tensored with identity outside. Before averaging put
$$
        U=D L D^{-1},\qquad W=D^{-1}(C_S^{-1}L C_S)D .
$$
The inverse acts only on the finite output modes of $L$. The single-link kernel preserves each harmonic degree by rotational symmetry, with strictly positive eigenvalue. Indeed its power series gives a sum of squared polynomial moments with positive coefficients for the quadratic form. Vanishing implies orthogonality to every polynomial and hence the zero function. This justifies the inverse also for the finite product. No inverse of $T$ is taken.

Both operators act by bounded local kernels, leaving the exterior unchanged. In the ratios of $D$ only plaquettes incident to $S$ occur. Direct multiplication gives $UT_0=T_0 W$. Average both operators by conjugation under vertex gauges, retaining the letters $U,W$. The average uses just the vertices of their supports and preserves the identity and locality. Now
$$
                        U T=T W,\qquad L_0=W-U .                     \tag{2}
$$
Operators, adjoints, and the kernels on the changed links are bounded uniformly for sufficiently large $s$. Even if a spectator collar appears in a coefficient, those links are left fixed.

Define an operator on a pair of rows by
$$
   M=U\otimes L_0,\quad S_0=(M-M^*)/2,\qquad
   F=-2\langle B,S_0 A\rangle/Z_n .
$$
Thus $M A$ means $U A L_0^*$ in matrix notation. Let $\lambda_i$ be the eigenvalues of $T/\|T\|$ with real orthonormal eigenvectors. Set
$$
   c(t)=Z_n^{-1}\operatorname{Tr}(L_0 K_t L_0^* K_{n-t})
           \qquad(2\le t\le n-2).
$$
Then
$$
 F=\frac1{Z_n}\sum_{\lambda_i\lambda_k>0}
       \lambda_i^b\lambda_k^a (1+\lambda_k/\lambda_i)
                           |(L_0)_{ik}|^2=c(a)+c(a+1)\ \ge\ c(a)\ge0 .           \tag{3}
$$
Indeed the two terms **before negation** give $U_{ik}(L_0)_{ik}$ times
$\lambda_i^b\lambda_k^a-\lambda_i^a\lambda_k^b$. By (2), $(L_0)_{ik}=(\lambda_k/\lambda_i-1)U_{ik}$ for $\lambda_i>0$. The sign follows from $(r-1)(1-r^2)=-(r-1)^2(1+r)$. Both exponents on either side before cancellation are positive, so terms with zero eigenvalue vanish. The initial Hilbert–Schmidt pairings are absolutely convergent by Cauchy and the power traces. This also avoids a lower bound on the nonzero eigenvalues.

## 3. An extensive estimate with the correct normalization

For each fixed test there is a finite $C$ independent of $s,n$ such that
$$
                 F^2\le C\min\{D_-/V,\ D_+/V,\ w_n\}.                \tag{4}
$$

**Entropy.** Pack $m\ge c_S V$ spatial translates $S_i$ of $S_0$ with disjoint supports including all coefficients, with no spatial plaquette meeting two modified sets on either row. Such a packing costs a fixed spatial collar only. Extend $Q$ and $P_-$ by one actual $a$-arc conditional on the endpoints, including its temporal links. This keeps $D_-$. With the interior fixed, write $g(x,z)$ for the positive integrand of that arc including both spatial half weights, so $\int g=A$. Since $a\ge3$, changing the two rows affects only their local boundary weights. Put
$$
                          h_i=(S_i g)/g .
$$
The $h_i$ have a common absolute bound $C_0$, since each term of $S_i$ is a bounded kernel changing a fixed set of links and the Wilson log weight changes by $O_S(\beta)$. Moreover
$$
              \prod_i(1+t h_i)=\frac{\big[\prod_i(I+t S_i)\big]g}{g}.
$$
Indeed all weight ratios and kernel coefficients from earlier disjoint changes are independent of the current changed links. This identity is before integration of the arc. It would generally fail on the marginalized $A$.

Under the extended $P_-$ the expectation of this product is
$$
 \frac{\langle A,[\prod_i(I+tS_i)] A\rangle}{Z_{n-2}}
        \le \exp(C m t^2).
$$
Here $\|A\|_2^2=Z_{n-2}$ and $\|I+tS_i\|_{\rm op}^2\le1+t^2\|S_i\|_{\rm op}^2$ by skew symmetry. Under the extended $Q$, $E h_i=\langle B,S_i A\rangle/Z_n=-F/2$ by spatial translation. Apply entropy duality to the log product with $|t|C_0\le1/2$. It gives $D_-\ge -tm F/2-C m t^2$. The choice $t=-cF$ with small fixed $c>0$ is admissible since $F\le2C_0$. This proves the first estimate. On the $b$-arc exchange $A,B$ and take the other sign of $t$ for $D_+$. There is no need to keep the two extensions together.

**Force.** For clarity, twice the normalized skew pairing $-F$ is the integral against the kernel of $M$ from $\xi'=(x',z')$ to $\xi=(x,z)$ of
$$
                 [ B(\xi) A(\xi')-A(\xi) B(\xi') ]/Z_n .
$$
The kernel leaves all but a fixed set of coordinates unchanged. Its absolute density on the changed links is bounded, with unchanged coordinates treated by identity. Each of $A,B$ changes by at most a fixed factor on those links, by the same endpoint weight comparison. Thus the absolute bracket after division is at most
$C Q(\xi)|l(\xi')-l(\xi)|$ for $l=\log(A/B)$, by the mean value theorem on the two log increments. At fixed remaining coordinates the conditional density of the changed links under $Q$ is comparable with product Haar by bounded incidence. Apply Cauchy and the product sphere Poincaré inequality to the pair of independent Haar integrations, then compare back. This bounds $F^2$ by a constant times the sum of $E_Q|\nabla_i l|^2$ over those fixed links on the two rows. The two rows have equal totals by symmetry and the spatial directions and sites are equivalent, proving (4).

## 4. Which spectral vectors are tested

For a local real row operator $J$ of the above type, let $h_J$ be the one-step mark with insertion $J T$. Use $(J T_0)(x,y)/T_0(x,y)$ in temporal gauge and restore the temporal links by transporting the next row into the starting frame. For an averaged $J$ this is gauge invariant and continuous, with finite support by cancellation in the local kernels. Integration of the step gives exactly $JT$, since the transport effects the endpoint gauge projection. The reversed construction works for $TJ$. Constants in the unnormalized transfer cancel.

Use the one-step reading with insertion $T L_0^*$. It is the time reversal of $h_{L_0}$. Its vector in the reflected space is
$$
                  v=(R-I)[h_{W^*}].                                  \tag{5}
$$
Indeed (2) gives $T U^*=W^* T$, so $T L_0^*=T W^*-W^* T$. Following $T W^*$ with one empty step gives exactly $T(W^*T)$, the insertion with $h_{W^*}$ one step later. These are identities in every finite pairing with the other window on the reflected side. They pass to the limit, including reflected squared norms. Similarly $c(2+l)$ for each fixed $l\ge0$ tends to $\langle v,R^l v\rangle$. In the finite trace the two one-step insertions are $L_0 T$ and $T L_0^*$, separated by $l$ empty steps on the inside and $n-2-l$ outside. This determines the direction of the adjoint in (5).

Here the family of $h_{W^*}$ is dense among continuous local invariant one-step readings in uniform approximation. Work first in temporal gauge with target $h(x_S,y_S)$. Before averaging, $W^*=D(C_S L^* C_S^{-1})D^{-1}$ where the finite-mode notation for the inverse means taking the adjoint of the bounded finite-rank operator above. Hence the insertion ratio for $W^*T_0$ is exactly
$$
                  (C_S L^*)(x_S,y_S)/C_S(x_S,y_S).
$$
Indeed the inverse cancels on the input harmonics selected by $L^*$, all untouched factors divide out and the two outer $D$ factors cancel. Approximate $h C_S$ uniformly by finite sums of products of harmonics on the two copies of $S$. Each such sum is exactly $C_S L^*$ for an allowed $L$ by dividing just its output modes by their positive eigenvalues. Since $\min C_S>0$ the ratios converge uniformly. Finally simultaneous gauge averaging contracts the uniform error to an invariant target. Constants may grow with the test accuracy but are fixed through the lattice-size limits.

By [DE64 §4](detect64.md), translated one-step readings span the finite positive spectrum in the sense needed here. More explicitly, each fixed-width local word is uniformly approximable by a word whose insertion equals a local one-step insertion followed by empty steps. This is the successive local convolution approximation there, retaining each error where it occurs, and using temporal gauge only on the finite slab. Pairings across the reflection plane allow the replacement, or one may use DE (5) for translated odd differences and the strictly positive multiplier there. Thus if all $v$ in (5) had zero projection on $(0,E]$, commutation with translation, density and the nonvanishing of $e^{-x}-1$ on $0<x\le E$ would exclude that band from the full local completion. No cyclicity assumption about multiplication by functions of one row is needed.

Choose a fixed $v$ with projected squared mass $b_0>0$ and total squared norm $a_0$. The finite $c(t)$ is log convex by its nonnegative eigenbasis expansion. For fixed $l\ge1$ and $a\ge2+l$ it follows that
$$
   c(a)\ge c(2)\left(\frac{c(2+l)}{c(2)}\right)^{(a-2)/l},
          \qquad \liminf\frac{c(2+l)}{c(2)}\ge (b_0/a_0)e^{-l E}.
$$
The denominator is eventually positive. Square, apply (3)–(4), take $n$th roots and then let $l$ grow. Since $2(a-2)/n\to1$, this proves (1).

The test vanishes on stationary vectors. Neither uniqueness nor a total continuum identification follows. At fixed coupling an exponential upper along just one sequence would constrain the positive local spectrum on that limit. The proved upper in PC is summable and still permits massless decay. Independent checks requested on the two adjoints, finite harmonic inverse, packing under the augmented law, and translated-word passage.
