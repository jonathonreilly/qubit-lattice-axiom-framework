# WS275. Weighted sensitivities for Wilson sampling and a plaquette expanding after a whole sweep

29 December 2026 UTC. Same-family working argument on [WM275 §1](match275.md)'s law and conventions. [Finite controls](adaptive275.py). Section 2 gives a failure on the actual isotropic SU(2) Wilson conditional probabilities. Its scope is a one-sweep absolute influence estimate.

## 1. A signed sum can be compared before taking absolute values

Use $W,G,X,P_0,s,V=s^4,\beta,F,r$ from WM275, with $S(x)=\sum_z F_z(G(x))$. Suppose nonnegative measurable $e,c_i$ on the reference inputs satisfy
$$
      |S(x)-S(y)|\le e(x)+\sum_i c_i(x)1_{x_i\ne y_i}                 \tag{1}
$$
for every $x,y$ in a common set of full reference measure. A null set of pairs in the independent product would not suffice. The coefficients can be computed **at the reference configuration alone**. Put $B=E_0\sum_i c_i^2$. Then for any two translation-invariant Gibbs laws at that coupling,
$$
 |\mu F-\nu F|\le 2 E_0 e/V+C\sqrt{\beta B/(sV)}+C(r+1)/s .          \tag{2}
$$
In particular $E_0e=o(V)$ and $B=o(sV/\beta)$ suffice at $r=o(s)$ for each fixed [HM273](match273.md) test, even if no deterministic small input set controls the whole range. Apply the invariant-event argument of WM275 after taking the unselected volume limit in the stated order. This controls static directions in the chosen match only.

For a lifted law $P$ as in WM275, couple $Y\sim P$ and $X\sim P_0$ sequentially in any fixed order of the inputs. Given both pasts maximally couple the next reference coordinate and the target conditional given its own past. Use the overlap measure on the diagonal and the normalized product of the two residuals on the remaining mass, omitting a zero residual. This preserves both marginals. Write $q_i$ for the conditional target density against the next reference marginal. Given the pasts and $X_i$, mismatch has probability $(1-q_i(X_i))_+$. Conditioning further on the future of $X$ leaves this unchanged since each successive reference input is independent of both pasts. Jensen and $(1-t)_+^2\le 2(t\log t-t+1)$ on $[0,\infty)$ yield
$$
 \sum_i E_0\Pr\{X_i\ne Y_i\mid X\}^2\le 2D(P\Vert P_0)
$$
by the entropy chain rule. Apply Cauchy in (1). This bounds the absolute change of mean by $E_0 e+\sqrt{2B D(P\Vert P_0)}$. The seam bound $D\le C\beta s^3$ applies separately to both lifted laws. This proves (2). For an exponential test the same argument and variational formula give
$$
 \log E_0 e^{u(S-E_0 S)}\le u E_0 e+u^2 B/2\qquad(u\ge0).             \tag{3}
$$
For [GP274 (4)](match274.md) apply this directly to the sum of its four-field scores on independent inputs for four exact ordinary fields. Their summed expectation is zero. It gives $J_m\le E_0 e/V+uB/(2V)$ with the coefficients for that sum.

For example if the inputs are indexed by sites and each site reading at $x$ is determined to within error $a_z(x)$ by the inputs in a possibly varying radius $R_z(x)$, take $e=\sum_z a_z$. This means comparison to **every** completion sharing those inputs outside the common null set. Group the independent inputs first into disjoint cubes of side $b$ dividing $s$. Take as coefficient of a cube twice the number of determining balls it meets. Then
$$
 B/V\le C\left[b^4+b^{-4} V^{-1}\sum_z E_0 R_z^8\right] .           \tag{4}
$$
Indeed in the square count a pair against the larger ball, breaking ties arbitrarily. That ball meets at most $C(1+R_z/b)^4$ cubes, and for each cube the smaller centers number at most $C(R_z+b)^4$. Multiply and sum. Constant radius $R$ and $b$ comparable to $1+R$ recover the $O((1+R)^4)$ scale of the cost in WM275. Neither stationarity of the coding nor a uniform radius bound is needed.

A different gain is possible without any useful local range. For $V$ independent signs, give every output site their common empirical mean. Any specified $k=o(V)$ retained signs leave width $2(1-k/V)$. But the total score is the sum of the signs, so (1) holds with $e=0$ and $c_i=2$. For a single shared fair sign instead, changing it changes the total by $2V$. When $E_0e=o(V)$, its coefficient must have second moment at least $(2V-o(V))^2$. Such a hidden input defeats (2) at WM275's sizes. These are tests of the inference, independent of the Wilson model.

## 2. A failed absolute gradient estimate on the actual updates

Seek (1) by propagating the single-link sensitivity of the **conditional means** backwards through WM275's eight classes. For a real gauge-invariant function $f$ on a periodic cube, let $l_e(f)$ be the supremum of its change divided by chord distance when only link $e$ is changed. Set $L(f)=\sum_e l_e(f)$. Use axes $0,1,2,3$, classes $2i+((\sum_j x_j)\bmod 2)$, and increasing class order. Let $P$ give conditional expectation of a terminal function after that sweep starting at an assigned configuration. Let $f=|1-U_p|-1$ in unit quaternions for the positive $01$ face at the origin. This gauge-invariant reading has $L(f)=4$ by the triangle inequality and testing at identity. On even sides $s\ge16$,
$$
          \liminf_{\beta\to\infty} L(Pf)\ge 3991/648 > 6.             \tag{5}
$$
The lower bound is uniform in such sides, hence applies to the actual UV235 sequence. This rules out a unit contraction for this seminorm after one whole sweep. It does not claim that the width or any optimal weighted comparison in §1 stays large.

First retain just the update class of one of the four links $q$. Let $s_1$ be the staple in the tested plaquette, oriented in the direction of $q$. Its chord is $|q-s_1|$. Conditional on any surroundings the updated unit quaternion has probability density proportional to $\exp(\beta q\cdot h)$, where $h$ is the sum of six oriented staples. As $\beta\to\infty$ it concentrates at $h/|h|$ when $h\ne0$, uniformly on $|h|\ge c>0$. Compare the integral outside an angular cap to that on a cap of half the angle. Starting near the identity, for any finite list of substeps on the backward neighborhood, the updated links converge in probability to the deterministic replacements by those directions. This follows by induction using continuity near the flat starting field, for which all staple sums have length six. The number of links used is bounded independently of side. Bounded functions continuous there therefore converge in expectation.

Vary one of the eighteen neighboring links from identity to $\exp(t v)$ for a fixed unit imaginary quaternion $v$. It changes exactly one staple by a derivative of magnitude one. The derivative of the new $q$ is that signed derivative divided by six. Taking $\beta\to\infty$ first at fixed small $t$, then $t\downarrow0$, gives a lower on the coordinate Lipschitz constants of $5/6$ for each link of $s_1$ and $1/6$ for each other neighbor. Thus the sum is at least $5-o(1)$ already for this class. This is a directional test of a norm at its zero and uses no differentiability there.

Even positive edge weights $a_e$ chosen separately at each cutoff cannot force $\sum a_e l_e$ to contract for **all** classes and all such plaquettes. Sum the tests over every central edge and six choices of its distinguished staple. The input norms sum to $24\sum_e a_e$. Each edge neighbors eighteen centers. At each such center it contributes once at $5/6-o(1)$ and five times at $1/6-o(1)$. The summed output norms are at least $(30-o(1))\sum_e a_e$ by the uniform bound. This weighted assertion concerns simultaneous single-class inequalities.

For (5) use the same two limits, now through the full sweep. Identify the tangent along $v$ with a real vector of edge amplitudes. In the deterministic linearization the updated edge is replaced by the average of its six signed three-edge path sums. The terminal loop derivative is the signed sum across its four links. If $a$ denotes that row propagated backwards through the linearization, the test with a single varied edge $e$ yields $l_e(Pf)\ge |a_e|-o(1)$ by the chord argument. Here is a finite evaluation of the row. Write $p(x,i,j)$ for the coefficient row $+1,+1,-1,-1$ on
$$
       (x,i),\ (x+e_i,j),\ (x+e_j,i),\ (x,j).
$$
Start with $A=p(0,0,1)$. Classes 7 down to 4 change nothing. At each remaining class $c$ use
$$
 A' =6A-\sum_{(x,i)\text{ in class }c} A_{x,i}
                 \sum_{j\ne i}\big[p(x,i,j)-p(x-e_j,i,j)\big].
$$
This is the six paths with the central coefficient removed, scaled by six at each stage. No wrap collisions occur in four stages for $s\ge16$. The sums of absolute integer coefficients by direction are
$$
\begin{array}{c|rrrr}
 c &0\text{ axis}&1\text{ axis}&2\text{ axis}&3\text{ axis}\\\hline
 3 &12&10&4&4\\
 2 &88&42&56&56\\
 1 &392&386&280&280\\
 0 &1656&2854&1736&1736
\end{array}
$$
Thus $\sum |a_e|=7982/6^4=3991/648$. The [finite check](adaptive275.py) also computes the row by direct staple paths. Only the finite neighborhood matters. This calculation never substitutes the linearized field law for the original normalized Wilson law.

## 3. Sources and decision

[Chazottes, Gallo and Takahashi, v2, §3.1 Theorem 3.2 (4)–(5) and Proposition 3.1 (7)–(9)](https://arxiv.org/pdf/2602.14618#page=9) use configuration-dependent input sensitivities and count overlaps of determining balls. Their Marton comparison prompted the direct coupling above. The defect and block size in (1)–(4) permit partial predictions and depend on the reference only. For the update comparison, a search of main and open PRs for Dobrushin and Wilson led to [PR 10133, §2 Proposition S](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/89faef229ff6e6bde42baad15ed8270c2f4087d8/.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_CW_CROSSOVER_ATTACK.md), conditional there on OL-S1. Kiichi Shiori Rin's [November text, §6 outline pp. 7–8 and Theorem 7.1](https://computoergosum.com/en/principia/papers/ym-su2-strong-coupling-lean.pdf#page=8) counts eighteen face neighbors and discusses weighted oscillation for $18\tanh\beta<1$. Here (5) tests chord Lipschitz constants at growing $\beta$ through all eight classes. Neither small-coupling claim is a premise and no Lean run was made.

**Decision.** Retire contraction of the absolute link Lipschitz sum by a single ordered sweep, even on plaquettes. Keep signed comparisons of larger observables and multiple sweeps. One-step expansion does not prohibit eventual decay. The estimate $B=o(sV/\beta)$ with subvolume defect, the interacting total match, unselected vacuum simplicity and the positive physical edge are open.
