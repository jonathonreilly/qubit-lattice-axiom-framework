# RS117. A simultaneous Wilson shell test at the full physical exponent

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, rare117. Working implication, same family, analytic self-check only. This uses observable Wilson separating surfaces, absent in [RG117](rare117.md). The needed upper remains open.

## 1. Statement

Use pure isotropic four-dimensional Wilson SU(2) at the finite crossing of [CR116](critic116.md), $m$ dyadic, $s=m^{12}$, $S=s/m$, $2d/m\sim C\log S$, $C>0$, $T=4\lfloor m^{3/2}/4\rfloor$. Assume $\beta_m\le m^{25/4}$ and both unproved bounds CR116 (1) with $0\le\rho<3$. Take its stationary cylinder law $P_m$ with the true Wilson transfer. Import CR116 §§4–5 with their hypotheses, in particular the positive time semigroup, simple vacuum and relative matching on the common free ultralimit of constants and **all** gauge-invariant families of fixed bounded physical support, fixed positive physical time buffer and uniformly bounded raw second norms. This specific completion is needed for the near-extremizing event families below. Write $g=\inf\operatorname{spec}(H|_{1^\perp})$ with $g=\infty$ on the empty complement. Fix $\kappa>0$ such that
$$
                      G_\kappa=(3-\rho-2\kappa)/C>0.
$$
The only gap input is [PA116 (1)](poly116.md) with its hypotheses on that same running. For each $r\ge0$ with $\rho+2r<3$, generators in the above class with amplitude at most $S^{r+o(1)}$ have no spectral weight in $(0,G_r)$, where $G_r=(3-\rho-2r)/C$. The assertion for these individual vectors in the full space follows from their unchanged time Grams. No such edge is assumed for arbitrary raw second norms. The uniform local comparisons of CR116 permit the use of its other laws on each fixed window after an arbitrarily small slack in $\kappa$.

Let $B$ range over fixed physical boxes strictly in the future. Choose a slightly larger fixed future box with room for a collar of $B$ and an outer surface beyond it. In that collar prescribe $M\ge1$ finite chains of shells enclosing $B$, each nested from the exterior inwards. $M$ is fixed but the length in each chain may diverge arbitrarily with the cutoff. Different chains may cross. Each shell records the tangential Wilson edges of a lattice box boundary as in [MA60 §1](match60.md). One may use other separating link sets with the same Gibbs property and nesting. Choose at least three disjoint nested surfaces if testing against RG117. Write $D_i$ for events on the individual shells, $D=\bigcap_i D_i$, $q_m=\max_i P_m(D_i)$. Define
$$
 b_{B,\kappa}(t)=\lim_{\omega}\sup_{0<q_m\le S^{-2\kappa}}
       \frac{P_m(\theta D\cap \tau_{mt}D)}{q_m},\qquad
 t=1,2,\ldots ,                                                     \tag{1}
$$
where the supremum is over gauge-invariant shell events and $\theta$ is time reflection. In (1) use the same $D$ on both sides. For **any** such prescriptions, for $0<\gamma\le G_\kappa$,
$$
 \boxed{\quad g\ge\gamma\quad\Longleftrightarrow\quad
    \text{for every }B,\quad\liminf_{t\to\infty} b_{B,\kappa}(t)^{1/t}
                 \le e^{-\gamma}.\quad}                              \tag{2}
$$
If $g<G_\kappa$, the supremum over $B$ of these lower limits equals $e^{-g}$. In the necessary adverse construction the same shell events work at **all** delays. Their common intersection, every individual event and every nonempty partial intersection have probabilities comparable to $q_m$ by fixed factors independent of delay in the ultralimit. The proof permits arbitrary finite numbers of simultaneous geometries, with explicit cost $M$. This strengthens the single-lag use of MA60 (10), where the shell probability allowance can grow as the reciprocal of the small return being tested.

## 2. Extract one rare indicator before sending the delay to infinity

The upper $b_{B,\kappa}(t)\le e^{-gt}$ follows by choosing near-extremizers at fixed $t$. The local reading $1_D/\sqrt{q_m}$ has raw second norm at most one and mean tending to zero. This direction uses the actual full edge only as a premise of the implication.

Conversely assume $g<G_\kappa$. Take any $G$ with $g<G<G_\kappa$, choose $\kappa'>\kappa$ so $G<G_{\kappa'}$, and fix $g<u<v<G$. Some generator $F$ of raw norm at most one in a fixed $B$ has positive spectral weight $w_0$ on $(0,u]$ by totality and simplicity. Discard $F1_{\{|F|\le S^{\kappa'}\}}$. By PA116 this removes no such weight. The remaining mark is supported on a set of probability at most $S^{-2\kappa'}$. Replacing it by its absolute value increases every uncentered reflected pairing with its delayed copy, by the triangle inequality on the underlying probability law. Thus at each fixed physical delay $t$ this new pairing has limit at least $w_0e^{-ut}$.

At the cutoff let $z$ be the supremum of $P_m(\theta A\cap\tau_{mt}A)/P_m(A)$ for gauge-invariant events on $B$ of positive probability at most $S^{-2\kappa'}$. The pairing of the nonnegative remaining mark is at most $\Phi(z)=z(1-\log z)$, with $\Phi(0)=0$. For clarity [CR60 §2](critic60.md) applies directly at a **physical** delay here. For this mark with tail function $L(x)$ the joint tail for $0<y<x$ is bounded by $\min(L(x),z\sqrt{L(x)L(y)})$ by reflected Cauchy and equal marginals. Integrate twice over this triangle, taking the first bound below $y=zx$ and Cauchy in $x$ with $y=ax$ above, using $\int x L(x)\,dx\le1/2$. The two costs are $z$ and $-z\log z$.

Choose just one fixed large integer $t_0$ so $\Phi(e^{-vt_0})<w_0e^{-ut_0}$. Near-extremizing events $A=A_m$ then have $0<p_m=P_m(A)\le S^{-2\kappa'}$ and $f=1_A/\sqrt{p_m}$ has limiting return at least $e^{-vt_0}$. Its mean vanishes. Thus
$$
          \|1_{(0,G]}(H)[f]\|^2\ge w=e^{-vt_0}-e^{-Gt_0}>0.         \tag{3}
$$
This selection fixes $A$ once, before any later delay. Choices on cutoff sets outside the ultrafilter do not affect the conclusion.

## 3. Stop from the exterior, project, then remove both endpoints

Put $h_i=P_m(A\mid S_i)$ for the shell record $S_i$ and set $D_i=\{h_i\ge\alpha\}$ with $\alpha=w/(4M)$. The finite Wilson Gibbs equation gives $h_i$ also as the conditional probability given the **entire exterior** including $S_i$. Indeed no plaquette requires links strictly on both sides of the tangential boundary. The endpoint Perron factors for the stationary cylinder are outside, and change of variables gives gauge invariance. In particular $P_m(D_i)\le p_m/\alpha$, which eventually meets (1).

Let $\mathcal E$ be the full exterior of the extra outer surface. In a chain, the event that the first failure from the outside occurs at $i$ uses only data exterior to $S_i$, including that surface. Conditional expectation of $1_A$ there is $h_i<\alpha$. Summing the disjoint possibilities, conditioning back onto $\mathcal E$ and adding the $M$ chains gives
$$
  0\le U=P_m(A\cap D^c\mid\mathcal E)\le M\alpha,\qquad E U\le p_m.
$$
$U$ itself is a mark on the extra outer surface by the same Gibbs equation. It has exactly the same reflected vector as $1_{A\cap D^c}$ since every past test is exterior, as in CR116 §4. Hence
$$
  \|[f]-[1_{A\cap D}/\sqrt{p_m}]\|^2
       \le\lim_\omega E U^2/p_m\le M\alpha=w/4 .                    \tag{4}
$$
By (3) and the triangle inequality the surviving mark has squared spectral weight at least $w/4$ on $(0,G]$. At every fixed $t\ge0$ its uncentered return is therefore at least $(w/4)e^{-Gt}$. Dropping both endpoint constraints $A$ only enlarges this joint probability. Since $q_m\le p_m/\alpha$,
$$
                b_{B,\kappa}(t)\ge \frac{w^2}{16M}\,e^{-Gt}.         \tag{5}
$$
The same lower holds for these particular events and for every nonempty partial intersection divided by the original $q_m$. At $t=0$ it gives the probability comparability by ordinary Cauchy. Taking $G$ down to $g$ proves (2). If the prescriptions depend on $t$, even $M=M_t=e^{o(t)}$ suffices by the same proof at each fixed $t$ and (5). Then the chosen shell events may depend on $t$.

**Checks and next step.** Disjoint shells of the Poisson control RG117 have no such Wilson projection. In a light species the event of seeing a point in each of three disjoint fixed windows costs $O(\epsilon^2)$ while the two-box return costs order $\epsilon$. In contrast a persistent rare stationary Markov bit with probability $p\to0$ and physical rate $h$ on a single time axis passes the common-event requirement for finitely many intermediate times in a bounded collar. Its conditional survival over duration $r$ is at least $e^{-hr}$ by the no-refresh event. Thus even exact separation on that axis alone is insufficient. An actual Wilson upper in (1) along arbitrarily late fixed physical delays is still required. Test mutually transverse choices of the nested surfaces, retaining their intersection and the denominator of the largest single event. Applying ordinary Cauchy after deleting the shared endpoint would discard (4)'s reflected-norm saving. No physical gap or interacting identification follows without the missing estimates.

**All-event adverse check.** In RG117 even one microscopic shell in each list forces (1) to vanish for *every* allowed list of events, despite $g=0$. Use box skins of bounded lattice thickness. On two disjoint such skins $U,V$ in the infinite field, split off the pairs wholly in either skin as independent extra noise. The remaining counts on each skin separately are independent Poissons with means $\lambda_U(x),\lambda_V(y)\ge\vartheta$ per species, by the monomers. The only shared terms are pairs across the skins with intensities $\vartheta K(x,y)$. Use the exponential vectors of RG117 §2 with parameters $z_x/\sqrt{\lambda_U(x)}$ and $w_y/\sqrt{\lambda_V(y)}$. Their cross Gram is $\exp(\bar z\cdot Qw)$ with
$$
          Q_{xy}=\vartheta K(x,y)/\sqrt{\lambda_U(x)\lambda_V(y)}
$$
in each species and zero across species. This follows by the independent Poisson generating functions, whose linear terms cancel. Both within-skin Grams are the same formula with identity matrix. Expanding in singular-vector bases therefore bounds the centered correlation norm by $\|Q\|$ when $\|Q\|\le1$, since each positive-degree coefficient uses at least one singular value. Independent internal pairs and passing to binary readings cannot increase this bound. Every skin lies in a bounded number of coordinate planes, each of kernel mass at most $(1-q)/(1+q)=O(1/m)$ by RG117 (2) at transverse momentum zero. Row and column sums give $\|Q\|=O(1/m)$ uniformly in species. For any constituent event on such a skin, intersecting its reflection with the delayed copy thus costs at most $q_m^2+O(q_m/m)$. Dropping the other constraints in (1) gives $b_{B,\kappa}(t)=0$. This separates the actual Wilson projection step from every spatial test used by RG117.
