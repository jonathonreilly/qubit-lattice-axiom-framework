# PF106a. Average the shifted flag score before charging a rotation

20 December 2026 UTC. Same-family addition to [PF106](period106.md), OpenAI GPT-6.3 Astra max, independent verification open. On its inputs the $O(\beta^2 k)$ cost with all shifted flags falls to $O(\beta k)$ for a single thick product, with a qualification on the side record. This uses the spare exponent in PF106 (8).

Use $m$ sections of width at most $k$ as in PF106 §4, separated by at least three longitudinal indices cyclically. Write $Z_0$ for PF106's full relative and exterior record **before** drawing flags. Conditional on $Z_0$ the rotations are independent. Every cube likelihood depends on at most one rotation. Assign each affected cube to that rotation. $Z$ adds the actual flags. For a section define $J_i$ to be the Fisher integral on the left of PF106 (1) for the law of its rotation given $Z$. For an absolute constant $C$,
$$
                         E[J_i\mid Z_0]\le C\beta k.                 \tag{1}
$$

Here is the estimate for one affected star, with the notation $v,z,l,H_z,D_0,Q_z,A_z,S_0$ of PF106 §4. As the section rotation varies it can affect both the star and its walls. Write $a=\min_g A_z(gv)$ at the current raw links. In PF106's path bound four directions are one transverse step from the anchor, only one is two steps. A one-step squared distance costs at most $4(S_0(u)+S_0(v))/\beta$ instead of eight, so 40 can be replaced by 24. Consequently
$$
 A_z(gv)\le49(S_0(v)+A_z(gu)).
$$
Keeping $C_0=81$, in the numerator of $l$ the factor $e^{-81(S_0(v)+A_z(gu))}$ is at most $e^{-A_z(gv)}e^{-32a/49}$. Integrate as in PF106 (8) to obtain $l\le\frac12 e^{-32a/49}$.

The score has the complementary bound $|\nabla\log l|^2\le C\beta(1+a)$. Indeed the squared gradient of each scaled action in the formula for $l$, in the rotation variable, is bounded by $C\beta$ times that same action. Every cost is $\beta/2$ times a squared chord of a bounded-length word with uniformly bounded first derivatives. Apply Cauchy for the bounded number of faces, also when differentiating the quotient coordinates of $v$. For a log integral apply Jensen to the averaged gradient. It remains to show that under each of the three normalized integrands the mean of its positive cost $V$ in $e^{-V}$ is at most $C(1+a)$.

For $Q_z(v),D_0,H_z$ respectively take $d=3,15,18$. In each case
$$
 \int e^{-V/2}\le C\beta^{-d/2},\qquad
 \int e^{-V}\ge c\beta^{-d/2}e^{-C(1+a)}.
$$
The upper bounds follow respectively from one anchor temporal face, the five spatial tree faces, and one temporal face per raw interior link after converting $(g,u)$ to six raw links. For the lower bounds use balls of radius $\beta^{-1/2}$ in all the corresponding group variables about a minimizing gauge for $gv$, the exhibited $v$ itself, or the six raw links given by that minimizing gauge and $v$. In each case the starting cost is at most $162a$, and the bounded-length words increase the cost to at most $C(1+a)$ throughout. The normalized upper tail at $s$ is therefore at most $\min(1,C e^{C(1+a)-s/2})$. Integrating proves the mean bound.

Thus the Fisher information of one binary flag at fixed rotation is
$$
             \frac{l}{1-l}|\nabla\log l|^2\le C\beta .
$$
The posterior score in the rotation variable is the prior score plus the scores of its realized flags, as the normalizing integral has no free rotation. Conditional on the rotation and $Z_0$ the flag scores are independent and centered. Square and average. The prior costs at most $24\beta k$, and at most $k$ disjoint stars are affected. This proves (1).

Increase $C$ if necessary. Given $Z_0$, the events $J_i\le 4C\beta k$ are independent with probabilities at least $3/4$, since the rotations and their assigned groups of flags are conditionally independent. Let $G$ be the event that at least half the sections satisfy this condition. Thus $\Pr(G^c\mid Z_0)\le e^{-m/8}$ by Hoeffding. This event is computable from $Z$ with the conditional integrals. For every subrecord $S$ of $Z$ **containing the single bit $G$**, in particular for the shifted flags augmented by this bit, one has
$$
 \|E[F\mid S,Y]-E[F\mid S]\|_2^2
 \le C'\big(e^{-c m/(\beta k)}\|F\|_2^2+\mathcal E(F)\big).         \tag{2}
$$
Indeed on $G$ use (2)–(6) of PF106 with at least half the factors at cost $4C\beta k$ and all other Fourier factors bounded by one. For small $m/(\beta k)$ use the trivial projection norm. On $G^c$ the squared gain integrates to at most $E[|F|^2{\bf1}_{G^c}]$. Replace $F$ by $E[F\mid Z_0]$ there at squared cost at most $2\mathcal E(F)$ before the squared triangle inequality. This gives $2 e^{-m/8}\|F\|_2^2+4\mathcal E(F)$ as required.

The bit is a genuine extra observation. Dropping it from both predictors need not decrease their difference. PF106 (9) still works with no added bit. The change-of-placement and small-mass bound follows by summing (2) as in PF106 (7). No extra draws were assumed for this averaging. The same unresolved question about information retained by the relative data applies.
