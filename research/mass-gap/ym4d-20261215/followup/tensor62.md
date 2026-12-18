# TT62. A block of Wilson lines at two thermal periods

18 December 2026 UTC. Same-lineage working proof from [e4bcd773](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/tree/e4bcd773) and the indicated follow-up arguments. Ordinary isotropic four-dimensional pure Wilson SU(2), probability Haar and exponent $\beta\sum_p\frac12\operatorname{ReTr}U_p$, $\beta>0$. No framework or empirical input.

**Result.** The short log heat may have any power below three if at a longer subpower period the log heat is $o(s)$ in the spatial side **in links**, for bounded readings with the indicated vanishing returns. No restriction ties this side to the inverse spacing. At fixed coupling $o(s)$ already at the short period suffices for an edge. This improves the $o(s/\log s)$ fixed-coupling condition of [AR60](array60.md). The parallel [CR62 §1](critic62.md) gives a stronger fixed-coupling result via tail triviality. Here the main use is simultaneous refinement without CR62’s lower size condition. The new inputs to the proof are a bound on prediction inside a block of lines, and simultaneous propagation from both chronological orders on narrowing strips. No required heat upper at growing coupling is proved.

## 1. Two periods and one probability law

Use the volume-first translation invariant Gibbs law $\mu$ of [MA57 §§1–3](match57.md) with axial and diagonal reflection symmetry and positivity, including the planes $t+x_j=c$ at all integer offsets. Denote its normalized positive time contraction by $R[1]=[1]$ and put $H=-m\log R$, allowing infinite energy at zero transfer. The inverse spacing $m\ge1$ is integral. This argument does not need a last crossing until explicitly invoked. At the same coupling use a separate ordinary periodic spatial cube of even side $s$ with the full gauge-projected symmetric Wilson transfer $T_s$, half spatial weights and all temporal links integrated. Set
$$
 S=s/m\to\infty,\qquad G(v)=\log\operatorname{Tr}(T_s/\|T_s\|)^{2v},
 \qquad 2u/m\sim C_*\log S,\quad C_*>0 .
$$
Take an integer pitch $D\ge(\log S)^2$ in physical units with $\log D=o(\log S)$. Let $v_D=\lfloor mD/4\rfloor$, $M=\lfloor S/(64D)\rfloor$. These periods are at the **same** coupling and side.

Consider a centered real gauge invariant $F$ of raw second norm at most one, supported at times $[0,mW]$ with spatial widths at most $mW$, $W\ge1$ a fixed integer. Take $|F|\le B/2$, $2\le B\le S^{\kappa+o(1)}$. Let $\check F$ be the time reversal in that interval, link orientations included. Assume as $h\to\infty$ along the sequence
$$
              \|R^{mh}[F]\|+\|R^{mh}[\check F]\|=o(1).              \tag{1}
$$
It suffices to have this for $h\ge\sqrt{\log S}$, by monotonicity. Require
$$
 G(u)\le S^{\delta+o(1)},\qquad \delta,\kappa\ge0,\quad
 \delta+2\kappa<3,\qquad B^2 G(v_D)=o(m S).                         \tag{2}
$$
Then
$$
 \|\mathbf1_{[0,E]}(H)[F]\|\longrightarrow0
 \quad\text{for every }0\le E<(3-\delta-2\kappa)/C_* .             \tag{3}
$$
The last condition in (2) can be dropped if $M^2\le c mD$ eventually for a sufficiently small absolute $c$. It also follows from the short bound alone when $B^2G(u)=o(mS)$, since $v_D\ge u$ eventually. For example if $m=S^{\gamma+o(1)}$, the one-period sufficient range is $\delta+2\kappa<\min(3,1+\gamma)$.

## 2. The cost of forgetting earlier blocks

Place the $M^3$ translates in a grid of pitch $mD$ in the inner box of [PE55 §2](period55.md). Use signs $X_i$ with conditional means $F_i/B$, with fresh independent coins given the field. Divide each of the last two axes into consecutive chunks of
$$
 a=\min(M,\lfloor\sqrt{c mD}\rfloor)
$$
sites, allowing shorter final chunks. A block consists of the entire first axis over one transverse pair of chunks. Order blocks lexicographically, then sites inside each block in $(x,y,z)$ lexicographic order with $x$ the first axis. Define
$$
 p_i=E(F_i\mid X_{<i}),\qquad
 l_i=E(F_i\mid X_{<i}\text{ in the same block}).
$$
These are also the predictions of $B X_i$ from the corresponding histories. The key estimate proved in §§3–4 is $\max_i E l_i^2=o(1)$. There is no upper on the number of longitudinal predecessors in this estimate.

For $a<M$ the divergence of the sign law from the product of its block marginals is at most $29G(v_D)(\lceil M/a\rceil+\lceil M/a\rceil^2)$. Indeed apply [PE55 (1),(6)](period55.md) as in AR60 §1. Across a gap $v\le s/4$, two records in opposite slabs of common width $w'$ with $2w'+v\le s$ have information at most
$$
              2(2w'+v)\,14G(v)/s+G(v)\le29G(v).
$$
Use the union of patterns and its reflection before projecting to the desired records. Apply the chain rule first to the $y$ chunks against their preceding chunks, then within each unconditional $y$ chunk to the successive $z$ chunks. Gaps exceed $v_D$ and all transverse extents fit since $M mD\le s/64$. Pinsker on the chain within the ordered list gives
$$
 \frac1{M^3}\sum_i E(p_i-l_i)^2
 \le \frac{C B^2 G(v_D)}{M a^2}
 \le \frac{C'B^2G(v_D)}{mS}.                                      \tag{4}
$$
Constants may depend on $c$. For $a=M$ the left side is zero. This charges correlations across all blocks, without rotating any conditional Gibbs law.

Write $P_i=E(p_i\mid\text{field})$ and $L_i=F_i-P_i$. Let $Y$ be the **real** reflected array of $F_i$ across the time gap $u$, which determines every opposite $L_i$. The raw second norm of $L_i$ is at most one by conditional projection and averaging the coins. As in AR60,
$$
 \sum_i\langle[L_i],R^u[L_i]\rangle
   =\sum_i E[(B X_i-p_i)L_i^{\rm opp}]
   \le B\sqrt{2M^3 I(X;Y)}\le B\sqrt{58M^3G(u)}.
$$
The equality integrates the coins. For the inequality condition on $Y,X_{<i}$, use binary Pinsker, sum by the information chain rule and apply Cauchy. Real records are allowed by finite partition refinement. Restrict to the energy band and use the triangle inequality on the direct sum with averaged counting measure. Translation, projection and (4) give
$$
 \|\mathbf1_{[0,E]}(H)[F]\|
 \le \left(\max_i E l_i^2+\frac{C' B^2 G(v_D)}{mS}\mathbf1_{\{a<M\}}\right)^{1/2}
      +\left(\frac{58 B^2 G(u)e^{2uE/m}}{M^3}\right)^{1/4}.          \tag{5}
$$
The last term tends to zero in (3). Using two randomized arrays here can lose another amplitude factor.

## 3. An analytic polynomial for a raw prediction

Fix $i$ at the origin. Let $A$ be $l_i$ averaged over the private coins at fixed field. It has raw second norm at most one and sup norm at most $B$. On mesh displacements $t\in m^{-1}\mathbb Z$ write
$$
 f(t)=E_\mu[A\,U_0^{mt} F_i],\qquad f(0)=E l_i^2 ,
$$
where $U_0$ translates the raw field reading in time. This is an ordinary covariance at zero displacement. In its two time orders at arguments $\pm t$, $t>W$, it equals respectively
$$
 f_+(t)=\langle[\check A],R^{m(t-W)}[F_i]\rangle,\qquad
 f_-(t)=\langle[\check F_i],R^{m(t-W)}[A]\rangle .
$$
Both continue holomorphically and bounded by one to $\Re t>W$. In particular on $\Re t=W+h$ their moduli are at most the respective norms in (1). This uses the same measure and predictor throughout.

Put $d=2^{-100}D$, $K=a^2$, and $L=C_0(1+K+\log B)$ with a sufficiently large absolute $C_0$. There is a polynomial $P$ with
$$
 \sup_{|z|\le2d}|P(z)|\le e^L,\qquad
 \sup_{t\in[-d,d]\cap m^{-1}\mathbb Z}|P(t)-f(t)|
                  \le e^{L-c_0 m d},\quad c_0>0 .                 \tag{6}
$$
Here are details of the step adapting [PX51 §§3–4](prefix51.md) and PE55 §3. Expand $l_i/B$ in the Walsh basis of the earlier signs with the **same first coordinate only**. At most $K$ such signs occur. Coefficients are bounded by one as functions of earlier whole planes, by fair averaging in the expansion variables. Integrate the coins. Each term for $f/B^2$ has a product of three unit-bounded prefix marks, supported respectively at $x<0$, at $x=0,y<0$, and at $x=y=0,z<0$ in grid centers, paired with $F_i/B$.

For any coefficients of absolute sum at most one annihilating mesh polynomials of degree $<k$, combine the shifted copies of $F_i/B$ with these coefficients. Apply reflected Cauchy successively at $t+x=-D/8$, $t+y=-D/4$, $t+z=-D/2$ in physical coordinates rounded to integral lattice levels. At each cut discard the next group and its previous images on the negative side. All retained centers have the current coordinate zero up to the bounded support widths. A reflection in $t+x_j=-b$ sends the time to $-b-x_j$, preserving later coordinates. Thus every retained image fits strictly on the required side for large $D$. After three squarings only the original of eight combined marks has times near zero. Hold the other seven fixed, all at times $\le-D/8+O(W)$. The time transfer gives a holomorphic function of the original shift bounded by one on $|z|\le D/16$. Subtracting its Taylor polynomial costs at most $2(16d/D)^k$. Taking eighth roots bounds the initial linear combination by $2\cdot2^{-12k}$.

Duality of distance to a subspace in finite sup norm now gives approximants of degree $k-1$ with that mesh error through $k=\lfloor md/10\rfloor$. Each successive difference of degree $k$ costs at most $4\cdot2^{-12k}$ on the mesh. Interpolate at $k+1$ almost equally spaced nodes of separation at least $d/k$ in $[-d,d]$. The absolute Lagrange weights sum to at most $(3k)^k2^k/k!\le(6e)^k$ on $|z|\le2d$. Summing these differences gives a bounded final polynomial per term. Summing at most $2^K$ terms and restoring $B^2$ proves (6).

## 4. Keeping the saving on a shrinking strip

Here $L\le\epsilon md$ for any required small fixed $\epsilon$ by choosing $c$ sufficiently small, since $\log B=O(\log S)=o(md)$. Also $L=O(S^2)$ regardless of how large $m$ is. A single propagation to a vertical at bounded distance from the time overlap would spend $L$ against a saving only proportional to $m$.

Put $r=d/32$. On the vertical $z=2r+iy$, $|y|\le r/2$, both errors $P(\pm z)-f_\pm(z)$ are at most $\exp(L-c_1mr)$ in modulus for an absolute $c_1>0$, enlarging $L$ by an absolute constant if needed. Indeed interpolate each error from $k+1$ nearly equally spaced nodes of $[1.9r,2.1r]$, $k=\lfloor c_2mr\rfloor$, $c_2>0$ sufficiently small. Gaps are at least $r/(10k)$, Lagrange cost at most $(22e)^k$, and (6) applies at both signs. On the circle of radius $1.6r$ around $2r$ the Cauchy remainder costs at most $C e^L(0.6/1.5)^{k+1}$ by the ratios of distances to each node. The circle lies in the chronological half-plane.

For use below, on a rectangle of width $w$, height $2h$, centered at $(x_0,0)$, a harmonic upper for the influence of the two horizontal sides is
$$
 J(x,y)=\frac{\cos(\pi(x-x_0)/(2w))\cosh(\pi y/(2w))}
             {\cos(\pi/4)\cosh(\pi h/(2w))}.
$$
It is nonnegative and at least one on those sides. At $|y|\le h-b$ it is at most $3e^{-\pi b/(2w)}$. To propagate from the right side a lower for its influence is the affine horizontal fraction minus $J$. All logarithmic estimates below follow by the maximum principle for log modulus.

Set $r_0=r/1024$, $h_0=256 r_0$. On $\Re z=W+r_0$, $|\Im z|\le h_0$ the two log errors are at most $-A_0$, $A_0=c_3mr_0$, $c_3>0$ absolute. Indeed on $W<x<2r$, $|y|<r/2$ use the harmonic lower for right-side influence
$$
 \cos(\pi y/r)\frac{\sinh(\pi(x-W)/r)}{\sinh(\pi(2r-W)/r)} .
$$
It is at least a positive absolute constant at these points. The other sides cost at most $L+1$, so decrease $\epsilon$ to obtain the assertion. Half-plane boundaries may be taken by bounded limits.

Halve $r_j$ successively until $r_J\in[\sqrt{\log S},2\sqrt{\log S})$, and put $h_{j+1}=h_j-32(j+1)r_j$, so $h_J\ge128r_0$. Let $L_0=L$. On $|\Re z|\le W+r_j$, $|\Im z|\le h_j$ maintain $\log|P|\le L_j$ and on both verticals maintain log error $\le-A_j$ against the appropriate time order. With $\rho_j=2^{-10(j+1)}$ take
$$
 L_{j+1}=1+\rho_j L_j,\qquad
 A_{j+1}=(1/2-\rho_j)A_j-(L_j+1).                                 \tag{7}
$$
Indeed on the full strip the vertical values of $P$ cost at most $\log2$, and $2(W+r_j)\le4r_j$ eventually. Apply the horizontal estimate to get $L_{j+1}$. On each separate chronological strip of width $r_j$ starting at $W$ in its own coordinate, the log error costs at most $L_j+1$. At its midpoint the outer side has influence at least $1/2-\rho_j$ by the same estimate. This gives (7).

To justify the positive margins, $L_j\le2+2^{-10j}L$, and
$$
 \frac{A_j}{mr_j}\ge
 c_3\Big(1-2\sum_{i\ge0}\rho_i\Big)
   -C\left(\frac1{mr_J}+\frac L{mr_0}\right)
 \ \ge\ c_3/2
$$
by iteration, for sufficiently small $\epsilon$ and large $S$. Thus on the last two verticals $P=o(1)$ uniformly by (1). For any fixed $b>0$ their log modulus is eventually at most $-b$. At zero the bound is then at most
$$
             -b+3(L+2+b)\exp[-\pi h_J/(4(W+r_J))]=-b+o(1)
$$
since $D\ge(\log S)^2$. Hence $P(0)\to0$. Equation (6) proves the uniform raw prediction bound needed in (5). In particular the argument allows $m=1$ and uses no passage to the continuum on growing time intervals.

## 5. Limits, arbitrary waits and controls

* Under MA57's last-crossing hypotheses, its (1) in both time orders gives (1) here. At fixed $\beta$, $m=1$, on a joint translation-ergodic component with the stated swap positivities, the same conclusion holds for each fixed centered $F$. By the swap argument of MA57 §4 an invariant of a single axial translation is jointly invariant. Average the future time translates of $F$ in raw norm before taking the reflected quotient. Ergodicity gives zero limit, so the projection onto time invariants is zero. Apply the spectral theorem, also to $\check F$. Consequently $G(u)=o(s)$ along even sides tending to infinity at this fixed coupling gives a lattice gap at least $2/C_*$ on the centered local completion by (3) with $\delta=1$. No uniformity in $\beta$ follows.
* In a joint refinement, take convergent means and translated reflected Grams at fixed physical separations, with a strongly continuous nontrivial reconstruction on which the indicated families are total after adjoining constants. Continuous spectral cutoffs below the threshold pass by polynomial approximation in $e^{-H}$ with zero constant. Thus (1)–(3) on that family give a unique time vacuum there and
$$
        \|e^{-\tau H_{\rm lim}}g\|\le
        e^{-\tau(3-\delta-2\kappa)/C_*}\|g\|
$$
for every centered $g$, in particular every surviving vector normalized after any previous wait. This gives no relative assertion on cutoff outputs vanishing in the limit. With the MA57 hypotheses, $G(v_D)=o(mS)$ suffices in the long test for uniformly integrable raw squares by clipping and centering at fixed height, then using raw contraction. For the full bounded raw-second-norm completion with positive buffers, one may instead use [SW58 (4)](swap58.md) as in AR60, paying $B=C\exp[C_F(\beta+m^3\beta^{1/4})]$ in **both** places in (2). The replacement preserves the vector before taking the limit.
* For the positive spectrum alone, apply the proof to $(F-U_0^m F)/2$. Its reversal has the opposite difference of the reversed reading. In both time orders $\sup_{0\le x\le1} x^h(1-x)=O(1/h)$ gives (1) without the crossing. Invert the multiplier $(1-e^{-H})/2$ on compact positive intervals. The resulting estimate is on the complement of the whole zero space.
* Outside Wilson, a Bose gas with nonzero momenta $2\pi j/S$ has log heat $\sum_{j\ne0}-\log(1-e^{-T\omega_j})$ at physical period $T$. For $\omega_j=|2\pi j/S|$, every $0<\|j\|_\infty\le S/(12T)$ contributes at least $-\log(1-e^{-1})$. This fails every short power $\delta<3$. For $\omega_j=\sqrt{g^2+|2\pi j/S|^2}$, $g>0$, use $\omega_j\ge g-\epsilon+c_\epsilon|2\pi j/S|$ for $0<\epsilon<g$ and sum three geometric series. The log heat tends to zero at both periods when $g C_*>3$.
* Tensoring a two-level factor of energy $e_S\to0$ adds $\log(1+e^{-Te_S})\le\log2$ to log heat. It survives both power tests. A centered unit vector on it gives ratio $e^{-\tau e_S}$ at every wait. It violates the full diverging-time form of (1) for a suitably slow diverging time, and may disappear from the tested family entirely. In particular, **if (1) is tested only from $\sqrt{\log S}$ onwards**, a collapsing rate $(\log S)^{-1/4}$ would pass that single return test. In a system without the spatial assumptions such a return alone proves no gap. A norm with spectral masses $1,\epsilon$ at energies $1,\epsilon$, respectively, tends at fixed waits to the massive answer, yet at wait $2\log(1/\epsilon)$ the ratio for another unit tends to one. Totality and the order of limits matter.

## 6. Sampling the two costs

For a prescribed prefix of $k$ signs, rejection from independent exact histories and coins takes between $(4/3)^k$ and $4^k$ proposals in mean. Averaged over a prefix from the true marginal it takes exactly $2^k$, by summing its probability times the reciprocal. The square $E l_i^2$ is the expectation of two readings from independent histories conditional on the same block prefix. The first history may be the original. Reuse without redrawing gives $E F_i^2$. To evaluate the time identity in §2 draw both sides on one field with separate coins. Subtract from each reading one fresh draw given its **own** full prefix, with the two redraws conditionally independent. The product has mean $\langle[L_i],R^u[L_i]\rangle$, modulus at most $B^2$ and average cost $1+2^{k+1}$ histories. This assumes an exact sampler for the required $\mu$ marginals. It does not supply one.

### A separate unbiased estimator of the finite Wilson log heat

At each fixed $s\ge4$, $\beta>0$ and integer $v\ge1$, an exact estimator of $G(v)$ has variance at most four and finite mean work, using no Perron function, transfer normalizer or integrated-kernel oracle. Work is enormous. The point of the coupling below is to keep the variance finite **and** permit unbounded, increasingly expensive periods. This construction is unnecessary for (5).

Write $Z_l=\operatorname{Tr}T_s^l$, with plaquette weights $e^{-\beta(1-\operatorname{ReTr}U_p/2)}$ throughout this calculation. For $l=2^{j+1}v$ define $p_l=Z_{2l}/Z_l^2$. By the normalized spectrum and telescoping,
$$
 G(v)=\sum_{j\ge0}2^{-j-1}(-\log p_{2^{j+1}v}),\qquad
             G(v)\le-\log p_{2v}\le2G(v).                          \tag{8}
$$
Indeed $-\log p_{2v}=2G(v)-G(2v)$ and $0\le G(2^jv)\le G(v)$. Compare [L29 §1](lift29.md).

Draw two independent open paths, each with $l$ spatial rows, full spatial weights and $l-1$ temporal crossings. Each crossing weight $w$ includes its temporal links and lies in $[\lambda,1]$, $\lambda=e^{-6\beta s^3}$. Put $a_0=\lambda^2$. To test parallel closure, insert two fresh Haar crossings connecting each end to its own start, and accept with the product weight. Crossed closure instead connects each end to the other start. The success probabilities $p_\parallel,p_\times\ge a_0$ obey $p_\times/p_\parallel=p_l$, since the open normalizers cancel.

**Couple the tests.** Independently mark each internal crossing given its path with probability $\lambda/w$. A mark replaces the factor in the joint density by the constant $\lambda$, an unmarked crossing has factor $w-\lambda$. If both paths have a mark at a common internal time, swap the suffixes immediately after the first such time, including subsequent marks. This measure-preserving involution interchanges closure types. The common crossing variables are Haar there and can stay in place. Hence on the event of such a time use the **same parallel outcome for both tests**. Else perform the two actual tests. Both marginals are exact. Their probability of disagreement is at most $(1-a_0)^{l-1}$ by conditional independence of the marks. Copying the parallel outcome indiscriminately would force a zero estimate.

Repeat with fresh independent path pairs and marks until each test has succeeded at least once, with first hit indices $N_\parallel,N_\times$. For $H_k=\sum_{i=1}^k1/i$ use
$$
 D_j=H_{N_\times-1}-H_{N_\parallel-1},\quad
 E D_j=-\log p_l,\quad
 \operatorname{Var}(D_j)\le8,\quad
 E D_j^2\le2 a_0^{-3} e^{-a_0(l-1)}.                              \tag{9}
$$
For a geometric first hit with failure probability $q$, summing the tails gives mean $\sum_{k\ge1}q^k/k=-\log(1-q)$ for its harmonic sum. In its second moment the cross terms $2\sum q^k H_{k-1}/k$ equal the mean squared by differentiation, leaving variance $\sum q^k/k^2\le2$. Use the triangle inequality on standard deviations. For the last bound in (9), a discrepancy before or at the first success of either test has probability at most $(1-a_0)^{l-1}/a_0$ by summing over trials. The remaining waiting time then has second moment at most $2/a_0^2$ and bounds the harmonic difference.

Choose $J$ minimal nonnegative with $a_0 2^Jv\ge4(1+|\log a_0|)$. Sum independent $2^{-j-1}D_j$ through $j<J$. Add one independent tail term $2^{-J-r-1}D_{J+r}/q_r$ with $r\ge0$ drawn with probability $q_r=2^{-r^2}-2^{-(r+1)^2}$. This is unbiased by (8)–(9). The head variance is at most $8/3$, the tail second moment at most
$$
 \sum_{r\ge0}2^{r^2-2r}\exp(-4\cdot2^r)<1 ,
$$
since $q_r\ge2^{-r^2-1}$ and $r^2\log2\le2\cdot2^r$. Thus $\lceil4/(\eta\varepsilon^2)\rceil$ independent replications suffice for additive error $\varepsilon$ with failure at most $\eta$ at one period. Split the failure budget for the two periods.

**Work.** In ideal exact Haar and real operations put $b=1+\beta s^3$. Draw an open path by bisecting in time, generating both children independently, drawing the missing temporal links and accepting their crossing. Regenerate both children upon rejection. Each binary join and the single-row spatial rejection has mean attempt count at most $\lambda^{-1}$. Summing over the tree of depth $\lceil\log_2 l\rceil$ gives $O(s^3 l)\lambda^{-1-\lceil\log_2 l\rceil}$ mean work per path. The paired test takes at most $2/a_0$ trials in mean. At every restart the event of needing that trial depends only on previous ones, so multiplication of this bound by the mean cost per trial is valid. Since $2^J v\le(v+1)e^{Cb}$ and $\sum_r 2^{-r^2+Cb r}\le e^{C'b^2}$, the entire expected work per replication is at most
$$
                      C s^3 \exp[C b(b+\log(v+1))] .                \tag{10}
$$
This prices new copies even at the random last period. The bound gives neither a useful continuum running time nor finite bit complexity. Uniform variance does not bound the mean $G(v)$.

### Why the mark estimate alone is too weak

On the **two ordinary length-$2v$ circles** attach the same marks to all internal crossings. The common-mark event has equal unnormalized parallel and crossed mass by the involution. Consequently
$$
 G(v)\le-\log p_{2v}\le
 -\log \Pr_{\parallel}(\text{common internal mark})
 \le -\log[1-(1-a_0)^{2v-1}].                                     \tag{11}
$$
This is an actual Wilson upper, with a severe volume price. For every centered finite-torus vector, after any wait for which it is nonzero, the norm ratio over $k$ more steps is at most $\min\{1,[(1-a_0)^{2v-1}/(1-(1-a_0)^{2v-1})]^{k/(2v)}\}$ since one excited eigenvalue to the power $2v$ is at most $e^{G(v)}-1$. Sending $v\to\infty$ first gives $(1-a_0)^k$. It has no uniform volume content.

In fact these particular marks cannot prove the desired heat upper by the middle expression of (11). In a thermal path, condition on the spatial rows. For each crossing the normalizer of its temporal links is at least $e^{-3\beta s^3}$ by Jensen, since the mean of each mixed half trace under independent Haar vertex links is zero for $s\ge4$. Thus the conditional mark probability is at most $e^{-3\beta s^3}$. A union bound on the two independent paths gives
$$
 -\log \Pr_{\parallel}(\text{common internal mark})
           \ \ge\ 6\beta s^3-\log(2v-1).
$$
The cancellation making the tail sampler finite is insufficient at the periods in (2).

## 7. Source use and decision

The starting point is [the saved code analysis](reading-openai.md), in particular its separation of unchanged tensor prices from the physical probabilities of interface labels. I used [TT60 §§1–3](tensor60.md) and [TT61 §§1,5](tensor61.md) for the constraints on whole-history sampling and fixed-volume normalization. In particular the latter's upper on log heat is extensive in $s^3$. The earlier local projections and cubatures supply no bound on the two costs in (5).

I reopened these proof passages in the original OpenAI LaTeX at [d8a83e95](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints). They guided the choices of simultaneous tests, margins and independent variables. All Wilson inequalities here use the named local inputs or direct proofs.

* [Euclidean geometry, curvature.tex 89–194](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L89-L194). For a normed plane with all finite subsets of an open set realizable up to scale, the proof chooses both auxiliary center pairs in one realization. A strict dual parallelogram violation would save a linear amount on **both** factorizations after fixing the displacement before the tensor power. Our two errors must use the same polynomial. Separate continuations would give no bound at the overlap.
* [Arithmetic tensor geometry 2466–2580](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2466-L2580). Given a modular flat, dyadic precision $4E$ in both senses on $E$ opposite binary wires, and $\log(B+1)=o(E)$ for the denominator exponent $B$, the common origin kills the geometric excess. Keeping the three-term entropy until division by the productive share changes a potentially linear denominator loss to logarithmic. In (7) only the current residual log growth is paid at the next side, avoiding a repeated full expansion loss.
* [Adelic comparison 14603–14718](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14603-L14718). With the preceding swap rectangle, eliminating the unknown comparison point twice leaves an error containing $J^2a^2/(H-1)$ from the second external copy, hence $H=J^3$ after the macroscopic limit. The ideal displacement argument uses bounded kernel of a full-rank integral map before reading upper digits. Here the last strip width must diverge while its ratio to height still absorbs $\log(L+2)$.
* [Simultaneous comparison 10413–10548](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L10413-L10548). In the ordered separated intervals of the radial-width remark the extremal share ratios have derivatives bounded away from zero. Bounded angular density then makes the loss quadratic under a small narrowing. In the following varying-input argument a triangular translation is reversible with floor taps retained, before decoupling and paying the output-mask difference. In (4) entire block histories remain intact, with the loss from omitted blocks charged first.
* [Dedekind application 7451–7588](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7451-L7588). Divisibility allows a common circuit template within each of three index ranges, with fresh independent copies, inherited precision and a separate width charge. The initial two blocks are suppressed in the final carry by geometric distance from the end, the final block by its narrower width. In (7) normalized losses sum across scales, and in (9) independent trials are essential despite the coupling within each trial. No Wilson height, field descent, modular precision or zeta-function assertion is assumed or obtained.

For the harmonic statistic compare Bas van Opheusden, Luigi Acerbi and Wei Ji Ma, [inverse binomial sampling, Eq. (15)](https://doi.org/10.1371/journal.pcbi.1008483). For randomizing one remaining level compare Chang-han Rhee and Peter W. Glynn's method in Michael B. Giles, [§2.2, pp. 9–10](https://people.maths.ox.ac.uk/gilesm/files/acta15.pdf#page=9). Their sampling identities are derived directly above. The time bisection is the long-interval variant of [SC56 §2](cost56.md). Default-branch and open PR searches included “Wilson analytic prefix”, “Wilson subcubic”, “Wilson diagonal reflection prediction”, “Wilson regeneration estimator” and “Wilson unbiased log heat”. The broad diagonal query returned #10129, #10131 and #10172 on other consolidations or recovery. Literature searches included diagonal reflection positivity, entropy and mass gap, and the two sampling methods. No matching Wilson estimate was identified in these searches. No priority claim.

**Decision.** Keep the direct raw projection and the separate longer period in (5). Seek a bound on dependence of whole transverse blocks or on $G(v_D)$, together with the short-period information upper. Drop the constant refresh lower in (11) for this purpose. Revisit it with long integrated crossings only if their joint overlap beats the required power. Neither the last crossing nor nontrivial Yang–Mills matching is established.

**Replay.** Run [tensor62.py](tensor62.py) with Python 3. [Output](TENSOR62.txt) includes exact rational block projections, geometric margin recursion and all pairs of two-state paths through length five, checked against direct traces. Copying the closure outcome unconditionally fails. Entropies, harmonic series, tail estimates and massive, massless and hidden-level diagnostics use floating point. These comparisons do not simulate a Wilson continuum limit.
