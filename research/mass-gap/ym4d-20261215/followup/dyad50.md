# DY50. Finite binary tests and information inside Wilson cells

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-adaptive50. Same-family working argument after the adaptive experiment and binary-splitting suggestion of gap-20261215-outside50. [Source revision](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/30b6062650992d696f5c4d63552b5c869efcb2d1) · [handoff](sources49.md) · [EX50](ext50.md). No empirical input or independent verification.

On the actual projected circle the entire information **inside** any partition into small orbit cells costs a multiple of the one-step heat drop. This includes a logarithmically growing total radius. A single random bit position along a finite balanced path then suffices for a scalar experiment. The missing bound concerns separation of two last readings after the same history.

## 1. An upper inside small cells

Use isotropic four-dimensional pure Wilson SU(2), half trace and probability Haar, stationary time first on an even periodic spatial side $n\ge4$, $N=3n^3$ links, $\beta\ge2$. Keep the raw stationary Perron transition $P_0$, stationary law $\pi$, consecutive pair $q$, and $R$ restricted to gauge invariance, flat neutrality and **exact** zero spatial momentum, extended by zero. At odd $j=2s+1\ge3$ use $B_j=\operatorname{Tr}R^j$, $h=\log B_j$, $\Delta=\log(B_{j-1}/B_j)$. As in [NE49](noise49.md) use $V=(X,X')$, $f_y(x)=R^s(x,y)$ in stationary coordinates,
$$
 dQ=f_y(X)f_y(X')\,dq\,d\pi(y)/B_j,\qquad
 W=\sqrt\beta (X+X')+G
$$
with fresh standard Gaussian noise. Put $\nu=q_W$, $g_w(y)=E_q[f_y(X)\mid W=w]$. We use [TS48 §1](tensor48.md) on this quotient. In particular
$$
 Q_{W,Y}=g_w(y)^2\nu(dw)\pi(dy)/B_j,\quad
 I_Q(W;Y)\ge h,\quad I_Q(V;Y\mid W)\le2\Delta .
$$
Here $\int g_w(y)g_w(z)\nu(dw)=R^j(y,z)$ by conditional iid under $q$ and $R^sP_0R^s=R^j$. Consequently
$$
 \int \nu(dw)\pi(dy)P_0(y,du)\,[g_w(y)-g_w(u)]^2
       =2(B_j-B_{j+1})\le2B_j\Delta.                              \tag{1}
$$
The inequality follows from positivity of the spectrum, log convexity and $1-e^{-x}\le x$.

Use a measurable gauge representative $\bar y$, for instance set a fixed rooted spanning tree to identity by successively choosing vertex gauges away from the root. For a finite partition $A=A(Y)$ assume within each cell
$$
            \beta\sum_e |\bar y_e-\bar z_e|\le D
$$
in quaternion norm. Then for an absolute constant $C$,
$$
 \boxed{\quad I_Q(V;Y\mid A)\le[2+C(1+D)e^{2D}]\Delta .\quad}      \tag{2}
$$
The same estimate applies to the sum over any subcollection of cells, imposing the diameter bound there alone. Weights are the actual $Q_Y$ masses.

Indeed $P_0(y,du)$ has density proportional to $h_0(u)e^{\beta y\cdot u}$ against Haar with $h_0$ the one-end factor of [DR49](drift49.md). Thus two representative rows in a cell have ratios in $[e^{-2D},e^{2D}]$, including row normalization. The same holds for $g_w(y)/g_w(z)$ because $g_w$ is invariant and is $P_0$ applied to a nonnegative function. For $s=1$ this function is the symmetry projection of the conditional density of $X$ given $w$ relative to $\pi$. Further steps apply $P_0$ again.

Write $\pi_a$ for the conditional stationary measure of one cell. Bound the conditional information of $W,Y$ there using $\pi_a$ as a trial predictor of $Y$. After multiplying by its $Q$ mass, this costs at most
$$
 \frac{\pi(a)}{B_j}\int \operatorname{Ent}_{\pi_a}(g_w^2)\,d\nu(w),
 \qquad \operatorname{Ent}_\rho(b)=E_\rho[b\log(b/E_\rho b)] .
$$
For $g>0$ with log oscillation at most $2D$ this entropy is bounded by $C(1+D)\operatorname{Var}_\rho g$. In the expression $E[b\log(b/t)-b+t]$ minimized at $t=Eb$, take $t=(Eg)^2$. For $x=g/Eg\le2$, the ratio $(x^2\log x^2-x^2+1)/(x-1)^2$ is bounded by continuity, and above two it is at most $8\log x$.

In a cell choose a fixed representative row $P_0(\bar z,du)$. Using the independent trial constant $g_w(u)$ in the variance and then changing the row gives
$$
 \operatorname{Var}_{\pi_a}g_w
 \le e^{2D}\int \pi_a(dy)P_0(\bar y,du)\,[g_w(y)-g_w(u)]^2 .
$$
Gauge covariance and invariance of $g_w$ allow $\bar y$ to be replaced by $y$ here. Summing uses (1), with no factor for the number of cells. The remaining $I(V;Y\mid W,A)$ costs at most $2\Delta$ by the chain rule, since $A$ is a function of $Y$. This proves (2). In particular $D=(\log m)/4$ costs $O(\sqrt m(1+\log m))\Delta$ for $m\ge2$. Beyond the $n^3-1$ tree links one may omit arbitrary further links at a cost of two units of $D/\beta$ each in diameter. Nothing here identifies a gauge-fixed edge with a local physical observable.

## 2. One path of bounded scores

Use $1\le D\le 1+(\log m)/4$. On the gauge-fixed slice, omit at most $\lfloor D/(4\beta)\rfloor$ additional non-tree links. Divide the four real coordinates of each remaining link into equal intervals of length at most $D/(4\beta N)$, using the smallest such subdivision. This gives at most $K=(1+\lceil8\beta N/D\rceil)^{4N}$ grid cells. They obey the preceding diameter test. Order the nonempty cells and allocate consecutive intervals of their $Q_Y$ masses on $[0,1]$. Within each, order by the first real coordinate of a raw link and use its conditional distribution function. This gives a uniform variable as $Q_Y$ is absolutely continuous with respect to product Haar and the coordinate has no atom, including after restriction to a positive-mass cell.

Let $A$ now be the first $d$ binary digits, choosing
$$
               2^d\ge 100 K (1+4\beta N)e^{2j}
$$
with the least such $d$. At most $K$ bins straddle grid boundaries. Their contribution to $I(W;Y\mid A)$ is at most $8\beta N K 2^{-d}$, since all $g_w^2$ have global log oscillation at most $8\beta N$. On the other bins use (2). If $0<h\le e^{-2j}$, each excited eigenvalue $r$ obeys $r^j\le e^h-1\le2e^{-2j}$, so $r\le1/2$ and $\Delta\ge\log(2-e^{-h})\ge h/3$. For $h> e^{-2j}$ the straddler cost is at most $h/50$. The case $h=0$ is immediate. Thus in all cases
$$
               h\le C I_Q(V;A)+C(1+D)e^{2D}\Delta .                \tag{3}
$$
Here $d=O(N\log(2+\beta N)+j)$, of order at most $O(N\log(2+\beta Nm))$ through the periods of NE49. There is no additive floor at tiny heat.

At a prefix $a$ of length $i<d$ put $p_a=2^{-i}$, $P_a=Q_{V\mid a}$ and $F_a(V)=Q(A_{i+1}=1\mid V,a)$. This lies in $[0,1]$ and has mean $1/2$. For a fixed channel $O=H_0^{1/2}(X+X')+G$ with independent noise, the exact chain rule gives
$$
 \begin{split}
 2\sum_a p_a\operatorname{Var}_{P_a} F_a
    &\le I_Q(V;A)\le4\sum_a p_a\operatorname{Var}_{P_a} F_a,\\
 2\sum_a p_a E_{P_a}\operatorname{Var}(F_a\mid O)
    &\le I_Q(V;A\mid O)\le I_Q(V;Y\mid O).
 \end{split}                                                       \tag{4}
$$
Indeed the Bernoulli divergence to parameter $u$ at parameter $t$ lies between $2(t-u)^2$ and $(t-u)^2/[u(1-u)]$ by the second derivative and $\log x\le x-1$. Initially $u=1/2$. After observing $O$, $u=E_{P_a}[F_a\mid O]$ need not be balanced. The parameter given $V,O,a$ is still $F_a(V)$. Replacing $F_a$ by the realized next bit would charge its irreducible conditional noise.

## 3. The missing separation estimate

Use $H_0=\beta I$ and [EX50 (1)–(4)](ext50.md) separately at each $P_a,F_a$, with preparatory loss at most $1/4$ of each variance. Equivalently choose a uniform index among the $d$ positions, draw its prefix with probability $p_a$, and run just that experiment. At the resulting history $\mathsf T$ draw **two independent** conditional completions $(V_1,Z_1),(V_2,Z_2)$ under that prefix, where $Z$ is the final scalar. Use any disjoint intervals selected from $\mathsf T,a$ with EX50 Hardy cost $\le C_0m$, including components of $\{\mu>c/\sqrt m\}$ for the conditional density $\mu$. Let $\mathcal E$ mean that no one selected interval contains both readings. Then
$$
 \boxed{\quad h\le C m\Delta+
       C d\,E\left[(F_a(V_1)-F_a(V_2))^2{\bf1}_{\mathcal E}\right].\quad}  \tag{5}
$$
For each history half the uncut pair expectation is $\operatorname{Var}(F_a\mid\mathsf T)$. Its part on the complement of $\mathcal E$ is
$$
 \sum_J\mu(J)^2\operatorname{Var}(F_a\mid\mathsf T,Z\in J)
 \le(1+4C_0m)E[\operatorname{Var}(F_a\mid\mathsf T,Z)\mid\mathsf T].
$$
This uses $\mu(J)^2\le\mu(J)$ before applying Hardy. Average, then use EX50 sufficiency at each fixed prefix, (4), $I_Q(V;Y\mid W)\le2\Delta$ and (3). In particular, if a fixed positive fraction of the uncut **weighted** pair expectation lies in common intervals, the term $C d$ times the expectation can be dropped with a changed constant on $m\Delta$. For the density components this tests only the minimum of $\mu$ between the two readings. The stronger unweighted sufficient condition $\Pr(\mathcal E)\le c h/d$ for sufficiently small fixed $c$ uses bounded scores. No uniform estimate on exponentially many prefixes is required.

On the [MC35](matching35.md) trajectory of NE49, $m$ dyadic, $n/m^2\to\infty$, $L=n/m$, polynomial $\beta_m$ common across boxes, $j_*/m\sim C_*\log L$, a positive fraction of odd steps satisfying the weighted criterion would give NE49 (6) without its additive term. A sufficiently large feasible $C_*$ is still needed. For the masks of EX50 (12) use the same tree independent of the mask. Condition on the mask before the preparations and average afterwards. The first term in (5) then becomes $C m(\Delta+m^{-2})$. Neither the scalar separation estimate nor a Wilson heat upper is established.

## 4. Controls and source boundaries

For independent copies, concatenate their bit strings and use the channel separately on each. Earlier copies and their conditioned prefixes are independent of the current copy. Both informations and the two sums in (4) add exactly. In EX50 remove other copies first using their own coordinate directions, always perpendicular to the current score covariance by independence. The final law for that score is unchanged. Duplicating one sample does not multiply its information. Using one common completion twice makes the square in (5) zero.

For the stationary normal pair of [DR49 §4](drift49.md) with correlation $r=e^{-E_0/m}$, $\beta=r/(1-r^2)$, use the actual odd circle without spatial projection. It is a scalar comparison. The covariance at lag $k$ is $(r^k+r^{j-k})/(1-r^j)$ for $0\le k\le j$, obtained by summing the translates of $r^{|k|}$, the inverse to the periodic quadratic precision from the product of transitions. Thus the unconditional variance of $W$ is
$$
              V_* =\frac{1+r}{1-r}\frac{1+r^j}{1-r^j}.
$$
Order $Y$ by its quantiles. Each prefix restricts it to an interval. The scalar density $\mu$ of $W$ on that prefix has $-(\log\mu)''\ge 1/V_*$ since $Y\mid W$ is Gaussian with affine mean and constant variance, and the probability of an interval is log concave in the mean. Indeed the second log derivative of that probability is the truncated variance divided by the original variance squared minus the reciprocal original variance. In standard units integration of $(x-\bar x)x\varphi(x)$ over the interval bounds the truncated variance by one, as both endpoint contributions after parts are nonpositive. Hence $0\le w=1+(\log\mu)''\le1$. At the mode $a$ both $\int_x^\infty\mu/\mu(x)$ and $\int_a^x\mu(x)/\mu(t)\,dt$ for $x>a$ are bounded by $\sqrt{\pi V_*/2}$ by the curvature bound. Reflect on the other side. The entire line costs at most $\pi V_*/2=O(m)$ at fixed $E_0>0$ and $j/m$ bounded below, uniformly over prefixes. At $E_0=2\pi/L$ and $j/m\asymp\log L$ even the first unconditioned scalar costs order $V_*\gg m$ by EX50 §5. Also $h=-\log(1-r^j)$ grows and $m\Delta=O(1/\log L)$ by the geometric spectrum, or by integrating the diagonal of the Gaussian transition at lag $j$. A sufficiently fine partition capturing $h$ cannot pass the weighted test in that example.

Default-branch file and open-PR searches for “Wilson dyadic posterior” and “mutual information binary tree” returned no matches. Method comparison with Yury Polyanskiy and Yihong Wu, [information measures, Chapter 2](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/pages/lecture-notes/), concerns the conditional information chain rule. The inequalities and orbit estimate above use the displayed elementary arguments. [Finite diagnostic](dyad50.py) · [output](DYAD50.txt). Run `python3 dyad50.py`. The diagnostic uses exact rational probabilities and variance sums on a four-state odd circle. Logarithms use uncertified floating point with absolute tolerance $10^{-12}$ for information identities. Wrong posterior centering and reused draws are separate controls. It supplies no Wilson estimate. The next task is to bound the between-interval part in (5) after the size reduction (2) on the very same projected circle. Matching, uniqueness and the mass gap remain open.
