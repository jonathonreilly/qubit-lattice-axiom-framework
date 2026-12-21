# IS140. Isolated gate defects, complete signs and the positive plaquette constraint

21 December 2026 UTC. Working Wilson estimates using [NG140](gate140c.md), [AC140](cutoff140c.md), [LS139 (2)](localsigns139.md) and, for the infinite-volume statements, [VS139 §§1–2](slabs139.md). Use pure isotropic four-dimensional SU(2), probability Haar, $\beta h_p=\beta(1-\operatorname{ReTr}U_p/2)$, including the actual twist sign on a marked crossing. Write $I=I_f=I_c$ from AC140. Use any sequence with $\beta\to\infty$ and
$$
                 \liminf\beta/\log m\ge 4/I .                       \tag{1}
$$
This includes both first crossings on their own inputs by NG140. No neutral heat upper is assumed.

## 1. The defect is on the zero-trace boundary

Any minimizing field for $I$ has $h_p=1$. More quantitatively, if $\theta=\arccos(1-h_p)\ge\pi/2$ then the total cost is at least
$$
                \min(2.3,\ I+.4(\theta-\pi/2)).                     \tag{2}
$$
Take one directed edge of $p$ as starting link. Use the four three-cubes incident on $p$, and the extra coplanar face $q_5$ on this edge, a total of 22 faces. Denote their cost by $H$. It suffices to treat $H\le2.3$. The four cubes cost at least $h_p+20(1-\cos(\pi/10))$. Consequently $\sin^2\theta>.89$. No second face in the list can have cost at least one, since then the three cubes avoiding it beyond $p$ would imply
$$
                   H\ge J:=2+15(1-\cos(\pi/10))>2.73 .
$$

Start all six incident face loops at the same vertex traversing the chosen edge first. Write the central holonomy as $\cos\theta+n\sin\theta$ for a unit imaginary $n$, and the five others as $u_i+v_i$, $u_i>0$, $v_i$ imaginary. The first four $q_i$ belong to different cubes. Write $s=\sin\theta$, $\tau_i=n\cdot v_i$, and $D=s+\sum_i\tau_i$. Left multiplication of this link by $\exp(tn)$ increases the central angle at unit speed and the derivative of the action without $\beta$ is $D$.

The distance between the central and $i$th holonomies has cosine $\cos\theta\,u_i+s\tau_i\le s\tau_i$. For $i\le4$ the other four faces of that cube have angle sum at least this distance, since cancellation of the common edge leaves the loop bounding those faces. Their cost is at least $F(s\tau_i)$ for $F(x)=4(1-\cos((\arccos x)/4))$. Indeed one can reduce the angles to a total of at most $\pi$ and then equalize pairs, which increases the sum of cosines by the cosine addition formula. The derivative $F'(x)=-1/(4\cos(t/4)\cos(t/2))$ for $t=\arccos x$ is increasing on $(-1,1)$. Use its tangent at zero with slope $-a$, $a=\sin(\pi/8)$, and the fifth cost at least $\tau_5^2/2$. Then
$$
 H\ge1+4F(0)+a s^2-a s D+a s\tau_5+\tfrac12\tau_5^2
 \ge1+4F(0)+(a-a^2/2)s^2-a s D .
$$
Thus $D>.4$ whenever $H\le2.3$ and $\theta\ge\pi/2$, since $1+4F(0)>2.2$, $.38<a<.39$ and $s^2>.89$. Rotate backwards until $\pi/2$. While rotating, the cost decreases at rate at least $.4$ and all changed faces are in $H$, so the conditions persist. At the end the cost is at least $I$. This proves (2). A minimizer exists by the compactness argument of NG140.

## 2. Complete paths at the first crossings

Use an ordinary torus or a neutral circle with every spatial length and time period tending to infinity, or the corresponding ordinary stationary cylinder or eligible Gibbs law. In the neutral case implement $P_0$ by a uniform flat label on each arc or step in the unnormalized integrals. On any fixed embedded cube the twist is locally removable by a change of link signs. For example on successive time layers multiply the spatial links by the cumulative cut flips across previous steps. This cancels the temporal-face signs and leaves the spatial costs unchanged. All local lower witnesses therefore apply to the **effective** costs.

Uniformly over faces,
$$
                  \Pr(h_p\ge1)\le m^{-4+o(1)} .                     \tag{3}
$$
Here and below an upper with $o(1)$ in the exponent means a bound by the indicated power with any fixed arbitrarily small positive exponent loss, eventually. Use a fixed cube of $k$ faces with free minimum $I-\epsilon$ or larger, then the moment bound $8(1-u)^{-2k}$ at $u\beta$ with $u<1$ close to one, before taking $\epsilon\downarrow0$. A fixed positive margin in (1) gives an additional fixed inverse power. For a second face at a bounded distance the joint upper is $m^{-4J/I+o(1)}$. The three unused cubes give $J$ from §1 even when the second face is outside the four cubes. For faces whose witness cubes are disjoint the cost witnesses add, giving $m^{-8+o(1)}$ when using the corresponding fixed radii for each desired loss. No probabilistic independence is asserted.

In any list of $O(m^4)$ distinct faces in four dimensions, for each fixed $0\le\gamma<1$, the probability of **any** two negatives at distance at most $m^\gamma$ is at most
$$
                   m^{4-4J/I+o(1)}+m^{-4(1-\gamma)+o(1)}=o(1).
$$
Use lattice maximum distance of bases, cyclically in a periodic coordinate. There are $O(m^4)$ pairs below any fixed witness separation and $O(m^{4+4\gamma})$ other relevant pairs. By (2), every negative on this list has $\theta=\pi/2+o(1)$ uniformly in probability. Indeed a fixed overshoot imposes a strictly larger free-cube cost in a sufficiently large finite witness by compactness and (2). No endpoint claim that the gate succeeds with probability tending to one follows at equality in (1).

**A discontinuous reading in the cubature coupling.** Use the full hypotheses and inputs of [LC139 (1)](coupling139.md), including [FA139](finite139.md)'s lifted paths, with $V=O(m^3)$, $M=O(m)$, all four lengths tending to infinity, and polynomially bounded $\beta$. Choose any fixed $0<\delta<1$, $l=\lceil5\log(m\beta)\rceil$ and $r=\lceil m^\delta\rceil$. Then the entire list of effective plaquette signs agrees on the two coupled paths, except with probability
$$
                         O(M\eta)+m^{-\delta+o(1)}.                 \tag{4}
$$
This uses the extra cubature degree $l(r-1)$ of LC139. The original alphabet order is not asserted.

By LC139 the maximum link error is at most $4\pi/r$ and all labels agree except with probability $O(M\eta)+O(VM\sqrt l\,4^{-l})$. Thus any discrepancy requires an original angle in $|\theta-\pi/2|\le16\pi/r$. For $\beta\ge64\log m$, the one-face LS139 moment at $u=1/2$ and $h_p\ge1/2$ pays at most $32m^{-16}$ per face. Otherwise, condition on all other links and all labels. Using the effective plaquette quaternion as variable, the one-link tilt is exponential of a linear functional of norm at most $6\beta$. Condition also on its imaginary direction. On the indicated short interval and $[\pi/2,\pi/2+1/\beta]$ the radial density is proportional to $\sin^2\theta$ times this tilt and varies by at most a constant factor on their union. Thus the short interval costs at most $C\beta/r$ times the actual negative probability after averaging over directions and pins. Sum (3) over $O(m^4)$ faces. This proves (4) even allowing a zero trace on the discrete end. It does not couple arbitrary discontinuous link readings.

## 3. The entire slow band and the positive plaquette constraint

Use a periodic spatial rectangle of diverging shortest side and $V=O(m^3)$ sites. Take $K=R$ or $K=P_0R$ on spatial row Haar, including both spatial halves, temporal link integration, vertex gauge projection and its own original ordinary Perron divisor. In the neutral case use a separate flat-sign average in each step. Let $K_+$ impose the extra constraint $h_p\le1$ on **every** face of that step, including both spatial end rows, with the same divisor. The repeated common-row indicators are idempotent. It is a symmetric kernel by time reversal and simultaneous spatial cut flips, which allow a closing label to be moved to the other endpoint. These kernels are compact and pointwise $0\le K_+\le K$, but $K_+$ need not be positive semidefinite. Write $B=K-K_+$.

For any fixed $\xi>0$ choose a sufficiently large **fixed** integer $r_0$ depending on the desired accuracy of the local witness. For all sufficiently large $m$,
$$
 \|K^{r_0}B K^{r_0}\|,\quad
 \|K_+^{r_0}B K_+^{r_0}\|\le \rho_m=m^{-1+\xi}.                     \tag{5}
$$
More generally any mark of modulus at most one on a slab of $O(m^\gamma)$ steps and supported on the event of some negative among $O(m^{3+\gamma})$ faces has insertion norm at most $m^{-1+\gamma+\xi}$ after $r_0$ unmarked steps of padding on each side. Take $0\le\gamma<1$. Padding may already be included if all witnesses are strictly off the cut rows. These estimates also hold in the reflected Gibbs completion of VS139 for the analogously padded local marks with that many faces.

For the first bound use the insertion $A$ with the unmarked padding. In $\operatorname{Tr}[(A^*A)^l]$ there are $2l$ alternating slabs of width $w$ including padding. Take absolute values and use a union over one defective face in each. The cube witnesses lie off all shared rows, including in the reversed placements. For each choice, the normalized probability in the corresponding circle is at most
$$
  8\left[(1-u)^{-2k}\exp\{-u\beta(I-\epsilon)\}\right]^{2l}
$$
by LS139 (2), with $k$ the fixed witness size. The unmarked trace $\operatorname{Tr}K^{2lw}$ as well as the factor eight disappear upon taking $2l$-th roots and $l\to\infty$ at **fixed** size and coupling. The unmarked trace tends to one by the Perron normalization and square summability. Choose $\epsilon,1-u$ small enough within $\xi$ in (1). The union costs only the number of candidate faces per slab after the root. The $K_+$ bound follows from pointwise kernel domination by the first padded $B$, testing absolute values. For the reflected Gibbs case use VS139 (2) with the same witnesses and its joint moment (1), which needs no trace. No bound for pinned exteriors is used.

In particular a time-zero indicator of any negative in the spatial row has expectation $\le 2^{2r_0}\rho_m$ in the square of **any** normalized state in $K\ge1/2$. Write that state as $K^{r_0}f$ with $\|f\|\le2^{r_0}$, and apply the padded mark estimate to the row indicator, padding on both sides. This estimate holds on every nonzero normalized survivor in that band after arbitrary previous waits.

Let $k_j,k_j^+$ be the ordered absolute eigenvalues of $K,K_+$ respectively, repeated with multiplicities and padded by zeros. Uniformly over indices with $\max(k_j,k_j^+)\ge3/4$,
$$
           |k_j-k_j^+|\le m^{-1+o(1)},\qquad
          1-m^{-1+o(1)}\le\lambda_+=\|K_+\|\le1 .                   \tag{6}
$$
For the proof, the absolute quadratic form of $B$ on either spectral subspace $|K|\ge1/2$ or $|K_+|\ge1/2$ is bounded by $2^{2r_0}\rho_m$ on unit vectors by inverting the corresponding powers in (5). A negative eigenvalue of $K_+$ at most $-1/2$ is therefore impossible eventually, by $K\ge0$ in operator order. Use min–max on the span of the first $j$ vectors of the operator whose $j$th weight reaches $3/4$. The other operator has at least $j$ positive eigenvalues above that weight minus the error. If both reach $3/4$ use both directions. The top upper uses pointwise domination. Since $\xi$ was arbitrary, (6) follows. Dividing $K_+$ by its own $\lambda_+$ keeps the same order of error.

With a fixed strict margin in (1) all bounds $m^{-1+o(1)}$ in (6) improve to $O(m^{-1-c})$ for some $c>0$. For $M\to\infty$, $M=O(m)$, this also gives
$$
         \frac{\operatorname{Tr}(K_+/\lambda_+)^M}
                   {\operatorname{Tr}K^M}=1+O(m^{-c})               \tag{7}
$$
after decreasing $c$ if necessary. Before the new Perron division the ratio is precisely the probability of all positive plaquette traces up to null ties. Use (3) with slack and a union over the whole period. The new divisor costs $1+O(m^{-c})$ by (6).

**Decision.** At a crossing with $\beta/\log m$ approaching $4/I$, retain the isolated negative faces or use (4). At a strict margin (7) permits the positive plaquette constraint at the same physical period. The strict margin, the projected heat upper on either law, and interacting identification are unproved. [Finite controls](isolated140c.py) test the local derivative constants, powers, sign window and the importance of padding. Compare NG140's source record for Fingberg, Heller and Mitrjushkin on the positive plaquette model. Their numerical results are not used.
