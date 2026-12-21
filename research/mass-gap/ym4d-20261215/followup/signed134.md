# SR134. What an unordered strip reveals about one Wilson link

21 December 2026 UTC. Same-family working argument. On the actual Wilson histories below even a narrow strip of unordered link pairs retains order-one assignment information at large coupling. Averaging the **signed** answer over that strip can remove almost all of it. This obstructs estimating the late response by moving an absolute value or square inside that average. Neither the delayed upper nor a physical mass gap follows.

## 1. Two normalized circles and one sign

Use the ordinary pure isotropic four-dimensional Wilson SU(2) action $\beta(1-\operatorname{ReTr} U_d/2)$, Haar probability, even spatial side $s\ge p+1$, $V=s^3$, even $p\ge4$. Include time links, gauge projection and both spatial half weights in $P=T_s/\|T_s\|$, $K_j=P^j$, $G(j)=\log\operatorname{Tr}K_j$. Use either $r=p$ or $r=2p$. The law $J$ of rows $X,Y$ at times $p,0$ is
$$
 J(x,y)=e^{-G(p+r)}K_p(x,y)K_r(x,y).
$$
These are $F,Q$ of [CA133](cap133.md), respectively. Compare each with **its own** product of marginals. Fix a deterministic order of the spatial links of $Y$, any current link $e$, and let $z$ denote its strict $Y$ prefix.

Draw $z$ under $J$. Draw two independent whole $(p+r)$-circles given that same $z$. Retain $X$ of the first. Write $u,v$ for their values at $e$. Independently choose a fair sign $L$, showing $U=u$ for plus and $U=v$ for minus. Thus $f,h$ are the forecasts given $(X,z)$ and $z$ alone. For $r=2p$ these are exactly the $Q,H$ comparisons of [WS133](score133.md), with $L$ recoded to signs. For $D=(X,z,U)$,
$$
 b=E[L\mid D]=\frac{f(U)-h(U)}{f(U)+h(U)}
             =\tanh\!\left(\tfrac12\log\frac{f(U)}{h(U)}\right).
$$
In particular WS133 (2) gives the signed log odds by changing six faces, with four separate normalizations. The same interpolation works at $r=p$.

**Claim.** For absolute $c>0$, all sufficiently large $\beta$ with $\log\beta\le (p+r)V$, and **each** such $e$, there is a deterministic list of $O(p(1+\log(p+1)/\log\beta))$ link locations whose unordered pairs $O$ give
$$
 B=E[L\mid D,O],\qquad E|B|\ge c,\qquad EB^2\ge c^2.                 \tag{1}
$$
Averaging the genuine comparisons uniformly over the $3V$ locations gives
$$
 \overline{E b^2}\le I_J(X;Y)/(3V)\le 2G(p)/(3V).                    \tag{2}
$$
Indeed $E[b^2\mid X,z]=\frac12\int(f-h)^2/(f+h)\le\int(\sqrt f-\sqrt h)^2\le D_{\rm KL}(f\Vert h)$. Sum by the chain rule. With $d_i(x)=K_i(x,x)$, positivity gives $K_i(x,y)\le\sqrt{d_i(x)d_i(y)}$. Dominate $J$ by the product of two normalized $\sqrt{d_p d_r}$ densities times $\exp(G(p)+G(r)-G(p+r))$ by Cauchy. Relative entropy against this product bounds mutual information from above.

On [DL133](delay133.md)'s cubes and polynomial upper coupling growth, [JH132i](joint132i.md) gives (2) of order $O(m^{-1/11})$ at each step including the last. Thus at growing $\beta$, $\overline{E\operatorname{Var}(B\mid D)}\ge c^2-o(1)$, since $b=E[B\mid D]$. Even squaring $E[|B|\mid D]$ before averaging would give at least $c^2$. This loss occurs already on histories typical in aggregate. Deleting any event of probability $o(1)$ from these bounded expectations changes them by $o(1)$. No uniform estimate conditional on every prefix is used.

## 2. Comparing assignments on the strip

Given $D,O$ draw a second assignment by independently resampling the entire experiment from its conditional law. Call this the redraw. This is a comparison of two valid histories, with every conditional denominator kept. In the original and in the redraw **each** single field has the ordinary circle marginal after averaging. On a marked edge off the prefix the two original values are distinct almost surely. Color it by whether its first-sheet value in the redraw is taken from the first or second original sheet. Marked edges at time $p$ in $X$ have color one.

Here is the needed joint estimate. For $k$ distinct fully marked faces in one orientation, with every vertex off time zero, the probability all $k$ are nonmonochromatic is at most
$$
                          (C\beta^{-a})^k                            \tag{3}
$$
for some absolute $a>0$. To see this, write $H_d=\beta(1-\operatorname{ReTr}U_d/2)$. In an ordinary circle, for any set $S$ of faces of one orientation,
$$
                      E\exp(\tfrac12\sum_{d\in S}H_d)\le C^{|S|}.
$$
Indeed repeat [CP110 §2](period110.md)'s replication with many insertions. In a direction of length $l$ in the face, write the changed partition as $\operatorname{Tr}\prod_{i=1}^l A_i$, one positive transfer per step with just that layer's indicated crossing couplings halved. In a transverse direction use $A_i=T^{1/2}M_iT^{1/2}$ with $M_i$ the slice multiplier. Schatten Hölder bounds the ratio by the geometric mean of the $l$ ratios with each layer repeated. Iterate in all four directions. Exactly $|S|$ of the $(p+r)V$ final choices have the whole orientation weakened. Each ratio is at most the full half-coupling ratio, whose $1/((p+r)V)$ power is bounded by CP110 (2)'s tree estimate and the stated log restriction.

If all $k$ faces change color along their boundaries, either at least half of the first redrawn words have cost $>8\log\beta$, or at least half the faces have a mixed word of the two original fields of cost at most $8\log\beta$. For the former use the joint estimate and Markov. For the latter keep a fixed fraction of vertex-disjoint faces by bounded incidence. For each choice of nonconstant assignments a change of sheet along each boundary supplies a vertex where a fresh gauge in just one original field enters that mixed word once. The original pair law is invariant under these independent gauges off time zero, **before** conditioning on $D,O$. Thus the joint small-word probability is at most $(C(\log\beta/\beta)^{3/2})^{\#\text{kept}}$ by Haar ball volume. A union bound over subsets and at most fourteen patterns per face proves (3). For a mixture of two orientations first keep the more frequent one, reducing $a$.

Take the spatial link $a_1$ parallel to $e$ one time step above it. Form a rectangle of parallel links by translating it in one perpendicular spatial direction through $w$ steps and forward in time through $p-1$ steps. Mark the edges of every plaquette joining neighbors in this rectangle, and all edges of the six faces incident to $a_1$. Choose
$$
 w=\lceil K\log(p+1)/\log\beta\rceil
$$
with $K$ a sufficiently large absolute constant. For sufficiently large $\beta$, $1\le w\le p-1$. Call a bond open if its joining face is monochromatic. With probability $1-o_\beta(1)$ the lower left and upper right corners are joined by open bonds, uniformly in $p$.

Indeed otherwise closed bonds contain a dual path separating the corners. To see this, color sites by reachability from the first corner. Dual edges across changes have even degree at interior dual vertices and an odd number of ends on each boundary arc between corners. Some simple path joins the arcs. A path of length $k<w$ must start within $k+1$ boundary steps of a corner, since it joins adjacent sides. Longer paths have $O(p)$ possible starts. There are at most $4^k$ continuations per start. By (3) the failure probability is at most
$$
 C\sum_{k\ge1} (k+1)q^k+Cp\sum_{k\ge w} q^k,
 \qquad q=C'\beta^{-a}.
$$
This vanishes uniformly by $q\le\beta^{-a/2}$ and $K>4/a$, splitting $p\le\beta^{a/4}$ from larger $p$.

Consequently $a_1$ has color one except with vanishing probability. The other five incident faces away from $e$ are monochromatic with the same qualification. On the face containing $e$, both temporal legs also have color one except with vanishing probability. A different leg would give a change of sheet at its **upper** endpoint and the same one-face Haar estimate, regardless of the color of $e$. No gauge at the shared prefix is needed. This recovers every first-sheet value needed below except $e$.

## 3. A signed local test

Transport the first-sheet $a_1$ along the two temporal legs into $e$'s frame, writing its value as $y$ so the common face contributes $\beta y\cdot u$ up to constants in unit quaternion notation. The other five faces contribute $\beta y\cdot C$, with $C$ the sum of five unit staples in this frame. For $t=u,v$ set
$$
 p_t(y)=\exp(\beta(C+t)\cdot y)/Z(\beta(C+t)),\qquad
 Z(b)=\int e^{b\cdot y}\,dy .
$$
For the original experiment let $U'$ be the other candidate at $e$ and put $R=(p_U(y)-p_{U'}(y))/(p_U(y)+p_{U'}(y))$. With all other fields and the sign fixed, $y$ has law $p_u$ by the six-plaquette Gibbs rule. Here the displayed record $O$ is **not** conditioned on. Thus
$$
             E[LR]=E\left[\tfrac12\int\frac{(p_u-p_v)^2}{p_u+p_v}\right].      \tag{4}
$$
The right side is bounded below by an absolute positive constant. In fact $|C-5u|\le1/10$ with probability $1-o_\beta(1)$ by the six single-face bounds in §2, since each of the six unit staples is close to $y$. Also $|u-v|\ge d/\sqrt\beta$ with probability at least $3/4$ for small fixed $d>0$. Conditional on $z,u$ the independent second value has density at most $C_0\beta^{3/2}$ by the single-link mixture bound of CP110 §3.

For detail, $\nabla^2\log Z(b)$ is the tilted covariance. With $\rho=1+|b|$, its axial variance is at least $c_0/\rho^2$ and transverse variances at least $c_0/\rho$. Indeed $h=1-y\cdot\widehat b$ has density proportional to $e^{-|b|h}\sqrt{h(2-h)}$ with integral comparable to $\rho^{-3/2}$. Both $[1/8,1/4]/\rho$ and $[1/2,3/4]/\rho$ have mass bounded below. Use their separation and the transverse variance $E[h(2-h)]/3$. At zero choose any axis. On the segment from $\beta(C+u)$ to $\beta(C+v)$ the second derivative in the segment parameter is bounded below by a positive constant on the event just given. For $|u-v|\ge1$ use the minimum eigenvalue. Otherwise the segment direction has absolute cosine at most $(3+1/10)/(5-1/10)$ with the radius by $u\cdot(u-v)=|u-v|^2/2$, so use the transverse bound. The midpoint Jensen gap of $\log Z$ equals $-\log\int\sqrt{p_u p_v}$. The integral in (4) including its half is at least $1-\int\sqrt{p_u p_v}$. This proves the lower bound.

Compute $R'$ from the redraw. Since $U,U'$ are unchanged and all its other inputs agree with probability $1-o_\beta(1)$ by §2, $E|R-R'|=o_\beta(1)$. Conditional independence gives
$$
 E|B|\ge E[B E(R'\mid D,O)]=E[LR']\ge E[LR]-o_\beta(1).
$$
This proves (1). Any larger unordered record preserves the lower by conditional Jensen. Using only the one first-sheet spatial edge at the far corner in place of $X$ also suffices for (1).

### Clipping the sum still fails after the premature square

Set $W=(X,z)$. For some absolute $c_1>0$, uniformly in the chosen location and fixed order,
$$
 \Pr\{E[|B|\mid W]<c_1\}=o_\beta(1).
$$
Indeed (4) holds conditionally on $W$. The second value $v$ still has its law given $z$ alone even given the entire first field. Thus $\Pr(|u-v|<d/\sqrt\beta\mid W)\le1/4$. The conditional probability of $|C-5u|>1/10$ and the conditional mean of $|R-R'|$ both tend to zero in first norm by the preceding unconditional bounds. Outside a set of $W$ of vanishing probability, (4)'s conditional lower is therefore bounded away from zero even after subtracting the redraw error. Use $E[|B|\mid W]\ge E[LR'\mid W]$.

For each location $i$ take $W_i$ from **one** ordinary history. Let $v_i^+$ denote either $E[B_i^2\mid W_i]$ or $E[(E[|B_i|\mid D_i])^2\mid W_i]$ using the corresponding strip experiment at that prefix. Each dominates $(E[|B_i|\mid W_i])^2$. Hence
$$
                  E_J\left[1\wedge\sum_i v_i^+\right]\longrightarrow1
                     \quad(s,\beta\to\infty) .                      \tag{5}
$$
In fact the expected fraction of indices failing the lower $c_1^2$ tends to zero, so with probability tending to one at least half the indices pass. No independence between histories at different links or union bound over the whole row is needed. For $r=p$ this rules out either substitution in the clipped test of [ST134](stopped134.md). It leaves $E[b_i^2\mid W_i]$ itself available.

## 4. Scope and search

The two-current sign comparison in Michael Aizenman's [Geometric analysis of Ising models, Part III, §7, Theorem 7.5 and (7.18)](https://arxiv.org/pdf/2509.02850v3#page=20) suggests pairing histories before estimating their signs. Here the alternative assignment comes from an actual conditional redraw. There is no Ising switching or ferromagnetism hypothesis. The mixed-word argument continues [PR28](parity28.md) and the posterior warning in [RP113 §2](period113.md). A bounded default-branch and open-PR search for Wilson replica covariance also returned [PR 10114](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10114) on inherited densities. No late heat bound was imported.

[Finite diagnostics](signed134.py) test the two normalizations, posterior projection, mixed-word gauge and rectangle separation. The massless and hidden binary controls of [DL133 §4](delay133.md) concern the actual heat, including a mode with arbitrarily small witness overlap. They remain adverse after any exact disintegration. A cutoff obstruction to an augmented test says nothing about which modes survive matching. Keep the signed average over the entire strip before comparing periods. The estimate on that average for the selected interacting refinement remains open.
