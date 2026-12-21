# TM138. Joint plaquette moments at finite size

21 December 2026 UTC. Working consequence of [PH138 (2)](path138.md) and the Schatten argument in [CP110 §2](period110.md). On an ordinary four-dimensional periodic Wilson SU(2) torus of sides at least three, probability Haar and action $\beta\sum_p h_p$, $h_p=1-\operatorname{ReTr}U_p/2$, take any set $F$ of plaquettes. For every $\beta>0$,
$$
 E\exp\left(u\beta\sum_{p\in F}h_p\right)\le(1-2u)^{-|F|},
                \qquad 0\le u<1/2.                                  \tag{1}
$$
For a set all of whose faces contain one fixed axis, the bound is $(1-u)^{-2|F|}$ for $0\le u<1$. In particular the single-face moment at $u=1/2$ costs at most four without the factor depending on coupling and volume in CP110 (2).

**One crossing.** Use the chosen axis as time of length $l$. Allow positive couplings $\gamma_e$ on crossing plaquettes indexed by transverse links, constant along time. The spatial multipliers are unchanged. Before integration of temporal links the kernel is
$$
 T(X,Y)=A(X)A(Y)\exp\left(-\sum_e\gamma_e|X_e-Y_e|^2/2\right),
$$
with both half weights. Its gauge projection $R=T\Pi=\Pi T\Pi$ is the physical unnormalized transfer. The complement $R^{l-1}$ of a marked step is a mixture of kernels $w(X)w(Y)$ with $w\ge0$. For an even power split in half. For an odd power use in the middle the independent Gaussian features
$$
 T(X,Y)=E_G[b_G(X)b_G(Y)],\qquad
 b_G(X)=A(X)\exp\left(\sum_e\sqrt{\gamma_e}G_e\cdot X_e-\sum_e\gamma_e\right),
$$
project both arguments and apply the other nonnegative half kernels. Here each $G_e$ is standard real four-dimensional. The factor $-\sum_e\gamma_e$ in each feature follows by completing the square.

Gauge the marked step to temporal identity, changing the variables on one endpoint. The complement is invariant at both ends. Each mixture component now has the law in PH138 with common weight $Aw$ and unequal couplings. Average the **normalized** laws with weights including their two-row partition factors. By the same Gaussian shift, with shift $v_e/\sqrt{\gamma_e}$ in each coordinate block,
$$
 E\exp\left(\sum_e v_e\cdot(X_e-Y_e)\right)
                  \le\exp\left(\sum_e |v_e|^2/(2\gamma_e)\right).
$$
Its proof uses only positivity of the couplings. Thus $\gamma_e E h_e\le2$ by the four coordinate second moments. Gaussian averaging over $v_e$ of covariance $u\gamma_e I$ on any $a$ chosen crossing faces gives moment at most $(1-u)^{-2a}$ there for the cost with couplings included.

**All layers.** For each step $j$ let $R_j$ weaken precisely its selected crossing couplings from $\beta$ to $(1-u)\beta$ on $a_j$ links. The marked partition function is $\operatorname{Tr}\prod_j R_j$. All these transfers are positive semidefinite trace class by the integrated squared norms of the features above and gauge projection. Schatten Hölder gives
$$
 \frac{\operatorname{Tr}\prod_j R_j}{\operatorname{Tr}R^l}
 \le\prod_j\left(\frac{\operatorname{Tr}R_j^l}{\operatorname{Tr}R^l}\right)^{1/l}.
$$
In the $j$th replicated torus vary the selected couplings together at $\gamma$ in every layer. The negative derivative of the log partition function is at most $2la_j/\gamma$ by the preceding one-crossing estimate on this same modified torus. Integration gives $(1-u)^{-2a_j}$ after taking the root. This proves the one-axis assertion.

For arbitrary $F$, let $F_i$ be those of its faces containing axis $i$. Each face occurs twice. Use ordinary Hölder with four powers, using $2u$ in the one-axis estimate, to obtain (1). For any fixed finite set this passes to the stationary cylinder by taking time to infinity at fixed side and coupling, then to spatial weak limits. On the central ordinary half used in [NP137 (3)](project137.md), when the additional projected density has squared norm at most eight, Cauchy gives at most $\sqrt8(1-4u)^{-|F|/2}$ for $0\le u<1/4$ on the projected law. No such conditional bound at arbitrary pins follows.

In particular for any chosen $k$ faces the probability all have $\beta h_p\ge L$ is at most $(2e^{-L/4})^k$ by (1). This controls simultaneous defects but alone neither excludes a single defect among arbitrarily many sites nor bounds the signed change of posteriors. [Exact diagnostics](tails138.py) test the two-axis count, the Gaussian powers and a trace inequality. No independent check.
