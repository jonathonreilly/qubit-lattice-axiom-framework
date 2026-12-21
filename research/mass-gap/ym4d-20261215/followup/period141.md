# JP141. A signed Wilson triple bound with no distinguished row

21 December 2026 UTC. Working proof on pure isotropic four-dimensional Wilson SU(2), probability Haar and action $\beta(1-\operatorname{ReTr}U_p/2)$ per face, $0<\beta<\infty$. Use a periodic spatial rectangle of $V$ sites with sides at least four. The transfer $R$ includes both spatial halves, the temporal links and vertex projection, divided by this box's ordinary Perron value. Take $P=I$ or the spatial eight-sign average. For $M=3s$, $s$ even positive, put
$$
 K=PR^s,\qquad Z=\operatorname{Tr}K^3,\qquad g=\log Z.
$$
The continuous positive symmetric kernel $K$ has norm one and preserves the positive unit Perron vector $\phi$. Use an independent uniform sign **prior** in each of the three gaps before weighting the entire path and normalizing. The three rows have density $p^\circ(x,y,z)=K(x,y)K(y,z)K(z,x)/Z$ against product Haar.

Partition each spatial link into finitely many positive Haar cells of chord diameter at most $\delta\le1/2$. Use the same product partition at all three cuts, and denote the resulting probability table by $p$. There is no marking or conditioning on success. For a cyclically invariant trial law $Q$ on the row triples define
$$
 J(Q)=I_Q(X;Y)-I_Q(X;Y\mid Z')=3H_Q(X)-3H_Q(X,Y)+H_Q(X,Y,Z'),
 \qquad C(p)=\min_Q\{D(Q\Vert p)+J(Q)\}.
$$
Here $Z'$ is the third row, logs are natural, and $D$ is relative entropy. Write $u=\beta V\delta^2$. If $\beta\delta^2\le1$, then
$$
                   C(p)-243u\ \le\ g\ \le\ C(p)+36u .                 \tag{1}
$$
In particular **any** trial $Q$ with
$$
 -E_Q\log p(X,Y,Z')-3H_Q(Y\mid X)+36u\le \log(626/625)               \tag{2}
$$
proves the ordinary [OC140](ordinary140.md) input for $P=I$ on $(2M)^3$, $M\ge64$. Both entropic terms use the same unlike rows. The second is subtracted in full. A strict margin in the trace implies a certificate by taking the mesh small. The signed estimate at the actual crossing is open.

## 1. Why this sum addresses the row inequality

For [TC140](triple140.md) let $u_{abc}=L_{ab}L_{bc}L_{ca}/Z$, $U=\sum u_{abc}$, $p'=u/U$, and $F=\rho(L)^3/Z$. For any cyclic law $Q$, a positive right eigenvector $v$ of $L$ gives
$$
 D(Q\Vert p')+J(Q)-\log U
 =-\log F+3 E_{Q_X}D\left(Q_{Y|X}\,\bigg\Vert\,\frac{L_{XY}v_Y}{\rho(L)v_X}\right).
                                                                    \tag{3}
$$
Expand the entropy and cancel the two log eigenvector terms by cyclicity. Thus summing the signed terms first gives a sufficient certificate for the Perron inequality there, even with nonsymmetric marks. Keeping $U$ is essential. Equation (3) does not say the constant trial vector works on every row.

For the full continuous law replace $p'$ by $p^\circ$, $U$ by one, $L$ by $K$, $v$ by $\phi$, and $-\log F$ by $g$. The minimum equals $g$ exactly. Indeed draw a middle row $w$ with density $\phi^2$ and then three conditionally independent rows with density
$$
              (PR^{s/2})(w,x)\phi(x)/\phi(w).
$$
Every pair has density $\phi(x)K(x,y)\phi(y)$ by self-adjointness and $P^2=P$. This trial $Q^\circ$ makes the final divergence vanish. All densities used here are bounded above and away from zero at fixed box and coupling. Three draws given one middle row are different from one draw repeated three times.

## 2. The upper on the actual heat

For a positive symmetric matrix $B$ satisfying $B_{ab}B_{bc}B_{ca}\ge p_{abc}$, the same cancellation gives $C(p)\ge-3\log\|B\|$. Use
$$
            B_{ab}= Z^{-1/3}\left(\int_{a\times b}K^2\right)^{1/2}.
$$
This is admissible by the trace bound for a product of three Hilbert–Schmidt blocks. The next estimate controls the norm **relatively**, including arbitrary concentration of its testing vectors.

For one link cell $A$ let $E_A$ be normalized Haar in it. Let $S$ move $x$ to $x\cos r+\xi\sin r$, with $\xi$ uniform on the unit two-sphere orthogonal to $x\in S^3$ and $\sin r=\sqrt3\,\delta/2$, $0<r<\pi/2$. For $f(x)=\exp(h\cdot x)$,
$$
          \sqrt{E_A f^2}\ \le\ e^{(2/3)|h|\delta^2} E_A S f.           \tag{4}
$$
Indeed put $t=\min_{x\in\bar A}|h-(h\cdot x)x|$. At a minimizing point, projecting differences onto its radius costs at most $\delta^2/2$, so the log range is at most $\delta t+|h|\delta^2/2$. For $a\le f\le b$ the inequality $E_A f^2\le(a+b)E_A f-ab$ gives a ratio of root mean square to mean at most $(a+b)/(2\sqrt{ab})$. Thus the ratio here is at most $e^{|h|\delta^2/4}\cosh(\delta t/2)$. Meanwhile
$$
 S f(x)\ge f(x)e^{-(1-\cos r)|h|}\cosh(\delta t/2)
$$
by symmetry and Jensen for $\cosh(\sqrt y)$, since $E(h\cdot\xi)^2\ge t^2/3$. Now $1-\cos r\le(2/5)\delta^2$, which proves (4).

At fixed other variables an endpoint link of $K$ occurs in four half-spatial and one full temporal plaquette. Its dependence is a positive mixture of these exponentials with $|h|\le3\beta$, also under the sign average. Minkowski extends (4) to the mixture. Apply to one variable at a time in the product cell, taking the remaining second norm after each application. The integrated expression is still a positive mixture in the next variable. With $S_*$ the product displacement over one row and $e_a=1_a/\sqrt{|a|}$ for cell Haar mass $|a|$, the $6V$ applications give
$$
          B_{ab}\le Z^{-1/3}e^{12u}\langle e_a,S_* K S_* e_b\rangle .
$$
The displacement preserves Haar and is self-adjoint by rotation symmetry. The compression has norm at most one. Entrywise nonnegativity proves $g\le C(p)+36u$. This also gives the two-cut version $0\le g+2\log\|(\sqrt{p^{(2)}_{ab}})\|\le24u$ for the antipodal table at even period, since the unscaled block norms then dominate the full kernel's norm by blockwise Cauchy. Compare the ordinary [AM117i](amplitude117i.md), which also handles coding and erased sites. Here no moment or tilted-transfer bound is used.

## 3. The converse with no cell mass lower

Use the cell image of $Q^\circ$. Its divergence can only decrease. Coarsening one coordinate $X$ to $\bar X$ increases the symmetric three-variable interaction information by
$$
 I(Y;Z'\mid X)-I(Y;Z'\mid\bar X)
 =I(Y;X\mid Z',\bar X)-I(Y;X\mid\bar X)
 \le I(Y,Z';X\mid\bar X).
$$
Use the symmetric definition by alternating entropies for intermediate mixed records. The right side is at most the expected divergence of $X$ given the other rows and its cell from uniform in that cell. Conditioning on all other rows before any coarsening only increases this last bound.

For a one-link density $f\propto e^{h\cdot x}$ against Haar, denote by $\bar f$ its cell averages. Sample $x$ with density $f$ and $y$ uniformly in its cell. Jensen, exchange of the two Haar coordinates in a cell, and $2|a-b|\le(a+b)|\log(a/b)|$ give
$$
 D(f\Vert\bar f)\le E\,h\cdot(x-y)\le\tfrac12 E(h\cdot(x-y))^2
          \le 3|h|\delta^2+|h|^2\delta^4/4 .
$$
The last step splits the difference into tangent and radial parts and uses $E|h-(h\cdot x)x|^2=3E(h\cdot x)$ by integration by parts on the unit three-sphere. Under $Q^\circ$ a leaf link, conditional on all other leaf links, has a mixture of these densities with $|h|\le6\beta$. Its own half-arc and $\phi=K\phi$ each cost at most $3\beta$. Convexity gives a bound $27\beta\delta^2$ per link. By the entropy chain rule one may reveal all other links exactly for each upper bound, since this only reduces conditional entropy and leaves the uniform-cell reference term unchanged. Sum over $9V$ links to obtain (1).

## 4. Table cost and a sharp adverse family

For a positive symmetric array $p$ put $\Lambda(p)=\min_B\|B\|$ under the product constraints in §2, $B$ symmetric positive entrywise. In fact $\Lambda(p)=e^{-C(p)/3}$ for probability tables. To see equality minimize $3\log\rho(B)$ in $x_{ab}=\log B_{ab}$ under the linear constraints. A bounded objective bounds entries above and the constraints then bound all entries below. At a minimum its derivative in a symmetric direction $h$ is $3\sum\pi_{ab}h_{ab}$ with $\pi_{ab}=v_aB_{ab}v_b/\rho(B)$ for the positive unit Perron vector. This derivative is a nonnegative combination of the active constraint normals, since separation otherwise gives a feasible descent direction. The multipliers sum to one by testing the constant direction. Symmetrize them in the three indices. They form a trial law supported on equality with pair marginal $\pi$, giving equality in the entropy bound. Equivalently the trial problem minimizes a linear term minus three conditional entropies over a finite polytope.

Take $N$ row cells, $0<r<1$, $t=r^3/(2N^3)$. With at least
$$
              6N^3 r^{-4}\log(2N^3/\xi)
$$
independent circles the symmetrized histogram $\hat p$ satisfies $|\hat p-p|\le rp+t$ simultaneously except with probability $\xi$, by the binomial Bernstein bound and a union bound. Indeed the exponent for one cell is at least the draw count times $3rt/8$. For the unnormalized positive array $\tilde p=\hat p+t$,
$$
 (1-r)^{1/3}\Lambda(p)\le \Lambda(\tilde p)
      \le (1+r)^{1/3}\Lambda(p)+r .
$$
For the upper add $(2t)^{1/3}$ to every entry of $(1+r)^{1/3} B$. No inverse rare-anchor probability enters. A maximal separated net gives $N\le(C/\delta)^{9V}$. This cost can greatly exceed [CL140](collision140m.md). Each exact whole-circle draw by Haar rejection costs at most $e^{12\beta MV}$ proposals in expectation. A symmetrized triple is one observation. Sampling error is distinct from the analytic bound and from solving the optimization.

For a finite comparison set $K=r I+(1-r)vv^\top$ with $0<r<1$, $v$ a positive unit vector tending to the first basis vector in dimension $d+1$. The centered modes all survive normalized previous waits. The identity in §1 gives $C(p^\circ)=\log(1+dr^3)$ exactly on the full states, since the square root has the same positive form. But the unoptimized $J(p^\circ)$ tends to
$$
 \log(1+z)+\frac{z}{1+z}\log(d/z),\qquad z=dr^3 .
$$
Indeed the limiting law is diagonal with weights proportional to $1,r^3,\ldots,r^3$. Even at fixed $z=1/1250$, passing the ordinary heat test, this trial cost is unbounded. Conversely a single additional neutral level with $ME\to0$ defeats (2) regardless of stationary mass, as does $E\le4\pi/(2M)$ since $e^{-2\pi}>1/625$. A charged tensor factor with the uniform eight-letter projector plus $r$ times its orthogonal complement adds seven slow modes in the ordinary test and none after projection. Reusing the same leaf three times gives a diagonal law even for an independent kernel and invalidates the trial-pair identity.

## 5. A trial built from the measured period

There is a specific **finite** trial $Q$ with no optimization or Perron-vector input. Put $h=Z-1$, $H=PR^{s/2}$, $b_0(x)=\sqrt{K^3(x,x)/Z}$, $b=K^3 b_0/\|K^3 b_0\|_2$ and $B_*=\langle b,Kb\rangle$. Use the cell image of three independent leaves given a middle row $w$, with center and leaf densities respectively
$$
         (Hb)(w)^2/B_*,\qquad H(w,x)b(x)/(Hb)(w).
$$
Then the signed cost $U=D(Q\Vert p)+J(Q)+36u$ satisfies
$$
             g\le C(p)+36u\le U\le g+3\log(1+h^3)+279u .             \tag{5}
$$
This is a bound for the Wilson law at every allowed coupling and volume. The one-row marginal supplies $b_0$. Even the kernel of $PR^{M/2}/\sqrt Z$ is the pointwise root of the continuous antipodal density at this same period. Its operator square is proportional to $K^3$ and its positive operator cube root is proportional to $H$. These identities precede any partition into cells.

Indeed the continuous trial pair is $b(x)K(x,y)b(y)/B_*$ with marginal $q=b(Kb)/B_*$. In (3) the conditional divergence now equals
$$
        E_q\log(b/(Kb))=-\log B_*-D(q\Vert b^2)\le-\log B_* .
$$
The pointwise diagonal satisfies $K^3(x,x)\ge\phi(x)^2$ by factoring through the half-circle. Therefore the squared overlap of $b_0$ with $\phi$ is at least $1/Z$. The centered-to-Perron squared norm ratio is at most $h$ initially, and at most $h^3$ after $K^3$ since the centered norm of $K^3$ is at most $h$. Thus $B_*\ge1/(1+h^3)$ by positivity. The proof of §3 applies to this trial too, since $b$ has the same endpoint mixture bound as $\phi$. By contrast inserting the actual circle law directly as a trial fails uniformly by §4.

**Cost of the conditional draws.** Use raw kernels in place of $H,K$ and omit all normalizing constants from $b_0,b$. Write $L=12\beta MV$. A raw arc at prescribed ends gives a coin by filling Haar interiors, temporal links and independent prior signs and accepting with its half-weighted Wilson action. For the raw diagonal $d(x)$ of the period, $e^{-L}\le d(x)\le1$. A $\sqrt d$ coin uses fresh $d$ coins until the first success or a random cap $k$ with probabilities given by the coefficients of $1-\sqrt{1-t}$. Return one on success. The generating function gives probability $\sqrt d$ and expected input count $1/\sqrt d$, by summing the geometric tail up to the cap. See Luis Mendo, [Algorithm 1 and Theorems 1–2](https://arxiv.org/pdf/1612.08923#page=4).

A raw $b$ coin integrates a uniform endpoint against a full-period arc and this root coin. Similarly $Hb$ uses one extra half-arc of length $M/6$. Each of these latter two products costs at most $2+e^{L/2}$ arc proposals in expectation. Propose centers by Haar and accept with **two independent** $Hb$ coins. For each leaf propose by Haar with the center held fixed and accept with the $H(w,x)b(x)$ coin, repeating with fresh variables until accepted. As raw $Hb\ge e^{-5L/3}$, the total expected arc proposals per triple are at most $(2+e^{L/2})(2e^{10L/3}+3e^{5L/3})$. These idealized draws give the finite trial, without additional torus sizes. Estimating its objective also needs the two tables. For example at TV error $d_0\le1/2$ in $Q$ and relative error $r_0<1$ in $p$, the objective error is at most
$$
 -\log(1-r_0)+d_0\log(1/\min p)+6H_2(d_0)+9d_0\log N ,
$$
by coupling each marginal on its common mass, with $H_2$ binary entropy. This direct trial evaluation can be much more expensive than the smoothed dual test of §4.

## 6. Decision and sources

Use $6\mid M$, $M\ge1024$, on $M\times(2M)^3$ at the [AP138](application138.md) first finite crossing, $M/m\to T_*>0$ fixed. In the projected version use [the two-orientation estimate](orientation141.md) with $x$ the ratio of long-time to short-time projected raw sums on this geometry, and $r=x Z^2/\operatorname{Tr}PR^{2M}-1$. The sufficient target is
$$
                   2[C(p)+36u]+\log x\le\log(1+1/316).                \tag{6}
$$
The left side is at least $\log(1+r)$. More precisely that estimate gives $r\ge h$, and $\operatorname{Tr}PR^{2M}\le1+h^2$, so
$$
 0\le 2U+\log x-\log(1+r)
       \le \log(1+r^2)+6\log(1+r^3)+558u.
$$
Even the explicit trial therefore certifies (6) if $r\le1/318$ and $u\le10^{-8}$. The orientation weights are mixed **before** normalizing. The zero-deleted massless scalar's 21 even two-boson levels of energy at most $4\pi/(2M)$ collectively defeat (6). A single such upper alone no longer suffices. A single neutral level with $ME\to0$ still defeats it.

On the respective propagation, motion, coupling and matching inputs of OC140 or the two-orientation argument, taking space first and then the strictly buffered completion would give a centered norm ratio at most $e^{-cT}$ after every prior wait, $c=1/(5T_*)$ or $1/(100T_*)$ respectively. No actual crossing bound, interacting identification or totality on a larger space is proved. Equation (5) prices the constructive replacement of the optimizer. The remaining obstacle is the absolute signed cost on these laws. Seek a small positive upper on $2U+\log x$ at long fixed physical time. A vanishing upper at every such time conflicts with the motion lower in the two-orientation argument.

[Exact controls](period141.py) check the finite entropy identities, rare and charged levels, the cost of the trial, the scalar inequalities and perturbation. Same-family working evidence. Targeted main and open-PR searches on Wilson co-information, Bethe entropy and Perron triples gave no additional input. Compare Martin Wainwright and Michael Jordan, [§4.1, (4.15)](https://people.eecs.berkeley.edu/~jordan/sail/readings/wainwright-jordan-fnt.pdf#page=89), for the pairwise entropy expression, and Morris Newman, [equation (1)](https://nvlpubs.nist.gov/nistpubs/jres/64B/jresv64Bn1p33_A1b.pdf#page=1), for Kantorovich's inequality. The exact triple extension and the Wilson displacement estimate are proved above.

Following the [separate source record](reading-alpoge.md), Levent Alpöge's [November account with Claude](https://alpo.ge/remark.pdf), p. 1, p. 3 n. 4 and p. 4 items 8–10, 12 and 14–16, distinguishes square-root length chains of theta lifts gaining multiplicity, per-lift costs, divisibility and additional averaging over a common Bessel period. In the [November preservation copy][nov], Formalism/ThetaLiftIndependence/Statement.lean 232–276 and ThetaOrbitSums/ChainScalar.lean 10–29 require the adjoint to stay in the indicated spaces and dimension matching for determinant products. In Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs, SeeSawDoubleStepLinearRelationsPeriods.lean 82–149 retains both constants and rapid-decay inputs. Following its dependency, SeeSawPeriodsLinearRelationsDoubleStep.lean 106–150 takes a common subgroup intersection and finite support union before the weighted cancellation. On the Wilson side §2 uses the same Haar displacement on every occurrence of a link cell. Multiplicity is charged in the $6V$ incidences and the $9V$ conditional errors, with no arithmetic divisibility input.

Separately the December Alpöge–Anonymous–Claude distribution is identified by Andrew Sutherland's [source inventory](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). In the [December mirror][dec], M56340.lean 17–30 and 284–328 keeps five inputs to the square-scale comparison and sums singleton bounds with nonnegative shares. M71675.lean 18–48 requires both metric and weighted estimates. M12591.lean 290–332 assembles the common approximant with the distinct conditions $60Ne_0\le e$, $N\epsilon_0+e/2\le e$ and a weighted pointwise sum at most one. The two errors in (1) and §4 here likewise require separate control. Selected mirror files were inspected, without archive byte comparison, reconstruction or Lean replay. Neither release nor the distinct OpenAI tensor work is a mathematical premise.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P
