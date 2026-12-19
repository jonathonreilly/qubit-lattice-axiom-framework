# UP80. A common subspace for every exterior posterior

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument under [TS73 §§2–5](seam73.md), [EA73 §§1–3](amplitude73.md) and [two-slab][two] (708), (710), (721)–(722), (737). Independent verification pending. No framework premise.

## 1. Uniform approximation

Fix any finite $\beta>0$ and any translation-invariant four-dimensional pure SU(2) Wilson Gibbs law. Use a spatial cube $D$ of side $L\ge4$, $V=L^3$, $A=L^2$. Write $x$ for the tangential links based in $D$ on one plane and $b$ for all other links of that plane. Use the marginal $\pi(x)\,dx$ with probability Haar $dx$, exterior law $\mu(db)$ and conditional density $\pi_b(x)$ from [RI79 §2](collision79.md). Thus
$$
 f_x(b)=\sqrt{\pi_b(x)},\qquad u_x(b)=f_x(b)/\sqrt{\pi(x)}
$$
and $u_x^2$ is the density of the exterior given $x$ relative to $\mu$. Use the continuous versions in $x$. Write $P$ for the spatial torus transfer on $D$ divided by its Perron value, $G_m=\log\operatorname{Tr}P^m$, $a(m)=\lim_L G_m/V$ and $s_*=\lim_m a(m)$.

For any fixed $\kappa>0$ let $N_L(\kappa)$ be the smallest dimension of a subspace of $L^2(\mu)$ within distance $e^{-\kappa V}$ of **every** $u_x$. Then
$$
 \boxed{\displaystyle
     \limsup_{L\to\infty} V^{-1}\log N_L(\kappa)\le s_* .}          \tag{1}
$$
In a maximizing state of (722) the limit equals $s_*$. The upper works uniformly in the choice of state. In particular arbitrarily rare interior readings can be used. TS73 (4) by itself estimates the entropy for a law on the exterior readings. Here the conditioning and the uniformity go the other way.

## 2. A finite bound

Use $T$ on $L^2(dx\,d\mu)$ of TS73 (5)–(6). It is the full plane step after conjugation by $f$, so $Tf=f$, $\|f\|_2=1$. In that comparison one can choose a positive semidefinite exterior operator $M$ with $\|M\|\le1$. Indeed let $\phi$ be the positive unit Perron vector of $P$ and set
$$
 M=(\langle\phi|\otimes I)\,T\,(|\phi\rangle\otimes I).
$$
Use (710) for positivity. This operator preserves nonnegativity too. Pairing the TS73 comparisons against $\phi$ shows that $M$ is between $e^{\pm B_0}$ times the original exterior kernel on nonnegative tests, where $B_0=C\beta A$ is the original cut cost. Thus
$$
      e^{-B}P\otimes M\le T\le e^B P\otimes M,\qquad B=2B_0 .       \tag{2}
$$
The comparisons are on nonnegative functions. Positivity as a quadratic form was used for the compression itself.

Take integers $n,k\ge1$, $m=kn+1$, $0<\delta<1$, $0<\epsilon<1$. Constants below can be increased independently of $x,L$ and the state. Put
$$
 K=e^{C\beta V+mB},\qquad E_t=e^{C_{\beta,t}mA},\qquad
 r=\left\lceil e^{G_{2n}}(2K E_1/\epsilon)^{2/k}\right\rceil .
$$
For error $\epsilon$ one common space has dimension at most
$$
       k r\, E_\delta(2K E_\delta/\epsilon)^{\delta/(1-\delta)}.     \tag{3}
$$

To see this apply $T^m$ to $f$. Separate the outside from the inside for one last output step and $k$ successive groups of $n$ steps leading to it, by TS73 (9). Each term has coefficient $d$, exterior factor of norm at most $e^{mB}$ and interior factor
$$
                   A_0 A_1\cdots A_k,\qquad
                  |A_0|\le P,\quad |A_i|\le P^n\quad(i\ge1)
$$
in absolute kernel value. Thus the latter $k$ factors are contractions with Hilbert–Schmidt norms at most $e^{G_{2n}/2}$. The coefficient sums obey $\sum |d|^t\le E_t$ for $t=\delta,1$, by the product expansions of the seam plaquettes. These bounds still use the original separated expansion. The changed choice of $M$ does not require an expansion of the compression.

The product $A_1\cdots A_k$ has a rank at most $kr$ approximation with operator error at most $(e^{G_{2n}}/r)^{k/2}$. Restrict the initial input so that the vector entering each factor misses its first $r$ right singular directions. These are at most $kr$ linear conditions. Each factor contracts that vector by at least the required norm ratio in the sense $\|A_i v\|\le e^{G_{2n}/2}r^{-1/2}\|v\|$. Use the orthogonal projection on the complement of the restricted space for the approximation.

Evaluation at $x$ after $A_0$ costs at most $\|P(x,\cdot)\|_2\le e^{C\beta V}$ by the finite one-step bound. Division by $\sqrt{\pi(x)}$ costs at most another such factor by the finite Gibbs rule. Thus each unweighted term for $u_x$ has norm at most $K$, with approximation error at most $K(e^{G_{2n}}/r)^{k/2}$, uniformly almost everywhere. Its approximation takes values in a **fixed** space of dimension at most $kr$ in the exterior variable. Indeed apply the rank operator tensored with the exterior operator to $f$ first. The result is a sum of at most $kr$ simple tensors. Evaluation and scalar normalization only change their coefficients.

Drop terms with $|d|\le h=(\epsilon/(2K E_\delta))^{1/(1-\delta)}$. Their cost is at most $K h^{1-\delta} E_\delta=\epsilon/2$, with at most $E_\delta h^{-\delta}$ terms retained. The total approximation cost on retained terms is at most $\epsilon/2$ by $r$. Take the span of the exterior spaces. The distance bound extends to every $x$ by continuity of $u_x$ in $L^2(\mu)$ and full support of Haar. This proves (3).

Use $\epsilon=e^{-\kappa V}$. First take the upper limit in $L$ at fixed $n,k,\delta$. The logarithm of (3) divided by $V$ costs at most
$$
             a(2n)+(2/k+\delta/(1-\delta))(C\beta+\kappa).
$$
Now send $k$ to infinity and $\delta$ to zero, then $n$ to infinity. This proves (1) without any estimate uniform in the power of the coefficient sum.

## 3. Sharpness of the common dimension in a maximizing state

For $x$ drawn from $\pi$, a measurement of $u_x^2$ reads the actual $b$. Let $\Pi$ project onto a space realizing the specified accuracy. The normalized projected vectors $w_x$ are within $2\epsilon$ of $u_x$ for $\epsilon=e^{-\kappa V}$. Keeping the same law of $x$, measuring $|w_x|^2$ changes the joint law by at most $2\epsilon$ in total variation by Cauchy. The new information is at most $\log N_L(\kappa)$ by the finite-dimensional pure-state measurement inequality used in EA73 (6). One can apply the finite measurement bound to arbitrary finite partitions on both sides and take their supremum.

For detail on continuity of this lower test, the **original** information log ratio $g=\log u_x(b)^2$ has $|g|\le C\beta V$. In the new experiment use this same bounded test in the divergence variational inequality. Its product-law exponential integral is exactly one, since $\int \pi(x)e^{g(x,b)}dx=1$ for $\mu$-almost every $b$ and the new exterior law is absolutely continuous. Hence
$$
                 I(x;b)-C'\beta V\epsilon\le\log N_L(\kappa).
$$
There is no continuity assumption on an entropy in infinite dimension. By (737) the left side divided by $V$ tends to $s_\eta=\lim_j J_\eta(j)$, equal to $s_*$ for a maximizing state. This proves the lower. This sharpness concerns approximation of the entire family, not the loss in a particular two-cube experiment.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
