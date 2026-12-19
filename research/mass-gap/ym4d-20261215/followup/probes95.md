# SP95. Sparse independent readings on one actual incident step at fixed coupling

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof, independent verification open.

Use the ordinary isotropic pure Wilson SU(2) torus at any fixed $0<\beta<\infty$, even spatial side $s\ge8$, period $n=4d$, $d\ge4$, probability Haar, log weight $\beta$ times the sum of plaquette half traces. Let $X=X_0$ be the spatial row at zero, $A$ the spatial row at one **with** the intervening temporal links, $R=(X_d,X_{-d})$ the distant label of [IC94](incident94.md). For each spatial link $e$ write $x_e$ for its quaternion and $y_e$ for its copy one step forward transported into the starting frame by the two temporal links, so the crossing half trace is $x_e\cdot y_e$. Put $V=s^3$.

Observe $X$ by independent unit-sphere heat on link $e$ at time $t_e\ge0$ with generator $\Delta$, obtaining $U$. One may also have $t_e=\infty$, meaning no reading. Adjoin the following independent probes $M$, including both masks. At each link reveal the exact $x_e$ with probability $p_e$, and independently the exact $y_e$ with probability $q_e$. Every decision is independent of the fields and all heat noises. For any $0<p_e,q_e<1$ satisfying
$$
             \frac{p_e}{1-p_e}\frac{q_e}{1-q_e}
                 \ \ge\ \beta^2 e^{24\beta}(1-e^{-4t_e}),           \tag{1}
$$
we have on the **actual** torus, with $G_j=\log\operatorname{Tr}(T/\|T\|)^j$,
$$
 \boxed{\quad I(X,A;R\mid U,M)
 \ \le\ G_{4d-1}-G_{4d}+2\,\frac{G_m-G_{4d}}{d-m},
                         \qquad 2\le m<d .\quad}                   \tag{2}
$$
In particular both probabilities may be $O_\beta(\sqrt t)$ on a whole row heated for a short fixed time $t$. If the reveal probability on $X$ is fixed in $(0,1)$ the other need only be $O_\beta(t)$. Already with **no** initial observation, both layers can tolerate a fixed positive independent fraction of omissions depending on the coupling. This is a two-row experiment, no long observed strip, no exact knowledge of the backward arm and no charge proportional to the number of probes on the right. The odds constants are sufficient bounds.

Take $m=\lfloor d/2\rfloor$. The right side divided by $V$ is $o(1/d)$ after space first then $d\to\infty$. Indeed the normalized $G_j$ have spatial limits by the pressure result used in [FP94 §1](profiles94.md), decreasing to the same possible residual. Also $G_{4d-1}-G_{4d}\le(G_{2d}-G_{4d})/(2d)$ by convexity of log trace. The bound is summable even after multiplying by $d$ over dyadic $d\ge4$ at fixed side, with sum at most a constant times $G_2$, by telescoping with bounded overlap. Thus with the actual, independent probes
$$
 \begin{split}
 0\le I(X,A;R)-I(U,M;R)&\le\text{right side of (2)},\\
 \left|I(X;R\mid U)-I(M;R\mid U)\right|
                                     &\le\text{right side of (2)}. \tag{3}
 \end{split}
$$
For the second line subtract $I(A;R\mid X,U)=I(A;R\mid X)$, bounded by IC94. This isolates the information **carried by** the probes. It does not set it to zero.

## 1. A separating observation of both sides

Take arbitrary $r_e>0$ and form
$$
       Z_e=\sqrt{r_e}\,x_e+(\beta/\sqrt{r_e})\,y_e+N_e
$$
with independent standard four-dimensional normals. The crossing factor times the conditional observation density is, up to a constant,
$$
 e^{\beta x_e\cdot y_e}
 e^{-|z_e-\sqrt{r_e}\,x_e-(\beta/\sqrt{r_e})\,y_e|^2/2}
 =
 e^{-|z_e|^2/2-(r_e+\beta^2/r_e)/2}
 e^{\sqrt{r_e}\,z_e\cdot x_e}
 e^{(\beta/\sqrt{r_e})\,z_e\cdot y_e}.
$$
This is the asymmetric version of the Gaussian crossing construction in [PH70 §1](phase70.md). For the one-step marginal on $X,A$, the remaining kernel is the return $P^{n-1}(X_1,X)$ with $P=T/\|T\|$, outside the crossing step with its half spatial weights. As in [AR92 §2](arc92.md) replace it by
$$
   u(X_1)u(X),\qquad u(x)=\sqrt{P^{n-1}(x,x)}.
$$
The product dominates the return by positive-operator Cauchy–Schwarz, and the replacement normalizer $\langle u,Pu\rangle$ is at most $e^{G_{n-1}}$. Attach $U,Z$ by the same channels on both sides. The replacement law has $X,A$ independent conditional on $U,Z$ by the displayed factorization, including all temporal links on the $A$ side. The divergence of the true law to this replacement is at most $G_{n-1}-G_n$ by the pointwise density ratio. Hence
$$
                      I(X;A\mid U,Z)\le G_{n-1}-G_n .
$$
Write $b_j=I(X_1;X_j\mid X)$ so that IC94 §2 gives $I(A;R\mid X)=b_d$ and $I(X;R\mid A)=b_{d+1}$. Adding $U,Z$ to the conditioning in either decreases that information since they are sampled from $X,A$ alone. By the conditional chain rule
$$
 I(X,A;R\mid U,Z)\le I(X;A\mid U,Z)
                     +I(A;R\mid X,U,Z)+I(X;R\mid A,U,Z).
$$
Use IC94 (1) for the last two terms. This proves (2) for $Z$ in place of $M$.

## 2. From an additive Gaussian to independent reveals

We give the single-coordinate comparison, keeping track of the prior because later substitutions change it. Use the log-Sobolev constant convention
$$
          \operatorname{Ent}_\mu(f^2)
                    \le 2L\int|\nabla f|^2\,d\mu .
$$
For a quaternion input $D$ with law of constant at most $L$, any label $B$ and an independent standard ambient normal $N$, one has
$$
           I(B;\sqrt h D+N)\le\frac{hL}{1+hL}\, I(B;D).           \tag{4}
$$
This is the upper bound in [Klartag and Ordentlich, Theorem 1.6 (34)](https://arxiv.org/pdf/2406.03427#page=8). The tangential gradient is bounded by the ambient one, so restriction of ambient tests gives the same upper bound for the ambient law. For completeness, after scaling the input, Gaussian convolution at variance $v$ has constant at most $hL+v$ by conditioning and Cauchy on the gradient of the conditional square root of a second moment. The Gaussian constant $v$ follows from the Euclidean heat entropy formula. The divergence of each convolved conditional law to the convolved marginal has derivative minus half its relative Fisher information in $v$. This follows by integration by parts on the two heat equations, justified on compact positive variance intervals by compact support of the input and Gaussian tails. The log-Sobolev inequality bounds the derivative above by minus that divergence divided by $hL+v$. Integrate to variance one, bounding the divergence at the initial positive variance by data processing, then let that variance decrease to zero and average over $B$. This proves (4) without a log-concavity premise.

For the unit three-sphere heat law at time $t$ from any point one may take $L=(1-e^{-4t})/2$, including $L=1/2$ at Haar. Indeed for $g>0$ with heat semigroup $H$,
$$
  H_t(g\log g)-H_t g\log H_t g
       =\int_0^t H_s\left(\frac{|\nabla H_{t-s}g|^2}{H_{t-s}g}\right)ds
       \le\frac{1-e^{-4t}}4 H_t(|\nabla g|^2/g).
$$
The gradient-to-density quotient at duration $u$ is bounded by $e^{-4u}H_u(|\nabla g|^2/g)$ by the Bochner identity. Applying $\partial_u-\Delta$ to the quotient for $h=H_u g$ gives $-2h(\|\nabla^2\log h\|^2+\operatorname{Ric}(\nabla\log h,\nabla\log h))$, with $\operatorname{Ric}=2$ times the metric. Take $g=f^2$ by positive approximation. The Euclidean version at generator $\Delta/2$ gives the Gaussian constant just used. Tilting any such law by a density of maximum-to-minimum ratio at most $C$ multiplies this upper bound by at most $C$. This follows by using the infimum over $a>0$ of the integral of the nonnegative function $g\log(g/a)-g+a$ for entropy and comparing the gradient integrals.

## 3. The conditional priors during substitution

Replace the single observation $Z$ first by two separate independent lists
$$
         D_e^x=\sqrt{2r_e}\,x_e+N_e^x,\qquad
         D_e^y=\sqrt{2}\beta\,y_e/\sqrt{r_e}+N_e^y.
$$
Their sum divided by $\sqrt2$ has the required conditional law. Thus this replacement can only increase information on $R$ given $U$. Replace one coordinate of the two lists at a time by an independent flagged reveal. Keep $U$ and all other entries of the current lists in the conditioning. These lists may mix previously revealed entries with Gaussian ones.

For an $x_e$ replacement its conditional input law is the sphere heat law at $t_e$ from the observed value tilted by a function of ratio at most $e^{12\beta}$. Indeed hold all raw links except $x_e$ fixed. Only six plaquettes depend on it, with oscillation at most $2\beta$ each. The other observations do not involve it, including the transported forward link. The heat kernel is symmetric. On conditioning down, mixtures of the normalized tilts still have the same pointwise ratio bound. At $t_e=0$ the input is already known. For a $y_e$ replacement the conditional law is a tilt of Haar with the same ratio bound. Freeze all links except the underlying forward spatial link. The two temporal links are then fixed rotations and other list entries do not use that spatial link. Integrating out shared temporal variables preserves the ratio bound as before.

Consequently (4) applies in these conditional laws with the two information fractions
$$
         \frac{a_e}{1+a_e},\quad\frac{b_e'}{1+b_e'},\qquad
   a_e=r_e e^{12\beta}(1-e^{-4t_e}),\quad
   b_e'=\beta^2 e^{12\beta}/r_e .
$$
A fresh independent reveal of a variable with probability $p$, including its flag, gives exactly $p$ times its conditional information. Choose $r_e$ so that the two fractions are at most $p_e,q_e$, possible by (1). The chain rule at each substitution gives $I(R;M\mid U)\ge I(R;Z\mid U)$. Subtract from $I(R;X,A\mid U)$ to conclude (2). At a known $x_e$ one can omit both probes entirely by omitting $Z_e$ from the separation calculation, since its crossing already depends only on the $A$ side given $U$.

This does not simulate a Wilson step from a noisy row. In particular [NS94](simulation94.md) is consistent with (2). The comparison uses information about the label under the actual law, and the two independent lists are charged at their conditional priors throughout. Nor is an arbitrary flag on a plaquette an independent erasure. The difference is detailed in the [prior §8](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round95.md).
