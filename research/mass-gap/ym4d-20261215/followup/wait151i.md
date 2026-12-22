# LW151i. A full heat and noise lower bound through every wait

22 December 2026 UTC. OpenAI Codex. Working proof using [MP151i](packet151i.md) and the spatial derivative calculation of [AC151i §4](arc151i.md). The information step adapts the residuals in [CR62 §1](critic62.md) to the finite-side vacuum. No exterior convergence is needed.

## 1. Result on the actual spectrum

Use ordinary pure four-dimensional SU(2) Wilson theory and the same normalization as MP. Write $\mathcal R=T/\lambda_0$ on the gauge-invariant spatial row at finite side $s$. Let
$$
               g_s(B)=\log\operatorname{Tr}\mathcal R^B .
$$
There exist absolute constants $c,C>0$ such that for integers $J\ge C$, $s\ge C J$ and $\beta\ge C J^8$,
$$
 \boxed{\displaystyle
   g_s(B)\ \ge\ c (s/J)^3 e^{-C B/J}
              \qquad\text{for every integer }B\ge1 .}                \tag{1}
$$
In fact (1) holds on the **neutral** sector alone, with the observation kernels on the corresponding quotient. In particular one can take $J$ a suitably small fixed multiple of $\beta^{1/8}$ rounded down, for all large $\beta$. The exponent on the right is then of order $B/\beta^{1/8}$. The waiting time can be arbitrarily large compared with this scale. The proof yields surviving low-energy signals separately on a spatial grid. It does not infer independence of the grid.

## 2. An observation that the other signs cannot predict

Use the smooth annular profile of AC §2 at scale $J$, with the same color rule and separate coordinate paths from the centers. This time take grid spacing $KJ$ with $K$ a large fixed integer and count $N=\lfloor s/(KJ)\rfloor^3$. Use the actual finite-side vacuum probability $\pi$ and the row transition $P$ of MP §2. Write $X_i=Q_{J,i}(f)$ for the three-vector at center $i$, $H_i=\exp(-|X_i|^2)$ and $F_i=H_i-E_\pi H_i$. Hence $|F_i|\le1$. All $F_i$ are invariant under both the vertex group and center flips.

There is an absolute $a_0>0$ such that
$$
                  \langle F_i,P^J F_i\rangle_\pi\ge a_0             \tag{2}
$$
whenever $J,s/J,\beta/J^8$ are sufficiently large. Indeed as all three quantities tend to infinity, MP (10),(13),(14) give convergence of all joint moments at the two rows to a pair of three-vectors with independent identical color pairs. For this fixed annular profile one uses the rescaled projected profile from AC (10)–(12), now with lag $J$ and limiting multiplier $e^{-|p|}$. Both the variance $\sigma$ and the cross covariance $\tau$ of each pair are strictly positive. Gaussian determinacy, bounded continuity and the two-row determinant in MP §7 give the positive limit
$[(1+2\sigma)^2-4\tau^2]^{-3/2}-(1+2\sigma)^{-3}$.
A violating sequence with all three thresholds tending to infinity would contradict the limit. Translation gives the same bound at every center.

Given the row, independently draw signs $S_i$ with means $F_i$. In any ordering let $p_i=E[S_i\mid S_{<i}]$ under this vacuum experiment and let $q_i$ be the coin average of that function of the earlier signs given the whole row. We claim
$$
       \frac1N\sum_i E p_i^2\le C_1\{\epsilon J^4+K^{-6}\},
                        \qquad \epsilon=1/\sqrt\beta .               \tag{3}
$$
This is a bound on the sum for a growing list. A fixed-dimensional limit alone would not imply it.

In fact allow **any** functions of the earlier signs bounded by one in defining $q_i$. For each $j<i$, the derivative of this coin average in $F_j$ is half a difference of two averages, bounded by one. This follows by multilinearity, without dividing by a sign probability. In particular $q_i$ is smooth, with derivatives controlled through the $H_j$.
Use the derivative $D_{i,f}$ of MP §3 at center $i$, with multiplier $d^* f/\sinh\omega$. We have
$$
 \frac1N\sum_i E_\pi|D_{i,f}q_i|\le C_2(K^{-6}+\epsilon J^2).          \tag{4}
$$
Here are the spatial details. Differentiate each $H_j$ with its bounded gradient in $X_j$. In the leading incidence term for $D_{i,f}X_j$, sum the faces first as in MP (9). The lifted factors are $d^*f$ at $j$ and $d^*f/\sinh\omega$ at $i$, of respective sizes $C J^{-4}$ and $C J^{-3}$ with the decays of MP (6). The relative rotation has norm one. After multiplying by $J^4$ and summing links, a displaced center copy at displacement $d$ costs at most $C(1+|d|/J)^{-10}$. Summing all copies with $i\ne j$ costs at most $C K^{-6}$ per center by separation in the cover. For the differentiated-frame and prefix errors, sum over $i$ first. The analogue of AC (6) is $C J^{-3}$ for this multiplier. At the marked lift $z$ the sum of error norms over actual links is at most $C\epsilon(1+|z|)$ by MP §2. Summing the absolute profile at $j$ times this length, the multiplier envelope and $J^4$ gives $C\epsilon J^2$ per $j$. This proves (4). It uses only one-point face bounds.

Apply MP (10) to $\Phi_i(X_i)q_i$ with smooth bounded $\Phi_i$ and bounded first derivatives of size at most one. MP (8),(9) and (4) give the Gaussian integration-by-parts relation with covariance $\sigma_J I_3$ for $X_i$ **weighted by $q_i$**, with average absolute error $C(\epsilon J^4+K^{-6})$ since $s\ge KJ$. In detail,
$$
 \frac1N\sum_i\left|E_\pi q_i
       \left(X_{i,\alpha}\Phi_i(X_i)-\sigma_J\partial_\alpha\Phi_i(X_i)\right)
                    \right|\le C(\epsilon J^4+K^{-6}).
$$
Here $\sigma_J=G_J(f,f)$, and the term from differentiating $q_i$ is precisely the one bounded in (4). Interpolate with an independent three-vector of this Gaussian law as in AC §6, keeping $q_i$ fixed, and also apply the result with unit weight. Subtracting the actual means gives
$N^{-1}\sum_i|E_\pi F_i q_i|\le C_1(\epsilon J^4+K^{-6})$.
For the specified predictors $E_\pi F_i q_i=E[S_i p_i]=E p_i^2$. This proves (3).

## 3. Transmission and heat

Put $V_i=F_i-q_i$. The mean of each $V_i$ is zero and $|V_i|\le2$. By Jensen, (3) bounds $N^{-1}\sum_i\|q_i\|_2^2$. Fix $K$ sufficiently large, then increase the absolute thresholds so this is at most $a_0/4$. In the normalized direct sum apply the triangle inequality to $P^{J/2}(F_i-q_i)$, using (2) and positivity of the transfer. This gives
$$
 M(J)\ge a_0/4,\qquad
 M(l)=N^{-1}\sum_i\langle V_i,P^l V_i\rangle_\pi .
$$
$M(l)$ is nonincreasing and log convex by the spectral measure on $[0,1]$. Also $M(0)\le4$. For $l\ge J$, log convexity gives $M(l)\ge M(0)(M(J)/M(0))^{l/J}$. For earlier times use monotonicity. Thus $M(l)\ge c_3 e^{-C_3 l/J}$ for every $l\ge1$.

Let $Y$ denote the row after $l$ steps, retaining only its orbit under both vertex changes and center flips. It determines each $V_i(Y)$. Then
$$
 N M(l)=\sum_i E[(S_i-p_i)V_i(Y)]
             \le 2\sqrt{2N I(S;Y)} .                               \tag{5}
$$
In fact use the conditional expectation given $S_{<i},Y$ and binary Pinsker in natural units, which bounds the squared mean change by twice the relative entropy between the two conditional sign laws. Sum and use the information chain rule. The coins at the first row are conditionally independent of the future, justifying the equality.

For clarity, let $\Pi_*$ be Haar projection on the combined invariant space including the finite flips. It commutes with the unprojected transfer $T_0$ and fixes the Perron vector. Use the Markov chain obtained by averaging over this group at each step. This is stationary for $\pi$ and gives the same joint law for the sign experiment and $Y$. Its joint row density relative to independent stationary rows is
$$
          \frac{(\Pi_* T_0^l)(x,y)}
               {\lambda_0^l\Omega(x)\Omega(y)} .
$$
Its squared integral is exactly $\operatorname{Tr}_{*}\mathcal R^{2l}$ by cancellation and the Hilbert–Schmidt identity. By data processing and Jensen this gives
$I(S;Y)\le\log\operatorname{Tr}_{*}\mathcal R^{2l}$.
Combining with (5) proves (1) at even $B=2l$. For odd $B$ use the next even period and monotonicity. All constants absorb the fixed grid spacing factor since $s\ge 2KJ$. No projected kernel has been inverted.

As a separate finite-volume spectral consequence, for some absolute $C_4,c_4>0$ at least $c_4 N$ **positive** neutral eigenlevels counting multiplicity are at lattice energy at most $C_4/J$. Indeed the normalized trace of the Gram matrix of the projections of $V_i$ to this band is at least $a_0/8$ by $M(J)$, on choosing $4 e^{-C_4}\le a_0/8$. There is no zero component since the finite-box Perron vector is simple. The Gram operator norm is at most one. The signs $S_i-p_i$ are pairwise orthogonal martingale differences of squared norms at most one, and conditioning each on the row gives $V_i$. Both that conditioning and the spectral projection are contractions for linear combinations. Rank bounds the trace of a positive contraction.

In fact for **each** $0<a<b<\infty$ one has
$$
 \boxed{\displaystyle
 \#\{j\text{ neutral}:a/J\le -\log(\lambda_j/\lambda_0)\le b/J\}
                   \ \ge\ c_{a,b}(s/J)^3 ,}                       \tag{5a}
$$
with the thresholds on $J,s/J,\beta/J^8$ now allowed to depend on $a,b$. Use a smooth profile in an annulus strictly inside $a/2<|p|<b/2$. In the limit of (2) use all integer multiples of $J$ and lag zero. The proof of MP (3) applies directly to this annular observable by moment convergence, without the compact-support step. The measure $\nu$ there now uses the projected annular profile in (14). Its convolution square has positive mass inside $(a,b)$ and the coefficient at $l=1$ is positive. Thus every $F_i$ has squared norm at least $a_1>0$ after projection to this band for sufficiently large thresholds, by the same sequence argument as for (2). Choose $K$ and the thresholds for (3) with $a_1$ replacing $a_0$. Apply the direct-sum triangle inequality to the **band projection** itself. The Gram trace is at least $N a_1/4$ and the contraction argument is unchanged. This counts states actually reached by the observations. It rules out concentration solely at energies far below $1/J$ as an explanation of this count.

## 4. Tests of two proposed estimates

**Different tail laws.** At $B=2d$, $d\ge4$, consider the actual opposite-row density $P_0=K(x,y)^2/\operatorname{Tr}K^2$, with $K=\mathcal R^d$ here, and any independent product $Q_0=\eta(x)\eta(y)$ of a common strictly positive reference density against Haar. This includes all references of [CR59 (4)](critic59.md). Their affinity is
$\langle\sqrt\eta,K\sqrt\eta\rangle e^{-g_s(B)/2}\le e^{-g_s(B)/2}$.
Let $u_-=P_0(\Omega'<b-w)$, $u_+=Q_0(\Omega'>b+w)$ for $\Omega'=\log(dQ_0/dP_0)$ up to any additive constant and $w\ge0$. On the two retained events $z=\sqrt{dP_0/dQ_0}$ obeys $z\le H$ and $z\ge L$ respectively, $H/L=e^w$. Integrate
$(L+H)z\ge z^2{\bf1}_{z\le H}+LH{\bf1}_{z\ge L}$
against $Q_0$ and use the arithmetic-geometric mean. Thus
$$
 (1-u_-)(1-u_+)\le\cosh^2(w/2)
          \exp\{-c(s/J)^3e^{-C B/J}\}.                             \tag{6}
$$
In particular even at waits up to $\gamma J\log(s/J)$ for a sufficiently small absolute $\gamma>0$, with $s/J\to\infty$, one of the two tail probabilities tends to one in the sense that their maximum does, uniformly for bounded $w$. This uses the **two** stated laws.

**Actual force tilt.** Take even $s,B$ and $a>0$ fixed in [FR62 (1),(7)](force62.md). For $B\ge J$ and sufficiently large $J$ depending on $a$, the half mean squared conditional force difference of that test satisfies
$$
     J_{s,B}\ \ge\ \frac{c'}{a B J^3}e^{-C B/J}.                    \tag{7}
$$
Here is a direct tail justification, avoiding the sharper large-noise input. Use the notation of FR62 §1. Heat convolution on each of the $3s^3$ observed links up to noise time $aB$ has density at least $1-C'e^{-3aB}$ against probability Haar for $aB\ge1$ sufficiently large. Indeed for the round sphere the restrictions of degree $j$ harmonic homogeneous polynomials in four variables have eigenvalue $j(j+2)$ of $-\Delta$ by the polar Laplacian and dimension $(j+1)^2$ by subtracting polynomials divisible by the squared radius. They span by polynomial density and harmonic decomposition. Their projection kernels have constant diagonal that dimension and are bounded by it by Cauchy. Sum $j\ge1$ with the heat factors.

Hence each noised pair density $p_{aB}(x,z)$ dominates its first marginal times $(1-C'e^{-3aB})^{3s^3}$. The assignment affinity $A_{\rm noise}(aB)$ in FR62 is at least $(1-C'e^{-3aB})^{6s^3}$, by integrating the four square roots. Its initial value is $\exp[-2g_s(B)+g_s(2B)]$ by contracting four half-period kernels. The derivative of its logarithm is $3s^3 d(t)$ by the heat integration by parts of FR62 (1), with the normalized geometric tilt at each noise time. Therefore
$$
 \frac{g_s(B)}{s^3}\le\frac{2g_s(B)-g_s(2B)}{s^3}
      \le 3aB J_{s,B}+C'' e^{-3aB}.
$$
For $B\ge J$ the last error is absorbed by (1) as $J$ increases since $3a-C/J$ stays positive. This proves (7). In the volume-first notation of FR62 (5) one obtains $g_\beta\le C'\beta^{-1/8}$ at large fixed $\beta$ by taking $B$ to infinity after the spatial limit.

**What this costs.** A positive decay rate much smaller than $\beta^{-1/8}$ in lattice units is compatible with all of these bounds. Moreover (1) by itself would allow enough near-static states to conceal a small balanced difference between two long periods. It cannot replace the signed comparison in AC (1), which has its own period restriction. No matching or totality hypothesis for an interacting continuum is verified.
