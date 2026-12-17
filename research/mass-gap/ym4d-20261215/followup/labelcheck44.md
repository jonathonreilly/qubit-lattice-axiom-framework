# DL44. Deterministic observation of the Wilson center label

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, labelcheck44. Same-family exploratory criticism of [TH44](theta44.md) at 0a422a688c5f3ec38c30260ec84a95b66aabceeb and [TR44](tensor44.md) as supplied for integration (SHA-256 7f0cbc6bb7fbfd15104b8624684b3ff3aa54336a6864484efeea85a0e8c9493d). Working proof with no independent standing. The nearest inputs are [LC43 §§1,5](liftcheck43.md), [ES36 §1](sector36.md), [AR38 §§2–3](artin38.md), [WD38 §3](wind38.md) and the [previous source record](sources43.md). No arithmetic theorem is used.

## 1. Two tests of the conditional implications

I found no failing mathematical step in TH44 §§1–4 or TR44 §§1–4 given the stated Wilson inputs. I tested the following points in particular.

* Keeping a magnetic row fixed while removing a temporal flip uses $\lvert\operatorname{Tr}(S T_m^k)\rvert\le\operatorname{Tr}T_m^k$. The plaquette integral is positive even in that row. Two such deletions isolate a prescribed edge. In the electric inverse transform, toggling a single character bit leaves exactly four terms with coefficient of magnitude $1/4$. On switching axes the neutral sum has eight magnetic rows **without** another factor $1/8$. An ordinary neutral projection alone would lose this argument.
* To check the rectangular loss, start with the pressure on the $u$ cube, and after successive extensions add $d_u/u^4$ to the accumulated drop. For the next period $b$, compare to the pressure with that period shortened to $u/2$. Convexity in inverse period and monotonicity in all other inverse periods bound the new augmented drop by $2-u/b$ times the old one. Extending time last to infinity and multiplying by $(u/2)\prod b_i$ gives TH44 (3). The normalized heat counts multiplicities. Thus $H_e(u)/H_e(u/2)$ bounds a largest weight at $u/2$ from below, leaving an absolute tail. No lower bound on an observable's overlap with any eigenstate is needed.
* Independently tracking the losses, a transverse double contributes a factor $16^2$ to a squared ratio, hence $16^6$ for two doubles. Two incident quadruples leave at most $320^2 16^6 Q^4+(320^2+320)e^{-2\kappa w^2}$. Working at incident length $w^2s$ is what gives the square in the error. With the reserve $L$ of TH44 the recursion spends at most $L$ per step from a minimum of two exponents. In the final two transverse powers, the cost is $(p^2+p)\log16$ against $p^2 b w^2/2$. This works for real $p$ with integral lengths. In the last energy inference the tall incident period is needed to remove an excited trace at area accuracy. A side-$n$ bound on that tail alone would only be exponential in $n/s$.
* In TH44 (8), if $v_a=A(x,S_a y)$, the conditional overlap is $\sum v_av_{a+g}/\sum v_a^2$. Averaging against the orbit density cancels the denominator. The Fourier transform of this overlap is the **square** of the unnormalized transform of $v$, divided by $\sum v_a^2$. The product $\sum p_a p_{a+g}$ would instead measure a collision. The lower Wilson bound on one overlap gives only $h\ge c e^{-4\beta n^2}$. The recovery test alone cannot see an independent neutral mode.
* For TR44 the harmonic extension error on $B$ is sourced by $-e_\chi f_\chi/m_\chi$ as well as the boundary. The inverse on $B$ costs at most $1/(ga)$ since $|f|$ is neutral in each character. This is a bound in second norm even for a rare state. Reversibility makes the backward one-step change probability exactly $r(x)$. Replacing the last displacement only inside a test costs $2r(x)$, leaving the unconditioned return operator. Iterating after projection off constants gives the first factor of $\varepsilon$ in the history covariance. Equation TR44 (4) gives the other. Taking signs separately for each possible next displacement and telescoping against the true preceding history yields the claimed variation bound. It does not give a uniform bound conditional on a chosen rare record.
* For the TR44 clock, $jD\in[\varepsilon,2\varepsilon]$. At horizon $2(T_0+3)$ the stationary expected scaled count is at least $T_0+3-O(jD)$, enough for the proposed list. Neutral contraction bounds the scaled variance on a fixed mesh by $O_{T_0}(jD)$. Domination by $1/a$ transfers the probability estimate to $\mu$. Monotonicity then controls all return times needed. Timing and letters may be dependent. The independent list has probability $O_{T_0}(\delta+jD)$ of a pair of jumps within $\delta$ in the deterministic clock, by summing pair probabilities, and the same order near the endpoints. Taking the count error to zero before $\delta\downarrow0$ justifies alignment in $J_1$. Reversing the initial path until the first hit gives the density in TR44 §3 with its factor $a$. There is no extra size bias on later returns.

The ordinary neutral heat premise is open. The condition $\Gamma\gg D$ by itself allows $\Gamma\downarrow0$. All stationary claims use infinite time first for each finite cutoff. No inference about survival of charged states in a total local matching follows.

## 2. A bound without a return set or random clock

Use $R,\Gamma,H,j$ of TR44 §1. Here $X_i$ is the ordinary stationary Wilson chain at **each lattice step**, before any restriction to returns. Take the small $\varepsilon$ hypothesis. Choose the basis in TR44 §2 by scanning nontrivial characters in increasing loss, adding one whenever it is outside the previous span. Write $S$ for the corresponding sign label, with the same equivariant convention at zeros. For every nontrivial subgroup $J\subseteq H$ restrict the label to $\widehat J$, and put $D_J=\max_{\chi\in J}d_\chi$, $\varepsilon_J=D_J/\Gamma$. In this section $S$ denotes that restriction. Write $p_k$ for the stationary law of $S(X_k)-S(X_0)$. For **any** deterministic nondecreasing integer times $t_0,\ldots,t_N$, $k_i=t_i-t_{i-1}$, define $Y_i=S(X_{t_i})-S(X_{t_{i-1}})$. Then

$$
 \left\|\mathcal L(S(X_{t_0}),Y_1,\ldots,Y_N)
 -\operatorname{Unif}(\widehat J)\otimes\bigotimes_{i=1}^N p_{k_i}
 \right\|_{\rm TV}\le C N\varepsilon_J .                              \tag{1}
$$

The individual factors depend on the true lag and can differ. Each is a probability law, without any assumption of positivity of the inverse transform of the top powers alone. The estimate loses one factor of $\varepsilon_J$ compared with the return observations in TR44 (1).

**Character control.** Every $\chi$ is a product of basis elements with loss at most $d_\chi$, whether or not these elements belong to $J$. Put $s_\chi=\chi(S)$ for $\chi\in J$, $\lambda_\chi=1-d_\chi$, $z_\chi=d_\chi/\Gamma$. For a basis element the squared overlap with the top is at least $1-z_\chi$ by the neutral absolute-value estimate. Its loss under $R^j$ is at most $3z_\chi$. The union bound for changes of at most three factors and ES36 (1) give, with real normalized top $f_\chi$,

$$
 1-|\langle s_\chi,f_\chi\rangle|^2\le C z_\chi,\qquad
 \left|\widehat p_k(\chi)-\lambda_\chi^k\right|\le C z_\chi .      \tag{2}
$$

The second uses $\widehat p_k(\chi)=\langle s_\chi,R^ks_\chi\rangle$ and the spectrum in $[0,1]$. For the trivial character use $s=f=1$. Let $P$ project off constants on the neutral space. There define $B_{\chi,k} h=s_\chi R^k(s_\chi h)$. Conjugation by the sign maps between the neutral and $\chi$ spaces. Consequently

$$
 \|P B_{\chi,k}1\|_2\le C\sqrt{z_\chi},\qquad
 \|P B_{\chi,k}P\|\le e^{-k\Gamma/4}+C z_\chi .                    \tag{3}
$$

For the first bound subtract $\lambda_\chi^k 1$ before projecting. The residual has norm at most the square root of the squared overlap deficit. For the second, the projected top rank-one term costs the squared deficit and the whole remaining operator costs at most $(1-\Gamma/4)^k$ by ES36. In particular the residual cannot be ignored just on account of a small stationary probability.

**Long gaps.** Suppose all gaps are at least $16j$. For a bounded test $|F|\le1$ on the preceding displacement list let $h_F$ be its conditional expectation at the last state. This function is neutral by simultaneous flips. Write $F_y$ for the test with the last displacement fixed to $y$ and $h_{F_y}$ for the preceding conditional mean at the preceding state. For the last gap $k$, reversibility and binary Fourier inversion give exactly

$$
 h_F=\sum_{\chi\in J} B_{\chi,k}v_\chi,\qquad
 v_\chi=|J|^{-1}\sum_{y\in\widehat J}\chi(y) h_{F_y}.
$$

Indeed the indicator of displacement $y$ has Fourier terms $\chi(y)s_\chi(x)s_\chi(x')/|J|$ on the two endpoint states. If all shorter histories have $\|P h_{F_y}\|_2\le M$, then $|\pi v_\chi|\le1$ and $\|P v_\chi\|_2\le M$. Thus (3) gives the bound $C\sqrt{\varepsilon_J}+8(e^{-4}+C\varepsilon_J)M$ for $\|P h_F\|_2$. The coefficient of $M$ is below $1/2$ at small $\varepsilon$, so all histories have centered norm $O(\sqrt{\varepsilon_J})$. The conditional probability of each next letter given the current state is a Fourier average of the $B_{\chi,k}1$. Its centered norm is $O(\sqrt{\varepsilon_J})$ by (3). Conditional independence of past and future at the full state now bounds the covariance of $F$ with each next-letter indicator by $C\varepsilon_J$. Taking $F$ equal to the sign of each conditional deviation bounds the expected next-letter variation given the entire past by $C\varepsilon_J$. Telescope over letters. The initial label is uniform independent of all increments by simultaneous flips.

**Short gaps.** Keep $t_0$, then repeatedly keep the first observation at distance at least $16j$ from the last retained one. Fill every omitted label by the preceding retained label. Under the true law each replacement fails with probability $O(\varepsilon_J)$ by (2) and $1-\lambda_\chi^k\le k d_\chi$ for $k<16j$. Under the independent comparison law the Fourier expectation for a segment of $l$ gaps of total length $k$ differs from $\lambda_\chi^k$ by at most $Cl\varepsilon_J$, by telescoping the product in (2). On a segment between retained times this gives variation $O((l+1)\varepsilon_J)$ from the single true lag law by finite inversion. Summing over these disjoint segments costs $O(N\varepsilon_J)$. Filling omitted labels in the comparison costs only $O(N\varepsilon_J)$ too, since it suffices that each individual increment ending at an omitted time be zero. Each such gap is short. This also covers the terminal omitted segment and repeated times. Applying the long-gap comparison between the two filled records proves (1).

## 3. A path limit on deterministic grids

Use the time coordinate $D_J t$ for integer lattice steps $t$. For $y\ne0$ let $\rho_y^{(J)}=a\,p^{(J)}(y)/(jD_J)$ where $p^{(J)}$ is the projected **return** law of TR44 on its common set of mass $a$. The total rate is bounded absolutely by TR44 (2) and finite inversion. For the stationary walk with these rates the character exponent is
$$
 \ell_\chi=\sum_{y\ne0}\rho_y^{(J)}(1-\chi(y))
   =\frac{d_\chi}{D_J}\,[1+O(\varepsilon_J\log(e/\varepsilon_J))].
$$
Given any grid as in (1) of total scaled length at most $T$, compare its label law to this walk at the same scaled times. The variation is at most
$$
 C N\varepsilon_J+C T\varepsilon_J\log(e/\varepsilon_J).                          \tag{4}
$$
Indeed the walk has independent increments. For each increment its transform is $e^{-D_J k_i\ell_\chi}$. By (2), $|-\log(1-d_\chi)-d_\chi|\le C d_\chi^2$ and the unit Lipschitz bound on the exponential of a nonpositive argument, the transform error is at most $C\varepsilon_J+C k_i D_J\varepsilon_J\log(e/\varepsilon_J)$. Sum by Fourier inversion and (1). The approximation in (4) is by a genuine walk at each cutoff. No rate is assigned by rounding a possibly negative Fourier coefficient.

Take deterministic grids starting at zero with observation times strictly below $T$ in scaled units. Hold the most recently observed label until the next observation, and the last through $T$. Let $\Delta$ be the maximum scaled gap including the final unobserved interval. If $\varepsilon_J\to0$, $N\varepsilon_J\to0$ and $\Delta\to0$, this process converges in $J_1$ on $[0,T]$ along every subsequence with limits $b_\chi=\lim d_\chi/D_J$. Its limit is the stationary walk of TR44 (5) for $J$. For instance take equal integer gaps $L j$ with $L\to\infty$ and $L\varepsilon_J\to0$.

To verify tightness, couple the entire grid to the walk using (4). The probability of two or more walk jumps in any completed cell is bounded in total by $C\sum (k_i D_J)^2\le C T\Delta$, by its Poisson jump count. A jump in the final interval costs at most $C\Delta$. Off these exceptions the ordered jumps align with their right grid endpoints by an increasing piecewise linear time change fixing zero and $T$ and moving time by at most $\Delta$. A grid endpoint is almost surely never a walk jump. This proves the asserted approximation in the usual uniform-time-change definition of $J_1$. The walk rates converge by finite inversion, and a common dominating marked Poisson process couples converging rates on $[0,T]$. In particular the conclusion is about the entire displayed path.

There is a weaker comparison for **every microscopic observation** without assuming tightness. In the coupling above let $U(t)=S(X_{\lfloor t/D_J\rfloor})$ and let $V(t)$ be the cutoff walk. The full original trajectory may be sampled conditionally on the coupled grid. At each time, (2) bounds the probability of a difference from the preceding grid value of $U$ by $C(\varepsilon_J+\Delta)$ for $U$. For $V$ the probability of a difference from its own preceding grid value is at most $C\Delta$. The two grids disagree with probability at most (4). Hence
$$
 \mathbb E\int_0^T 1_{\{U(t)\ne V(t)\}}\,dt
 \le C_T\,[N\varepsilon_J+\varepsilon_J\log(e/\varepsilon_J)+\Delta].
$$
Taking $L=\lceil\varepsilon_J^{-1/2}\rceil$ gives $O_T(\sqrt{\varepsilon_J})$. This also bounds the expected uniform error of all time-integrated indicator functions of the label under that coupling. It does not exclude very short reversals.

**An extra one-step test for the raw path.** Define
$$
 \nu=\Pr(S(X_1)\ne S(X_0)),\qquad \nu_0=|J|^{-1}\sum_{\chi\in J}d_\chi .
$$
Writing $g_\chi=s_\chi-\langle s_\chi,f_\chi\rangle f_\chi$, we have the exact identity
$$
 \nu-\nu_0=|J|^{-1}\sum_{\chi\in J}
    \langle g_\chi,(\lambda_\chi I-R)g_\chi\rangle\ge0 .             \tag{5}
$$
Indeed the indicator of zero displacement averages the characters, and each $\lambda_\chi$ is the top on its character. If $\nu-\nu_0=o(D_J)$, **the raw path $U$ itself converges in $J_1$** to the same limit on the indicated subsequences. This hypothesis is additional.

To prove it take the equal gaps $k=j\lceil\varepsilon_J^{-1/2}\rceil$ above. Write $N$ for the number of completed grid cells ending strictly before $T$. At one such gap the chance of a change equals $k\nu_0+O(\varepsilon_J+(kD_J)^2)$ by (2) and the quadratic remainder for each $\lambda_\chi^k$. Thus the expected number of displayed jumps is $T\nu_0/D_J+o(1)$, since $N\varepsilon_J\to0$ and $kD_J\to0$. The microscopic count has expectation $\lfloor T/D_J\rfloor\nu$. Its excess over the displayed count is a nonnegative integer. If a cell contains two or more changes, or there is any change in the final unobserved segment, this excess is positive. Under the extra hypothesis $\nu-\nu_0=o(D_J)$ we have $\nu=O(D_J)$, so the expected excess is $T(\nu-\nu_0)/D_J+o(1)\to0$. With probability tending to one all raw jumps then align with displayed jumps as before. No assumption about independence of microscopic reversals enters. Conversely, convergence of the **expected** microscopic count to that of the limiting walk implies this excess condition, since the limiting jump rate is $\lim\nu_0/D_J$. Path convergence alone need not control the expected count.

On the TH44 premise one can use $D_J/\Gamma\le C e^{-c(n/s)^2}$ for the deterministic estimate on every larger cube of TH44. At the alternative $s\Gamma>\sqrt\xi$ in TR44 §4 one can use $\varepsilon_J\le\sqrt\xi$. The slow time unit $1/D_J$ is defined by the charged loss at the actual cutoff. It is not identified with a fixed physical interval.

## 4. A rare reversal defeating a stronger inference

Here is a control in the class of reversible positive semidefinite Markov transfers with a sign symmetry. It has no Wilson realization claimed. Take iid environments $Z_i\in\{A,B\}$ with probabilities $w=(1-\delta,\delta)$ and a fair initial sign $\sigma_0$. For each step use independent fresh coins to give $\sigma_{i+1}/\sigma_i$ conditional mean $v(Z_i)v(Z_{i+1})$, with $v=(1-\delta^2,1/2)$. The transition to $(z',\sigma')$ from $(z,\sigma)$ is
$$
 w_{z'}[1+\sigma\sigma' v_z v_{z'}]/2 .
$$
For $0<\delta<1/4$ this is strictly positive and reversible. The even block is projection onto constants, so $\Gamma=1$. The odd block is $v\otimes v$ in $L^2(w)$, with top $\lambda=\mathbb E v^2$. The top sign is exactly $\sigma$, with no tie. Thus $D=1-\lambda\sim 3\delta/4$ and $\varepsilon_J=D$. For $m=\mathbb E v$, the one-step mean increment is $m^2$ and the mean product of two adjacent increments is $m^2\lambda$. The two-letter variation from independence is $m^2(\lambda-m^2)/2\sim\delta/8$ by binary inversion. Thus the factor $\varepsilon_J$ in (1) cannot be squared universally.

Each disjoint triple has probability at least $\delta(1-\delta)^2/16$ of $A,B,A$ with two successive sign changes. These events are independent across disjoint triples because only the environments and internal coins matter. In the interior half of a fixed positive slow interval there are order $1/\delta$ such triples. The probability of two jumps one scaled step apart stays bounded away from zero. This prevents $J_1$ tightness of the unfiltered paths. Indeed in a finite discrete state space a compact $J_1$ family has its successive interior jump times uniformly separated, by taking a convergent subsequence and using eventual exact agreement after time changes with a finite-jump limit. The example leaves the deterministic grid result and the TR44 return result intact.

Here $\nu-\nu_0=(\lambda-m^2)/2\asymp\delta$, so the excess test detects the problem. The example can also have **strictly positive spectrum**. For any fixed $0<c<1$ replace $R$ by $(1-c)I+cR$. The losses and (5) scale by $c$, leaving $\varepsilon_J$ unchanged. The two-letter variation scales by $c^2$ since the adjacent covariance is the second moment of the conditional mean increment minus its squared mean, and this conditional mean becomes $1-c+c\,v_z m$. For independent triples of transition innovations require three active steps, first drawing a fresh $A$, then $B,A$ with the last two sign changes. This gives probability at least $c^3\delta(1-\delta)^2/16$ per triple independently of the incoming state or sign. The failure of tightness persists.

The [finite controls](labelcheck44.py) test an orbit with dependent bits, the rare-state covariance, irregular records, repetitions and the rapid reversal event with exact fractions. No cutoff simulation or formal verification. A targeted reading on metastability and trace convergence found Claudio Landim, Michail Loulakis and Mustapha Mourragui, [pp. 4–6](https://arxiv.org/pdf/1703.09481#page=4), especially the distinction between conditions (H1)–(H2), the short-sojourn example on p. 5 and finite-dimensional convergence. Their continuous-time hypotheses are not assumed here. The present transfer argument requires separation of all tested top characters from the neutral excitations. Establishing that separation or controlling very short raw reversals on the actual Wilson sequence remains separate from these conditional comparisons.
